#!/usr/bin/env python3
"""Re-render every question snippet with the corrected block boundaries.

The previous pass only re-rendered thin crops; a bug in the boundary comparison
could leave a crop spanning two or more printed questions. This pass applies the
fixed locator to all snippet figures and writes a report of old/new heights.
"""
from __future__ import annotations

import json
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

from PIL import Image

PROJECT = Path("/home/arun/projects/KTU_Supply_Assist/KTU-SupplyPrep")
for path in (PROJECT, PROJECT / "backend"):
    if str(path) not in sys.path:
        sys.path.insert(0, str(path))

AUDIT = Path(__file__).resolve().parent
sys.path.insert(0, str(AUDIT))

from fix_thin_snippets import render  # noqa: E402

from sqlalchemy import select  # noqa: E402
from app.db import SessionLocal  # noqa: E402
from app.models import (  # noqa: E402
    ExaminationPaper, Question, QuestionFigure, SourceDocument,
)


def load_rows() -> list[dict]:
    with SessionLocal() as db:
        rows = db.execute(
            select(Question.id, Question.paper_id, Question.question_text,
                   Question.source_page, Question.question_number, Question.section,
                   SourceDocument.file_path)
            .join(QuestionFigure, QuestionFigure.question_id == Question.id)
            .join(ExaminationPaper, ExaminationPaper.id == Question.paper_id)
            .join(SourceDocument, SourceDocument.id == ExaminationPaper.source_document_id)
            .where(QuestionFigure.kind == "snippet",
                   Question.source_page.is_not(None),
                   SourceDocument.file_path.is_not(None),
                   SourceDocument.file_path != "")
            .distinct()
            .order_by(Question.paper_id, Question.source_page, Question.id)
        ).all()
    out = []
    for qid, pid, text, page, qno, section, path in rows:
        img = PROJECT / "data" / "extracted-figures" / "snippets" / f"paper-{pid}" / f"q{qid}.png"
        if not img.exists():
            continue
        try:
            with Image.open(img) as im:
                h = im.height
        except Exception:
            continue
        out.append({"question_id": qid, "paper_id": pid, "question_text": text or "",
                    "page": int(page), "qno": qno, "section": section,
                    "path": path, "height": h})
    return out


def main() -> None:
    workers = int(os.environ.get("WORKERS", "4"))
    limit = int(os.environ.get("LIMIT", "0"))
    rows = load_rows()
    if limit:
        rows = rows[:limit]
    print(f"rows={len(rows)} workers={workers}", flush=True)
    report = AUDIT / "snippet-rerender-all-20261230.jsonl"
    ok = fail = changed = 0
    t0 = time.monotonic()
    with report.open("w") as fh, ProcessPoolExecutor(max_workers=workers) as pool:
        futures = [pool.submit(render, r) for r in rows]
        for i, fut in enumerate(as_completed(futures), 1):
            res = fut.result()
            fh.write(json.dumps(res) + "\n")
            if res.get("ok"):
                ok += 1
                if res.get("old_h") != res.get("new_h"):
                    changed += 1
            else:
                fail += 1
            if i % 2000 == 0:
                fh.flush()
                print(f"progress {i}/{len(rows)} ok={ok} fail={fail} changed={changed} "
                      f"elapsed={time.monotonic()-t0:.0f}s", flush=True)
    print(f"DONE total={len(rows)} ok={ok} fail={fail} changed={changed} "
          f"elapsed={time.monotonic()-t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
