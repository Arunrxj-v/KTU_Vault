"""Load parsed question papers into the database.

Idempotent by paper identity (subject + year + month + type) and by source checksum.
Every uncertain extraction becomes a ContentReviewJob instead of being silently accepted.
"""

import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
for p in (PROJECT_ROOT, PROJECT_ROOT / "backend"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from sqlalchemy import select  # noqa: E402
from sqlalchemy.orm import Session  # noqa: E402

from app.db import SessionLocal  # noqa: E402
from app.models import (  # noqa: E402
    ContentReviewJob,
    ExaminationPaper,
    Question,
    Scheme,
    SourceDocument,
    Subject,
)

PROCESSED_PAPERS = PROJECT_ROOT / "data" / "processed" / "papers"


def _normalize_for_hash(text: str) -> str:
    import re

    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def question_hash(text: str) -> str:
    import hashlib

    return hashlib.sha256(_normalize_for_hash(text).encode()).hexdigest()


def _get_or_create_document(db: Session, payload: dict) -> SourceDocument:
    doc = db.scalar(
        select(SourceDocument).where(
            SourceDocument.checksum_sha256 == payload["source_checksum"]
        )
    )
    if doc:
        if not doc.file_path and payload.get("source_file_path"):
            doc.file_path = payload["source_file_path"]
            db.commit()
        return doc
    subject = db.scalar(
        select(Subject).join(Scheme).where(
            Subject.code == (payload.get("subject_code_expected") or "").replace(" ", ""),
            Scheme.code == (payload.get("scheme") or "2019"),
        )
    )
    doc = SourceDocument(
        url=payload["source_url"],
        source_organization=payload["source_organization"],
        file_path="",
        mime_type="application/pdf",
        checksum_sha256=payload["source_checksum"],
        scheme_id=subject.scheme_id if subject else None,
        subject_id=subject.id if subject else None,
        document_type="question_paper",
        exam_year=payload.get("metadata_exam_year"),
        exam_month=payload.get("metadata_exam_month"),
        exam_type=payload.get("metadata_exam_type"),
        branch_applicability=payload.get("branch_applicability"),
        verification_status="parsed",
        redistribution_status="unknown",
    )
    db.add(doc)
    db.flush()
    return doc


def _filter_and_normalize_questions(payload: dict) -> list[dict]:
    """Drop non-question records and annotate numbering issues without renumbering."""
    from ingestion.non_question_detection import is_non_question_record, normalize_question_numbering

    questions = list(payload.get("questions") or [])
    filtered: list[dict] = []
    for q in questions:
        text = (q.get("text") or "")
        if is_non_question_record(text, section=q.get("section"), question_number=q.get("question_number")):
            continue
        # Preserve original question_number/subquestion as-is.
        filtered.append(q)
    return normalize_question_numbering(filtered)


def load_questions(db: Session, payload: dict, paper: ExaminationPaper) -> int:
    """Load question records for a paper, skipping non-question leaks.

    Preserves original question numbers/subquestions. Numbering anomalies are
    flagged by normalize_question_numbering (no blind renumbering).
    """
    count = 0
    for q in _filter_and_normalize_questions(payload):
        flags = q.get("review_flags") or []
        db.add(Question(
            paper_id=paper.id,
            section=q.get("section"),
            question_number=str(q.get("question_number")) if q.get("question_number") is not None else "",
            subquestion=q.get("subquestion"),
            choice_group=q.get("choice_group"),
            question_text=q.get("text") or "",
            marks=q.get("marks"),
            module_number=q.get("module_number"),
            question_type=q.get("question_type"),
            source_page=q.get("source_page"),
            verification_status="needs_review" if flags else "auto_extracted",
            review_flags=flags or None,
            question_hash=question_hash(q.get("text") or ""),
        ))
        count += 1
    return count


def load_papers(db: Session) -> dict:
    stats = {"papers": 0, "skipped": 0, "questions": 0, "review_jobs": 0}
    files = sorted(PROCESSED_PAPERS.glob("*.json"))
    for file in files:
        payload = json.loads(file.read_text())
        questions_payload = _filter_and_normalize_questions(payload)
        if not questions_payload:
            continue
        doc = _get_or_create_document(db, payload)
        code = (payload.get("subject_code") or payload.get("subject_code_expected") or "")
        code = code.replace(" ", "")
        subject = db.scalar(
            select(Subject).join(Scheme).where(Subject.code == code)
        )
        if subject is None:
            stats["skipped"] += 1
            continue
        year = payload.get("exam_year") or payload.get("metadata_exam_year")
        month = payload.get("exam_month") or payload.get("metadata_exam_month")
        exam_type = payload.get("metadata_exam_type") or "Supplementary"
        if not year or not month:
            stats["skipped"] += 1
            continue
        existing = db.scalar(
            select(ExaminationPaper).where(
                ExaminationPaper.subject_id == subject.id,
                ExaminationPaper.exam_year == year,
                ExaminationPaper.exam_month == month,
                ExaminationPaper.exam_type == exam_type,
            )
        )
        if existing:
            stats["skipped"] += 1
            continue
        paper = ExaminationPaper(
            subject_id=subject.id,
            source_document_id=doc.id,
            exam_year=year,
            exam_month=month,
            exam_type=exam_type,
            duration_minutes=payload.get("duration_minutes"),
            max_marks=payload.get("max_marks"),
            structure={
                "part_a_declared_marks": payload.get("part_a_declared_marks"),
                "part_b_declared_marks": payload.get("part_b_declared_marks"),
                "text_quality": payload.get("text_quality"),
                "parser_flags": payload.get("review_flags"),
            },
            verification_status="needs_review" if payload.get("review_flags") else "parsed",
        )
        db.add(paper)
        db.flush()
        stats["papers"] += 1
        for q in questions_payload:
            flags = q.get("review_flags") or []
            db.add(Question(
                paper_id=paper.id,
                section=q.get("section"),
                question_number=str(q.get("question_number")) if q.get("question_number") is not None else "",
                subquestion=q.get("subquestion"),
                choice_group=q.get("choice_group"),
                question_text=q.get("text") or "",
                marks=q.get("marks"),
                module_number=q.get("module_number"),
                question_type=q.get("question_type"),
                source_page=q.get("source_page"),
                verification_status="needs_review" if flags else "auto_extracted",
                review_flags=flags or None,
                question_hash=question_hash(q.get("text") or ""),
            ))
            stats["questions"] += 1
        if payload.get("review_flags") or any(q.get("review_flags") for q in questions_payload):
            db.add(ContentReviewJob(
                entity_type="examination_paper",
                entity_id=paper.id,
                reason="; ".join(payload.get("review_flags") or []) or "question-level flags",
            ))
            stats["review_jobs"] += 1
        db.commit()
    return stats


if __name__ == "__main__":
    with SessionLocal() as session:
        print(json.dumps(load_papers(session), indent=2))
