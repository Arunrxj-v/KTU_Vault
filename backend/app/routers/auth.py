"""Authentication: Google OAuth plus a development-only email sign-in."""

from datetime import UTC, datetime
from urllib.parse import parse_qsl, unquote, urlencode, urlsplit

from authlib.integrations.starlette_client import OAuth
from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import JSONResponse, RedirectResponse
from pydantic import BaseModel, EmailStr
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.config import get_settings
from app.db import get_db
from app.models import User, UserProfile
from app.security import (
    clear_session_cookie,
    get_current_user,
    set_session_cookie,
)

router = APIRouter(prefix="/auth", tags=["auth"])
settings = get_settings()

oauth = OAuth()
if settings.google_client_id and settings.google_client_secret:
    oauth.register(
        name="google",
        server_metadata_url="https://accounts.google.com/.well-known/openid-configuration",
        client_id=settings.google_client_id,
        client_secret=settings.google_client_secret,
        client_kwargs={"scope": "openid email profile"},
    )


def _upsert_user(db: Session, *, email: str, name: str, google_sub: str | None,
                 avatar_url: str | None = None) -> User:
    email = email.lower().strip()
    user = db.scalar(select(User).where(User.email == email))
    if user is None:
        user = User(email=email, name=name, google_sub=google_sub, avatar_url=avatar_url)
        if email in settings.admin_email_list:
            user.role = "admin"
        db.add(user)
        db.flush()
        db.add(UserProfile(user_id=user.id))
    else:
        if google_sub:
            user.google_sub = google_sub
        user.name = name or user.name
        user.avatar_url = avatar_url or user.avatar_url
        if email in settings.admin_email_list:
            user.role = "admin"
        if user.profile is None:
            db.add(UserProfile(user_id=user.id))
    user.last_login_at = datetime.now(UTC)
    db.commit()
    db.refresh(user)
    return user


@router.get("/providers")
def auth_providers():
    return {
        "google": bool(settings.google_client_id and settings.google_client_secret),
        "dev": (not settings.is_production) and settings.dev_auth_enabled,
    }


def safe_return_path(value: str) -> str:
    if len(value) > 500 or not value.startswith("/"):
        return "/dashboard?login=1"
    decoded = unquote(value)
    if decoded.startswith("//") or "\\" in decoded or any(ord(char) <= 32 for char in decoded):
        return "/dashboard?login=1"
    parsed = urlsplit(value)
    if parsed.scheme or parsed.netloc or parsed.path.startswith(("/api/", "/login")):
        return "/dashboard?login=1"
    return value


@router.get("/google")
async def google_login(request: Request, return_to: str = ""):
    if "google" not in oauth._clients:  # credentials not configured
        raise HTTPException(
            503,
            "Google OAuth is not configured. Set GOOGLE_CLIENT_ID and GOOGLE_CLIENT_SECRET.",
        )
    request.session["login_return"] = safe_return_path(return_to)
    return await oauth.google.authorize_redirect(request, settings.google_redirect_uri)


@router.get("/google/callback", name="google_callback")
async def google_callback(request: Request, db: Session = Depends(get_db)):
    if "google" not in oauth._clients:
        raise HTTPException(503, "Google OAuth is not configured")
    token = await oauth.google.authorize_access_token(request)
    info = token.get("userinfo") or {}
    email = info.get("email")
    if not email or info.get("email_verified") is not True or not info.get("sub"):
        raise HTTPException(400, "Google account did not provide a verified identity")
    existing = db.scalar(select(User).where(User.email == email.lower().strip()))
    if existing and existing.google_sub not in (None, info["sub"]):
        raise HTTPException(403, "Google identity does not match this account")
    user = _upsert_user(
        db,
        email=email,
        name=info.get("name") or email.split("@")[0],
        google_sub=info.get("sub"),
        avatar_url=info.get("picture"),
    )
    destination = safe_return_path(request.session.pop("login_return", ""))
    if existing is None:
        parsed = urlsplit(destination)
        query = dict(parse_qsl(parsed.query, keep_blank_values=True))
        query["registration_completed"] = "1"
        destination = parsed._replace(query=urlencode(query)).geturl()
    response = RedirectResponse(settings.frontend_url.rstrip("/") + destination)
    set_session_cookie(response, user.id)
    return response


class DevLoginRequest(BaseModel):
    email: EmailStr
    name: str = ""


@router.post("/dev-login")
def dev_login(payload: DevLoginRequest, db: Session = Depends(get_db)):
    """Email sign-in for local development only. Disabled in production."""
    if settings.is_production or not settings.dev_auth_enabled:
        raise HTTPException(404, "Not found")
    user = _upsert_user(
        db,
        email=str(payload.email),
        name=payload.name or str(payload.email).split("@")[0],
        google_sub=None,
    )
    response = JSONResponse({"id": user.id, "email": user.email, "name": user.name,
                             "role": user.role})
    set_session_cookie(response, user.id)
    return response


@router.get("/me")
def me(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    profile = user.profile
    return {
        "id": user.id,
        "email": user.email,
        "name": user.name,
        "avatar_url": user.avatar_url,
        "role": user.role,
        "onboarding_completed": bool(profile and profile.onboarding_completed),
        "preferred_scheme_id": profile.scheme_id if profile else None,
        "preferred_branch_id": profile.branch_id if profile else None,
        "preferred_semester": profile.semester_number if profile else None,
    }


@router.post("/logout")
def logout():
    response = JSONResponse({"ok": True})
    clear_session_cookie(response)
    return response


@router.delete("/account")
def delete_account(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """Soft-delete the account, then purge all personal rows."""
    from app.models import (
        Bookmark, MockExam, RevisionSchedule, UserModuleProgress,
        UserQuestionProgress, UserSubject,
    )

    for model in (UserQuestionProgress, UserModuleProgress, Bookmark,
                  RevisionSchedule, UserSubject):
        for row in db.scalars(select(model).where(model.user_id == user.id)):
            db.delete(row)
    for exam in db.scalars(select(MockExam).where(MockExam.user_id == user.id)):
        db.delete(exam)
    if user.profile:
        db.delete(user.profile)
    user.deleted_at = datetime.now(UTC)
    user.is_active = False
    user.email = f"deleted-{user.id}@deleted.invalid"
    user.google_sub = None
    db.commit()
    response = JSONResponse({"ok": True})
    clear_session_cookie(response)
    return response
