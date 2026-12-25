"""Triage short (<=30 char) unanswered questions.

Creates ContentReviewJobs for short questions that are OCR garbage, context-dependent
fragments, or incomplete as stored, and reports the short questions that are genuinely
answerable standalone so the orchestrator can queue them for authoring.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
for p in (PROJECT_ROOT, PROJECT_ROOT / "backend"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from sqlalchemy import func, select  # noqa: E402

from app.db import SessionLocal  # noqa: E402
from app.models import Answer, ContentReviewJob, Question  # noqa: E402

VERB = re.compile(
    r"^(define|explain|state|what|how|why|compare|give|describe|list|discuss|"
    r"prove|calculate|find|write|draw|differentiate|distinguish|mention|name|"
    r"show|derive|compute|illustrate|outline|sketch|enumerate|interpret|identify)\b",
    re.I,
)
VAGUE = re.compile(
    r"\b(their|its|it|this|that|these|those|above|following|same|example|examples|"
    r"all|both|each|them|they|figure|fig|table|below|given|following terms)\b",
    re.I,
)
NOISE = re.compile(r"[~^|{}@#*\\/'\"<>]+|[0-9]{4,}cs|[0-9]{5,}|page\s*[il1]", re.I)
STOP_WORDS = {
    "the", "a", "an", "of", "and", "or", "to", "in", "on", "for", "is", "are", "be",
    "with", "by", "as", "at", "from", "its", "their", "it", "this", "that", "all",
    "what", "how", "why", "define", "explain", "state", "compare", "give", "describe",
    "list", "discuss", "prove", "calculate", "find", "write", "draw", "differentiate",
    "distinguish", "mention", "name", "show", "derive", "compute", "illustrate",
    "outline", "sketch", "enumerate", "interpret", "identify", "briefly", "short",
    "note", "term", "terms", "following", "example", "examples", "about", "detail",
}


def classify(text: str) -> tuple[bool, str]:
    """Return (answerable, exact reason if not)."""
    clean = " ".join((text or "").split()).strip()
    if len(clean) < 12:
        return False, f"unreadable short text ({len(clean)} chars): \"{clean[:100]}\""
    letters = sum(ch.isalpha() for ch in clean)
    words = [w for w in re.findall(r"[A-Za-z]+", clean) if w.lower() not in STOP_WORDS]
    if letters / max(len(clean), 1) < 0.45 or NOISE.search(clean):
        return False, f"OCR-garbled question text ({len(clean)} chars): \"{clean[:100]}\""
    if len(words) < 2:
        return False, f"question text is a fragment with no identifiable topic: \"{clean[:100]}\""
    if VAGUE.search(clean) and len(words) < 3:
        return False, f"context-dependent fragment (missing antecedent/figure): \"{clean[:100]}\""
    if not VERB.match(clean) and len(words) < 2:
        return False, f"incomplete fragment: \"{clean[:100]}\""
    return True, ""


def main() -> None:
    with SessionLocal() as db:
        rows = db.execute(
            select(Question.id, Question.question_text)
            .outerjoin(Answer, Answer.question_id == Question.id)
            .where(Answer.id.is_(None), func.length(Question.question_text) <= 30)
            .order_by(Question.id)
        ).all()
        existing = set(db.scalars(
            select(ContentReviewJob.entity_id)
            .where(ContentReviewJob.entity_type == "question")
        ).all())
        created = answerable = 0
        answerable_ids: list[int] = []
        for qid, text in rows:
            if qid in existing:
                continue
            ok, reason = classify(text or "")
            if ok:
                answerable += 1
                answerable_ids.append(qid)
            else:
                db.add(ContentReviewJob(
                    entity_type="question", entity_id=qid, status="open", reason=reason,
                ))
                created += 1
        db.commit()
    print(json.dumps({
        "created_review_jobs": created,
        "answerable_short_questions": answerable,
        "answerable_ids": answerable_ids,
    }, indent=2))


if __name__ == "__main__":
    main()
