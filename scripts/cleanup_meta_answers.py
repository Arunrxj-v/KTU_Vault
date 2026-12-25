"""Remove non-answer meta-notes from the answers table and document them.

Uses the exact question id lists produced by the independent verifier report. Each
removed row is replaced by a ContentReviewJob stating the exact reason, so the
question is never silently skipped.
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

from sqlalchemy import delete, select  # noqa: E402

from app.db import SessionLocal  # noqa: E402
from app.models import Answer, ContentReviewJob, Question  # noqa: E402

REPORT = PROJECT_ROOT / "data" / "generated-answers" / "orchestration" / "verifier-report-midrun.md"

META_MARKERS = (
    "not recoverable", "stored question text is only", "ocr note", "marked as unreadable",
    "not an actual question", "unanswerable entry", "no answer is fabricated",
    "question text unavailable", "contains only the word", "unreadable",
    "ocr text is only", "extracted text is only", "surviving text is only",
    "illegible", "unusable row", "incomplete question", "not a question",
    "cannot be answered", "no mathematical answer can be given", "lost by ocr",
    "truncated phrase", "not an answerable", "no question text", "extraction artifact",
    "section marker", "marker in the question paper", "no reliable topic",
    "no answer can be given", "could not be recovered", "ambiguous question",
    "note on this row", "note on the question", "no question can be identified",
    "not a technical question", "ocr fragment", "no specific answer can be given",
    "instruction line", "metadata from the question paper", "actual question",
    "extracted question text is only", "this entry is only the mcq option",
    "not legibly extracted", "question text is incomplete",
    "scanned row contains only", "extracted question contains only",
)


def extract_ids(text: str, marker: str) -> list[int]:
    lines = text.splitlines()
    for idx, line in enumerate(lines):
        if marker in line:
            for candidate in lines[idx + 1:idx + 4]:
                ids = [int(n) for n in re.findall(r"\b\d{1,6}\b", candidate)]
                if len(ids) > 50:
                    return ids
    return []


def main() -> None:
    report = REPORT.read_text()
    meta_ids = extract_ids(report, "883 exact question ids")
    speculative_ids = extract_ids(report, "128 additional answers")
    print(f"parsed {len(meta_ids)} meta-note ids, {len(speculative_ids)} speculative ids")
    assert len(meta_ids) >= 800 and len(speculative_ids) >= 100, "report parse failed"

    created = removed = kept = 0
    with SessionLocal() as db:
        existing_jobs = set(db.scalars(
            select(ContentReviewJob.entity_id)
            .where(ContentReviewJob.entity_type == "question")
        ).all())
        for group, ids in (("meta-note non-answer", meta_ids),
                           ("speculative fragment answer", speculative_ids)):
            for qid in ids:
                answer = db.scalar(select(Answer).where(Answer.question_id == qid))
                if answer is None:
                    continue
                body = (answer.content_md or "").lower()
                if not any(m in body for m in META_MARKERS):
                    kept += 1
                    continue  # answer was already replaced with a substantive one
                question = db.get(Question, qid)
                snippet = " ".join((question.question_text or "").split())[:120]
                reason = (f"{group} removed: stored question text is unusable "
                          f"({len(question.question_text or '')} chars): \"{snippet}\"")
                if qid not in existing_jobs:
                    db.add(ContentReviewJob(entity_type="question", entity_id=qid,
                                            status="open", reason=reason))
                    existing_jobs.add(qid)
                    created += 1
                db.execute(delete(Answer).where(Answer.id == answer.id))
                removed += 1
        db.commit()
    print(json.dumps({"created_review_jobs": created, "removed_non_answers": removed,
                      "kept_replaced_answers": kept}))


if __name__ == "__main__":
    main()
