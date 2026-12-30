#!/usr/bin/env python3
"""Re-render paper 2622 snippets from the corrected question texts."""
from __future__ import annotations

import sys
import time
from pathlib import Path

PROJECT = Path("/home/arun/projects/KTU_Supply_Assist/KTU-SupplyPrep")
for path in (PROJECT, PROJECT / "backend"):
    if str(path) not in sys.path:
        sys.path.insert(0, str(path))

AUDIT = Path("/home/arun/.local/share/ktu-supplyprep/audit")
sys.path.insert(0, str(AUDIT))

from fix_thin_snippets import render  # noqa: E402
from sqlalchemy import select  # noqa: E402
from app.db import SessionLocal  # noqa: E402
from app.models import ExaminationPaper, Question, QuestionFigure, SourceDocument  # noqa: E402

PAPER_ID = 2622


def main() -> None:
    version = int(time.time())
    with SessionLocal() as db:
        paper = db.get(ExaminationPaper, PAPER_ID)
        source = db.get(SourceDocument, paper.source_document_id)
        rows = db.execute(
            select(Question).where(Question.paper_id == PAPER_ID).order_by(Question.id)
        ).scalars().all()
        ok = fail = 0
        for q in rows:
            img = PROJECT / "data" / "extracted-figures" / "snippets" / f"paper-{PAPER_ID}" / f"q{q.id}.png"
            from PIL import Image
            h = Image.open(img).height if img.exists() else 0
            row = {
                "question_id": q.id, "paper_id": PAPER_ID, "question_text": q.question_text or "",
                "page": int(q.source_page or 1), "qno": q.question_number, "section": q.section,
                "path": source.file_path, "height": h,
            }
            res = render(row)
            fig = db.scalar(
                select(QuestionFigure).where(QuestionFigure.question_id == q.id,
                                             QuestionFigure.kind.in_(("snippet", "page_fallback")))
            )
            if res.get("ok"):
                ok += 1
                if fig is None:
                    fig = QuestionFigure(question_id=q.id, file_path="", caption="Original question paper snippet")
                    db.add(fig)
                fig.kind = "snippet"
                fig.verification_status = "auto_cropped"
                fig.file_path = f"/figures/snippets/paper-{PAPER_ID}/q{q.id}.png?v={version}"
                fig.caption = f"Original question paper snippet (page {q.source_page or 1})"
                fig.source_page = q.source_page
            else:
                fail += 1
                print("render failed", q.id, res)
        db.commit()
    print({"paper": PAPER_ID, "questions": len(rows), "rendered": ok, "failed": fail})


if __name__ == "__main__":
    main()
