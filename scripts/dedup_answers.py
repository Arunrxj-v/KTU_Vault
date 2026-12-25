"""Remove duplicate answer rows on the same question (concurrent loader race).

Keeps the lowest answer id; only removes rows whose content is identical to the kept
row. Re-points predicted questions before deletion.
"""

from __future__ import annotations

import json
import sys

PROJECT_ROOT = __import__("pathlib").Path(__file__).resolve().parents[1]
for p in (PROJECT_ROOT, PROJECT_ROOT / "backend"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from sqlalchemy import func, select, update  # noqa: E402

from app.db import SessionLocal  # noqa: E402
from app.models import Answer, PredictedQuestion  # noqa: E402


def main() -> None:
    removed = conflicts = 0
    with SessionLocal() as db:
        dups = db.execute(
            select(Answer.question_id, func.count(Answer.id))
            .group_by(Answer.question_id).having(func.count(Answer.id) > 1)
        ).all()
        for qid, _ in dups:
            rows = db.scalars(
                select(Answer).where(Answer.question_id == qid).order_by(Answer.id)
            ).all()
            keep = rows[0]
            for extra in rows[1:]:
                if extra.content_md != keep.content_md:
                    conflicts += 1
                    continue
                db.execute(
                    update(PredictedQuestion)
                    .where(PredictedQuestion.answer_id == extra.id)
                    .values(answer_id=keep.id)
                )
                db.delete(extra)
                removed += 1
        db.commit()
    print(json.dumps({"removed_duplicates": removed, "differing_content_kept": conflicts}))


if __name__ == "__main__":
    main()
