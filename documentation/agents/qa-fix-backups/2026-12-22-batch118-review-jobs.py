"""Batch 118: open ContentReviewJobs for three table-fragment rows of paper 1480.

Rows 23169-23171 (numbered 10/11/12) hold only dataset table cells from printed
Q18 b) ("Milk Butter Bread", ...), which is already captured by row 23168. They
are not questions and their page_fallback figures cannot be cropped into a
meaningful snippet. Idempotent: skips rows that already have a review job.
"""

import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[3]
for p in (PROJECT_ROOT, PROJECT_ROOT / "backend"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from sqlalchemy import select

from app.db import SessionLocal
from app.models import ContentReviewJob

ROWS = {
    23169: 'table fragment "Milk Butter Bread" - dataset row of printed Q18 b) (row 23168), not a question',
    23170: 'table fragment "Milk Bread Butter" - dataset row of printed Q18 b) (row 23168), not a question',
    23171: 'table fragment "Milk Bread Cooki Ketch" - dataset row of printed Q18 b) (row 23168), not a question',
}

with SessionLocal() as db:
    existing = set(db.scalars(
        select(ContentReviewJob.entity_id).where(
            ContentReviewJob.entity_type == "question",
            ContentReviewJob.entity_id.in_(list(ROWS)),
        )
    ))
    created = 0
    for qid, reason in ROWS.items():
        if qid in existing:
            continue
        db.add(ContentReviewJob(
            entity_type="question", entity_id=qid, status="open",
            reason=f"table fragment row (not a question): {reason}",
        ))
        created += 1
    db.commit()
    print(f"created {created} review jobs; existing {len(existing)}")
