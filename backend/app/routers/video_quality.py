"""Administration APIs for the video quality review queue."""

from __future__ import annotations

import json
import os
from contextlib import contextmanager
from datetime import UTC, datetime
from pathlib import Path
import subprocess
import sys
import tempfile
from typing import Any, Literal

from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.db import get_db
from app.models import AdminAuditLog, User
from app.security import require_admin

try:
    import fcntl
except ImportError:  # pragma: no cover - non-POSIX platforms
    fcntl = None  # type: ignore[assignment]

PROJECT_ROOT = Path(__file__).resolve().parents[3]
QUEUE_PATH = PROJECT_ROOT / "audit/video-quality-run/review_queue.json"
APPLY_SCRIPT = PROJECT_ROOT / "audit/apply_quality_replacements.py"

router = APIRouter(tags=["video-quality"])


@contextmanager
def _queue_lock():
    """Advisory exclusive lock around queue mutations."""
    lock_path = QUEUE_PATH.parent / "review_queue.lock"
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    lock_file = open(lock_path, "a+", encoding="utf-8")
    try:
        if fcntl is not None:
            fcntl.flock(lock_file.fileno(), fcntl.LOCK_EX)
        yield
    finally:
        try:
            if fcntl is not None:
                fcntl.flock(lock_file.fileno(), fcntl.LOCK_UN)
        finally:
            lock_file.close()


def _read_queue() -> Any | None:
    try:
        with open(QUEUE_PATH, "r", encoding="utf-8") as fh:
            return json.load(fh)
    except FileNotFoundError:
        return None
    except (json.JSONDecodeError, OSError, ValueError):
        return None


def _extract_items(payload: Any) -> list[Any]:
    if isinstance(payload, list):
        return payload
    if isinstance(payload, dict):
        items = payload.get("items")
        if isinstance(items, list):
            return items
    return []


def _write_queue_atomic(payload: Any) -> None:
    QUEUE_PATH.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(
        prefix=".review_queue.", suffix=".tmp", dir=str(QUEUE_PATH.parent)
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            json.dump(payload, fh, indent=2, ensure_ascii=False)
            fh.write("\n")
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp_name, QUEUE_PATH)
    except Exception:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise


def _find_item(items: list[Any], item_id: str) -> dict[str, Any] | None:
    for item in items:
        if isinstance(item, dict) and str(item.get("id")) == str(item_id):
            return item
    return None


def _tail(value: Any, limit: int = 500) -> str:
    if isinstance(value, bytes):
        value = value.decode("utf-8", errors="replace")
    return str(value or "").strip()[-limit:]


def _add_review_audit(
    db: Session, admin: User, action: str, item_id: str, details: dict[str, Any]
) -> None:
    entity_id: int | None = None
    try:
        entity_id = int(str(item_id))
    except (TypeError, ValueError):
        # AdminAuditLog.entity_id is an integer column; non-numeric IDs cannot be stored.
        entity_id = None
    db.add(AdminAuditLog(
        admin_user_id=admin.id,
        action=action,
        entity_type="video_review",
        entity_id=entity_id,
        details=dict(details),
    ))


@router.get("/admin/video-review-queue")
def list_video_review_queue(
    status: str | None = Query(default=None),
    limit: int = Query(default=200, ge=1, le=200),
    admin: User = Depends(require_admin),
):
    payload = _read_queue()
    if payload is None:
        return []
    items = [item for item in _extract_items(payload) if isinstance(item, dict)]
    if status:
        items = [item for item in items if item.get("status") == status]
    # Pending items first, then newest created_at first.
    items = sorted(items, key=lambda item: str(item.get("created_at") or ""), reverse=True)
    items = sorted(
        items, key=lambda item: 0 if item.get("status") == "pending" else 1
    )
    return items[:limit]


class VideoReviewAction(BaseModel):
    action: Literal["approve", "reject"]
    note: str | None = None
    confirm_integrity: bool = False


@router.patch("/admin/video-review-queue/{item_id}")
def update_video_review_item(
    item_id: str,
    payload: VideoReviewAction,
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    if payload.action == "reject":
        with _queue_lock():
            raw = _read_queue()
            if raw is None:
                raise HTTPException(404, "Review item not found")
            target = _find_item(_extract_items(raw), item_id)
            if target is None:
                raise HTTPException(404, "Review item not found")
            if target.get("status") not in ("pending", "manual_review"):
                raise HTTPException(409, "Review item is no longer pending")
            target["status"] = "rejected"
            target["reviewed_at"] = datetime.now(UTC).isoformat()
            target["review_note"] = payload.note
            _write_queue_atomic(raw)
        _add_review_audit(db, admin, "video_review.reject", item_id, {"note": payload.note})
        db.commit()
        return {"ok": True, "id": item_id, "status": "rejected"}

    # Approve: validate eligibility under the queue lock, then run the apply script.
    override_integrity = False
    with _queue_lock():
        raw = _read_queue()
        if raw is None:
            raise HTTPException(404, "Review item not found")
        target = _find_item(_extract_items(raw), item_id)
        if target is None:
            raise HTTPException(404, "Review item not found")
        if target.get("status") not in ("pending", "manual_review"):
            raise HTTPException(409, "Review item is no longer pending")
        if not target.get("proposed_video") or target.get("decision") != "replace":
            raise HTTPException(409, "Item has no approved replacement candidate")
        integrity = str(target.get("question_integrity") or "").lower()
        if integrity in ("unverified", "corrupt", "corrupted"):
            raise HTTPException(
                409,
                "Approval blocked: question extraction integrity is not verified",
            )
        if integrity == "manual_review":
            if not payload.confirm_integrity:
                raise HTTPException(
                    409,
                    "Manual-review question requires explicit integrity confirmation",
                )
            override_integrity = True
        target["integrity_approved_by"] = getattr(admin, "email", None) or str(getattr(admin, "id", ""))
        target["integrity_approved_at"] = datetime.now(UTC).isoformat()
        if payload.note:
            target["integrity_confirmation_note"] = payload.note
        _write_queue_atomic(raw)

    command = [
        sys.executable,
        str(APPLY_SCRIPT),
        "--queue",
        str(QUEUE_PATH),
        "--approve",
        str(item_id),
    ]
    if override_integrity:
        command.append("--override-integrity")
    try:
        result = subprocess.run(
            command,
            cwd=PROJECT_ROOT,
            capture_output=True,
            text=True,
            timeout=120,
        )
    except subprocess.TimeoutExpired as exc:
        raise HTTPException(
            409, detail="Approval failed: " + _tail(exc.stderr or exc.stdout or "timed out")
        ) from exc
    except OSError as exc:
        raise HTTPException(409, detail="Approval failed: " + _tail(exc)) from exc

    if result.returncode != 0:
        message = _tail(result.stderr or result.stdout or f"exit code {result.returncode}")
        raise HTTPException(409, detail="Approval failed: " + message)

    stdout_tail = _tail(result.stdout)
    _add_review_audit(db, admin, "video_review.approve", item_id, {"note": payload.note})
    db.commit()
    return {"ok": True, "id": item_id, "status": "applied", "detail": stdout_tail}
