#!/usr/bin/env python3
"""Hide any snippet whose current rendered block still spans >1 printed question.

Uses the corrected block locator, not the stale question_snippets.jsonl boxes.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

PROJECT = Path("/home/arun/projects/KTU_Supply_Assist/KTU-SupplyPrep")
for path in (PROJECT, PROJECT / "backend"):
    if str(path) not in sys.path:
        sys.path.insert(0, str(path))

AUDIT = Path(__file__).resolve().parent
sys.path.insert(0, str(AUDIT))

from fix_thin_snippets import (  # noqa: E402
    NUMBER_ONLY, NUMBER_PREFIX, find_block, line_baselines,
)
from generate_question_snippets import page_data  # noqa: E402

from sqlalchemy import select  # noqa: E402
from app.db import SessionLocal  # noqa: E402
from app.models import (  # noqa: E402
    ExaminationPaper, Question, QuestionFigure, SourceDocument,
)

REPORT = AUDIT / "multi-question-snippets-hidden-20261230.json"
SECTION = re.compile(r"^(PART\s+[AB]|Modul[e\u20ac]|OR)\b", re.I)


def markers_in_block(lines, start, end):
    nums = set()
    headers = []
    for i in range(start, end):
        text = lines[i][1].strip()
        b = lines[i][0]
        m = NUMBER_ONLY.match(text) or NUMBER_PREFIX.match(text)
        if m and 1 <= int(m.group(1)) <= 40 and b[0] <= 180:
            nums.add(int(m.group(1)))
        if SECTION.match(text):
            headers.append(text[:40])
    return sorted(nums), headers


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    args = ap.parse_args()
    with SessionLocal() as db:
        rows = db.execute(
            select(Question.id, Question.paper_id, Question.question_text,
                   Question.source_page, Question.question_number,
                   SourceDocument.file_path, QuestionFigure.id)
            .join(QuestionFigure, QuestionFigure.question_id == Question.id)
            .join(ExaminationPaper, ExaminationPaper.id == Question.paper_id)
            .join(SourceDocument, SourceDocument.id == ExaminationPaper.source_document_id)
            .where(QuestionFigure.kind == "snippet",
                   Question.source_page.is_not(None),
                   SourceDocument.file_path.is_not(None),
                   SourceDocument.file_path != "")
            .distinct()
            .order_by(Question.id)
        ).all()
        found = []
        for qid, pid, text, page, qno, path, fig_id in rows:
            try:
                lines, _images, width, _h = page_data(path, int(page))
                bl = line_baselines(path, int(page), lines)
                qn = int(qno) if str(qno).isdigit() else None
                start, end = find_block(lines, text or "", qn, width, bl)
                nums, headers = markers_in_block(lines, start, end)
                if len(nums) > 1 or headers:
                    found.append({"figure_id": fig_id, "question_id": qid,
                                  "page": int(page), "numbers": nums,
                                  "headers": headers,
                                  "text": (text or "")[:160]})
                    if args.apply:
                        fig = db.get(QuestionFigure, fig_id)
                        if fig:
                            fig.kind = "page_fallback"
                            fig.verification_status = "fallback_needs_manual_crop"
            except Exception as exc:  # noqa: BLE001
                continue
        if args.apply:
            db.commit()
    REPORT.write_text(json.dumps(found, indent=2))
    print(json.dumps({"flagged": len(found), "apply": args.apply,
                      "examples": found[:5]}, indent=2))


if __name__ == "__main__":
    main()
