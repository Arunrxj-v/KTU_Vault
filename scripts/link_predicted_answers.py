"""Link predicted questions to already-stored answers.

A predicted question is a historical question reused as a practice item, so when an
identical historical question (same normalized text) has a stored answer, the predicted
question can point at it. This never generates content - it only reuses exact matches.
"""

import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
for p in (PROJECT_ROOT, PROJECT_ROOT / "backend"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from sqlalchemy import select  # noqa: E402

from app.db import SessionLocal  # noqa: E402
from app.models import Answer, PredictedQuestion, Question  # noqa: E402
from ingestion.paper_loader import question_hash  # noqa: E402


def main() -> None:
    with SessionLocal() as db:
        answers_by_hash: dict[str, int] = {}
        rows = db.execute(
            select(Question.question_hash, Answer.id)
            .join(Answer, Answer.question_id == Question.id)
        ).all()
        for qhash, answer_id in rows:
            answers_by_hash.setdefault(qhash, answer_id)

        pending = db.scalars(
            select(PredictedQuestion).where(PredictedQuestion.answer_id.is_(None))
        ).all()
        linked = unlinked = 0
        for pq in pending:
            answer_id = answers_by_hash.get(question_hash(pq.question_text))
            if answer_id:
                pq.answer_id = answer_id
                linked += 1
            else:
                unlinked += 1
        db.commit()
        total = len(pending)
        print(f"linked={linked} unlinked={unlinked} (of {total} pending predicted questions)")


if __name__ == "__main__":
    main()
