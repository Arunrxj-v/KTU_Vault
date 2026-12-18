"""List unanswered questions grouped by identical text, for answer authoring.

Usage: python scripts/list_questions.py [--subject CST303] [--limit 20] [--unique]
"""

import argparse
import sys
from collections import defaultdict
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
for p in (PROJECT_ROOT, PROJECT_ROOT / "backend"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from sqlalchemy import select  # noqa: E402

from app.db import SessionLocal  # noqa: E402
from app.models import Answer, ExaminationPaper, Question, Subject  # noqa: E402


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--subject", default=None)
    parser.add_argument("--limit", type=int, default=200)
    parser.add_argument("--answered", action="store_true")
    args = parser.parse_args()

    with SessionLocal() as db:
        stmt = (
            select(Question, Subject.code, ExaminationPaper.exam_year,
                   ExaminationPaper.exam_month, Answer.id)
            .join(ExaminationPaper, Question.paper_id == ExaminationPaper.id)
            .join(Subject, Subject.id == ExaminationPaper.subject_id)
            .outerjoin(Answer, Answer.question_id == Question.id)
            .order_by(Subject.code, ExaminationPaper.exam_year, Question.id)
        )
        if args.subject:
            stmt = stmt.where(Subject.code == args.subject)
        if not args.answered:
            stmt = stmt.where(Answer.id.is_(None))
        rows = db.execute(stmt).all()

    groups: dict[str, list] = defaultdict(list)
    for q, code, year, month, answer_id in rows:
        key = q.question_hash
        groups[key].append((q, code, year, month, answer_id))

    shown = 0
    for key, members in groups.items():
        if shown >= args.limit:
            break
        q = members[0][0]
        ids = [m[0].id for m in members]
        marks = sorted({m[0].marks for m in members if m[0].marks})
        code = members[0][1]
        sessions = sorted({f"{m[3]} {m[2]}" for m in members})
        print(f"\n### [{code}] ids={ids} marks={marks or 'unknown'} sessions={sessions}")
        print(f"module={q.module_number} type={q.question_type} section={q.section} "
              f"Q{q.question_number}{q.subquestion or ''}")
        print(q.question_text.strip()[:1200])
        shown += 1
    print(f"\n{len(groups)} unique unanswered question groups ({len(rows)} questions).")


if __name__ == "__main__":
    main()
