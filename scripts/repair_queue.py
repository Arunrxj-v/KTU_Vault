"""Build repair assignments for specific defective answers flagged by the verifier."""

from __future__ import annotations

import json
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
    Branch, CurriculumMapping, ExaminationPaper, Module, Question, Scheme, Subject, Syllabus,
)

ORCH = PROJECT_ROOT / "data" / "generated-answers" / "orchestration"
REPORT = ORCH / "verifier-report-midrun.md"
REPAIR_DIR = ORCH / "repair-assignments"
CHUNK = 25


def main() -> None:
    text = REPORT.read_text()
    short_ids: list[int] = []
    in_table = False
    for line in text.splitlines():
        if line.startswith("### 3.3 Too short for marks"):
            in_table = True
            continue
        if in_table and line.startswith("### "):
            break
        if in_table:
            m = re.match(r"^\|\s*(\d+)\s*\|", line)
            if m:
                short_ids.append(int(m.group(1)))
    extra = [20336, 3848, 28440, 23163, 51869]
    ids = sorted(set(short_ids) | set(extra))
    print(f"repair targets: {len(short_ids)} too-short + {len(extra)} sample/math = {len(ids)}")

    REPAIR_DIR.mkdir(parents=True, exist_ok=True)
    with SessionLocal() as db:
        for start in range(0, len(ids), CHUNK):
            chunk = ids[start:start + CHUNK]
            rows = db.execute(
                select(Question.id, Question.question_text, Question.marks,
                       Question.module_number, Question.question_number,
                       ExaminationPaper.exam_year, ExaminationPaper.exam_month,
                       ExaminationPaper.exam_type, Subject.code, Subject.name, Scheme.code)
                .join(ExaminationPaper, ExaminationPaper.id == Question.paper_id)
                .join(Subject, Subject.id == ExaminationPaper.subject_id)
                .join(Scheme, Scheme.id == Subject.scheme_id)
                .where(Question.id.in_(chunk)).order_by(Question.id)
            ).all()
            payload = {
                "unit_id": f"repair-{start // CHUNK + 1}",
                "subject": {"code": "MULTI", "name": "Verifier-flagged answer repairs"},
                "syllabus_modules": {},
                "questions": [
                    {"question_id": qid, "question_text": qtext, "marks": marks,
                     "module_number": mod, "question_number": qno,
                     "paper": f"{month} {year} ({etype})", "subject_code": code}
                    for (qid, qtext, marks, mod, qno, year, month, etype, code, name, scheme)
                    in rows
                ],
            }
            path = REPAIR_DIR / f"repair-{start // CHUNK + 1}.json"
            path.write_text(json.dumps(payload, indent=2, ensure_ascii=False))
            print(path.name, len(payload["questions"]))


if __name__ == "__main__":
    main()
