"""Module notes: list a subject's stored notes and serve the files."""

import json
import re
import sqlite3
from functools import lru_cache
from pathlib import Path
from urllib.parse import parse_qs, quote_plus, urlparse

from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import FileResponse
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.config import get_settings
from app.db import get_db
from app.models import SourceDocument, Subject

router = APIRouter(tags=["notes"])

PROJECT_ROOT = Path(__file__).resolve().parents[3]
CLASSES = get_settings().data_dir / "youtube-classes.json"
QUESTION_VIDEOS = get_settings().data_dir / "question-topic-videos.json"


def _note_path(document: SourceDocument) -> Path | None:
    if not document.file_path:
        return None
    path = Path(document.file_path)
    if not path.is_absolute():
        path = PROJECT_ROOT / path
    return path if path.is_file() else None


def _module_for(document: SourceDocument, subject: Subject) -> int | None:
    try:
        mappings = json.loads(document.notes or "{}").get("mappings", [])
    except Exception:  # noqa: BLE001
        mappings = []
    code = subject.code.replace(" ", "").upper()
    for mapping in mappings:
        if str(mapping.get("code", "")).replace(" ", "").upper() == code:
            module = mapping.get("module")
            return int(module) if module not in (None, "") else None
    if mappings:
        module = mappings[0].get("module")
        return int(module) if module not in (None, "") else None
    return None


def _is_generated(document: SourceDocument) -> bool:
    try:
        return bool(json.loads(document.notes or "{}").get("generated"))
    except Exception:  # noqa: BLE001
        return False


def _media_info(path: Path) -> tuple[str, bool]:
    suffix = path.suffix.lower()
    if suffix == ".pdf":
        return "application/pdf", True
    if suffix in (".md", ".markdown"):
        return "text/markdown", True
    if suffix == ".txt":
        return "text/plain", True
    if suffix == ".pptx":
        return "application/vnd.openxmlformats-officedocument.presentationml.presentation", False
    if suffix == ".ppt":
        return "application/vnd.ms-powerpoint", False
    if suffix == ".docx":
        return "application/vnd.openxmlformats-officedocument.wordprocessingml.document", False
    if suffix == ".doc":
        return "application/msword", False
    try:
        with path.open("rb") as fh:
            head = fh.read(8)
    except OSError:
        head = b""
    if head.startswith(b"%PDF-"):
        return "application/pdf", True
    return "application/octet-stream", False


@router.get("/subjects/{subject_id}/notes")
def subject_notes(subject_id: int, db: Session = Depends(get_db)):
    subject = db.get(Subject, subject_id)
    if subject is None:
        raise HTTPException(404, "Subject not found")
    documents = db.scalars(
        select(SourceDocument).where(
            SourceDocument.subject_id == subject_id,
            SourceDocument.document_type == "module_notes",
        ).order_by(SourceDocument.id)
    ).all()
    items = []
    for document in documents:
        path = _note_path(document)
        if path is None:
            continue
        module = _module_for(document, subject)
        try:
            payload = json.loads(document.notes or "{}")
        except Exception:  # noqa: BLE001
            payload = {}
        resource_kind = payload.get("resource_kind")
        if not resource_kind:
            resource_kind = "module_notes" if module else "unclassified"
        mime_type, viewable = _media_info(path)
        items.append({
            "id": document.id,
            "module": module,
            "kind": "generated" if _is_generated(document) else "collected",
            "resource_kind": resource_kind,
            "modules_covered": payload.get("modules_covered", []),
            "source_organization": document.source_organization,
            "verification_status": document.verification_status,
            "page_count": document.page_count,
            "size_bytes": document.size_bytes,
            "downloaded_at": document.downloaded_at,
            "filename": path.name,
            "mime_type": mime_type,
            "viewable": viewable,
            "view_url": f"/api/notes/{document.id}/file?inline=true",
            "download_url": f"/api/notes/{document.id}/file",
        })
    order = {"module_notes": 0, "module_notes_combined": 0,
             "previous_year_questions": 1, "unclassified": 2}
    items.sort(key=lambda item: (order.get(item["resource_kind"], 3),
                                 item["module"] is None, item["module"] or 0,
                                 item["kind"], item["id"]))
    return items


@router.get("/notes/{document_id}/file")
def note_file(document_id: int, inline: bool = False,
              db: Session = Depends(get_db)):
    document = db.get(SourceDocument, document_id)
    if document is None or document.document_type != "module_notes":
        raise HTTPException(404, "Note not found")
    path = _note_path(document)
    if path is None:
        raise HTTPException(404, "Note file is not available")
    media_type, viewable = _media_info(path)
    filename = document.original_filename or path.name
    if media_type == "application/pdf" and not filename.lower().endswith(".pdf"):
        filename += ".pdf"
    return FileResponse(
        path, media_type=media_type, filename=filename,
        content_disposition_type="inline" if inline and viewable else "attachment",
    )


@router.get("/subjects/{subject_id}/classes")
def subject_classes(subject_id: int, db: Session = Depends(get_db)):
    subject = db.get(Subject, subject_id)
    if subject is None:
        raise HTTPException(404, "Subject not found")
    store = {}
    if CLASSES.exists():
        try:
            store = json.loads(CLASSES.read_text())
        except Exception:  # noqa: BLE001
            store = {}
    entry = store.get(subject.code) or {}
    query = entry.get("query") or f"{subject.code} {subject.name} KTU class"
    modules = []
    for module, videos in sorted((entry.get("modules") or {}).items(),
                                 key=lambda pair: int(pair[0])):
        modules.append({"module": int(module), "videos": videos})
    return {
        "code": subject.code,
        "url": entry.get("url"),
        "title": entry.get("title"),
        "channel": entry.get("channel"),
        "confidence": entry.get("confidence", "search"),
        "modules": modules,
        "fallback_url": entry.get("fallback_url")
        or "https://www.youtube.com/results?search_query=" + quote_plus(query),
    }


VERIFIED_VIDEOS = QUESTION_VIDEOS.with_name("verified-question-videos.json")
QUALITY_DB = PROJECT_ROOT / "audit" / "video-quality-run" / "quality.sqlite"


def _video_id_from_url(url: str | None) -> str:
    if not isinstance(url, str):
        return ""
    parsed = urlparse(url)
    if "youtube.com" in parsed.netloc:
        return (parse_qs(parsed.query).get("v") or [""])[0]
    if "youtu.be" in parsed.netloc:
        return parsed.path.lstrip("/").split("/")[0]
    match = re.search(r"[?&]v=([A-Za-z0-9_-]{11})", url)
    return match.group(1) if match else ""


@lru_cache(maxsize=8)
def _rejected_pairs(path_str: str, mtime_ns: int) -> frozenset[tuple[int, str]]:
    """Question/video pairs the quality pipeline explicitly rejected."""
    try:
        con = sqlite3.connect(f"file:{path_str}?mode=ro", uri=True)
        try:
            rows = con.execute(
                "SELECT question_id, video_id FROM evaluations WHERE status='rejected'"
            ).fetchall()
        finally:
            con.close()
        return frozenset((int(qid), str(vid)) for qid, vid in rows)
    except Exception:  # noqa: BLE001
        return frozenset()


def _is_quality_rejected(question_id: int, url: str | None) -> bool:
    try:
        mtime = QUALITY_DB.stat().st_mtime_ns
    except OSError:
        return False
    vid = _video_id_from_url(url)
    return bool(vid) and (int(question_id), vid) in _rejected_pairs(str(QUALITY_DB), mtime)


@lru_cache(maxsize=4)
def _load_video_store(path: Path, modified_ns: int, inode: int) -> dict:
    return json.loads(path.read_text()).get("videos", {})


def _video_store(path: Path) -> dict:
    try:
        stat = path.stat()
        return _load_video_store(path, stat.st_mtime_ns, stat.st_ino)
    except (OSError, ValueError):
        return {}


def _verified_video(entry: dict) -> dict | None:
    video = entry.get("video")
    if entry.get("status") != "verified" or not video:
        return None
    return {key: video[key] for key in ("url", "title", "channel", "reason", "kind")
            if key in video}


def _legacy_video(entry: dict) -> dict | None:
    if not isinstance(entry, dict) or not entry.get("url"):
        return None
    return {key: entry[key] for key in ("url", "title", "channel", "topic", "source")
            if key in entry}


@router.get("/questions/{question_id}/topic-video")
def question_topic_video(question_id: int, db: Session = Depends(get_db)):
    from app.models import Question

    if db.get(Question, question_id) is None:
        raise HTTPException(404, "Question not found")
    key = str(question_id)
    entry = _video_store(VERIFIED_VIDEOS).get(key, {})
    video = _verified_video(entry)
    legacy = _legacy_video(_video_store(QUESTION_VIDEOS).get(key, {}))
    if video is None and legacy is not None:
        if _is_quality_rejected(question_id, legacy.get("url")):
            status = "rejected"
        else:
            video = legacy
            status = "unverified"
    else:
        status = "verified" if video else "rejected" if entry.get("status") == "rejected" else (
            "unverified" if key in _video_store(QUESTION_VIDEOS) else "missing"
        )
    return {"question_id": question_id, "video": video, "status": status}


@router.get("/subjects/{subject_id}/question-topic-videos")
def subject_question_topic_videos(subject_id: int, db: Session = Depends(get_db)):
    from app.models import ExaminationPaper, Question

    subject = db.get(Subject, subject_id)
    if subject is None:
        raise HTTPException(404, "Subject not found")
    store = _video_store(VERIFIED_VIDEOS)
    ids = db.scalars(
        select(Question.id).join(ExaminationPaper, ExaminationPaper.id == Question.paper_id)
        .where(ExaminationPaper.subject_id == subject_id)
    )
    videos = {}
    legacy_store = _video_store(QUESTION_VIDEOS)
    for question_id in ids:
        key = str(question_id)
        video = _verified_video(store.get(key, {}))
        if video is None:
            legacy = _legacy_video(legacy_store.get(key, {}))
            if legacy is not None and not _is_quality_rejected(question_id, legacy.get("url")):
                video = legacy
        if video:
            videos[key] = video
    return {"subject_code": subject.code, "videos": videos}
