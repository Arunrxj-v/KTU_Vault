"""Module notes: list a subject's stored notes and serve the files."""

import json
from pathlib import Path
from urllib.parse import quote_plus

from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import FileResponse
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db import get_db
from app.models import SourceDocument, Subject

router = APIRouter(tags=["notes"])

PROJECT_ROOT = Path(__file__).resolve().parents[3]
CLASSES = PROJECT_ROOT / "data" / "youtube-classes.json"
QUESTION_VIDEOS = PROJECT_ROOT / "data" / "question-topic-videos.json"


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


@router.get("/questions/{question_id}/topic-video")
def question_topic_video(question_id: int, db: Session = Depends(get_db)):
    """Return a curated topic-specific class video for a question, when available."""
    from app.models import Question

    if not QUESTION_VIDEOS.exists():
        return {"question_id": question_id, "video": None}
    try:
        store = json.loads(QUESTION_VIDEOS.read_text())
    except Exception:  # noqa: BLE001
        return {"question_id": question_id, "video": None}
    q = db.get(Question, question_id)
    if q is None:
        raise HTTPException(404, "Question not found")
    video = (store.get("videos") or {}).get(str(question_id))
    return {"question_id": question_id, "video": video}


@router.get("/subjects/{subject_id}/question-topic-videos")
def subject_question_topic_videos(subject_id: int, db: Session = Depends(get_db)):
    """Return question-id -> topic video map for one subject."""
    from app.models import ExaminationPaper, Question, Subject

    subj = db.get(Subject, subject_id)
    if subj is None:
        raise HTTPException(404, "Subject not found")
    if not QUESTION_VIDEOS.exists():
        return {"subject_code": subj.code, "videos": {}}
    try:
        store = json.loads(QUESTION_VIDEOS.read_text())
    except Exception:  # noqa: BLE001
        return {"subject_code": subj.code, "videos": {}}
    qids = [str(qid) for qid in db.scalars(
        select(Question.id).join(ExaminationPaper, ExaminationPaper.id == Question.paper_id)
        .where(ExaminationPaper.subject_id == subj.id)
    ).all()]
    videos = {qid: store["videos"][qid] for qid in qids if qid in (store.get("videos") or {})}
    return {"subject_code": subj.code, "videos": videos}
