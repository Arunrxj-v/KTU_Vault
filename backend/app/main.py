from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from sqlalchemy import text
from starlette.middleware.sessions import SessionMiddleware

from app.config import get_settings
from app.db import engine
from app.routers import admin, auth, catalog, me, notes, public, questions, study, video_quality

from app.security import require_legacy_user

settings = get_settings()


@asynccontextmanager
async def lifespan(app: FastAPI):
    yield


app = FastAPI(
    title=f"{settings.display_name} API",
    version="0.1.0",
    description="Supplementary examination preparation platform for KTU B.Tech students.",
    lifespan=lifespan,
)

# Authlib stores the OAuth state/nonce in request.session during the Google
# redirect flow, so Starlette's signed-cookie session middleware is required.
app.add_middleware(
    SessionMiddleware,
    secret_key=settings.session_secret,
    session_cookie="supplyprep_oauth_state",
    same_site="lax",
    https_only=settings.is_production,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.frontend_url],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

api = "/api"
for router in (auth.router, me.router, admin.router, video_quality.router, public.router):
    app.include_router(router, prefix=api)
for router in (catalog.router, questions.router, study.router, notes.router):
    app.include_router(router, prefix=api, dependencies=[Depends(require_legacy_user)])

figures_dir = settings.data_dir / "extracted-figures"
figures_dir.mkdir(parents=True, exist_ok=True)
figure_files = StaticFiles(directory=figures_dir)


@app.get("/figures/{path:path}", dependencies=[Depends(require_legacy_user)], include_in_schema=False)
async def figure(path: str, request: Request):
    response = await figure_files.get_response(path, request.scope)
    response.headers["Content-Security-Policy"] = "default-src 'none'; sandbox"
    return response


@app.middleware("http")
async def response_policy(request: Request, call_next):
    if request.method not in {"GET", "HEAD", "OPTIONS"} and settings.is_production:
        origin = request.headers.get("origin")
        if (origin and origin not in {settings.frontend_url, settings.backend_url}) or (
            not origin and request.headers.get("sec-fetch-site") == "cross-site"
        ):
            return JSONResponse({"detail": "Origin not allowed"}, status_code=403,
                                headers={"Cache-Control": "private, no-store"})
    response = await call_next(request)
    if not request.url.path.startswith("/api/public/"):
        response.headers["Cache-Control"] = "private, no-store"
        response.headers["X-Robots-Tag"] = "noindex"
    response.headers["X-Content-Type-Options"] = "nosniff"
    return response


@app.get("/api/health")
def health():
    db_ok = True
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
    except Exception:
        db_ok = False
    return {"status": "ok" if db_ok else "degraded", "database": db_ok,
            "app": settings.display_name, "env": settings.app_env}
