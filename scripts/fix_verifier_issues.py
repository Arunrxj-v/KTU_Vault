"""Fix integrity issues found by the independent verifier.

- Unlink predicted questions whose linked answer comes from a question with
  different marks (blind reuse is not allowed).
- Remove dangling question ids from predicted question evidence.
- Demote meta-note "answers" (very short notes on unreadable questions) to
  requires_review and queue them for admin review.

Usage: python scripts/fix_verifier_issues.py [--apply]
"""

import re
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
for p in (PROJECT_ROOT, PROJECT_ROOT / "backend"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from sqlalchemy import select  # noqa: E402

from app.db import SessionLocal  # noqa: E402
from app.models import (  # noqa: E402
    Answer,
    ContentReviewJob,
    PredictedQuestion,
    Question,
)

META_PATTERN = re.compile(
    r"(unreadable|cannot be recovered|no question|only .?marks|ocr (garbage|artifact)|"
    r"not enough (text|information)|header/footer)", re.I)


def main() -> None:
    apply = "--apply" in sys.argv
    stats = {"marks_mismatch_unlinked": 0, "dangling_ids_removed": 0,
             "meta_answers_demoted": 0, "review_jobs_added": 0}
    with SessionLocal() as db:
        existing_ids = set(db.scalars(select(Question.id)).all())
        for pq in db.scalars(select(PredictedQuestion)):
            changed = False
            related = pq.related_question_ids or []
            cleaned = [qid for qid in related if qid in existing_ids]
            if len(cleaned) != len(related):
                stats["dangling_ids_removed"] += len(related) - len(cleaned)
                pq.related_question_ids = cleaned
                changed = True
            if pq.answer_id is not None:
                answer = db.get(Answer, pq.answer_id)
                source = db.get(Question, answer.question_id) if answer else None
                if source is None or (
                    pq.marks is not None and source.marks is not None
                    and pq.marks != source.marks
                ):
                    pq.answer_id = None
                    stats["marks_mismatch_unlinked"] += 1
                    changed = True
            if changed and apply:
                pass
        for answer in db.scalars(select(Answer)):
            words = len((answer.content_md or "").split())
            if words >= 20 or not META_PATTERN.search(answer.content_md or ""):
                continue
            stats["meta_answers_demoted"] += 1
            if not apply:
                continue
            answer.quality_status = "requires_review"
            exists = db.scalar(select(ContentReviewJob).where(
                ContentReviewJob.entity_type == "question",
                ContentReviewJob.entity_id == answer.question_id,
                ContentReviewJob.status == "open",
            ))
            if exists is None:
                db.add(ContentReviewJob(
                    entity_type="question", entity_id=answer.question_id,
                    reason="Answer is a meta-note about unreadable OCR; needs manual review",
                ))
                stats["review_jobs_added"] += 1
        if apply:
            db.commit()
    print(("APPLIED " if apply else "DRY RUN ") + str(stats))


if __name__ == "__main__":
    main()
