#!/usr/bin/env python3
"""Recalculate question counts, semantic clusters and progress statistics after repair."""
from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "backend"))

from sqlalchemy import text  # noqa: E402
from app.db import SessionLocal  # noqa: E402

OUT = ROOT / "audit" / "REPAIR_STATISTICS.json"


def main() -> None:
    with SessionLocal() as db:
        stats = {
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "questions": db.execute(text("SELECT COUNT(*) FROM questions")).scalar(),
            "papers": db.execute(text("SELECT COUNT(*) FROM examination_papers")).scalar(),
            "subjects": db.execute(text("SELECT COUNT(*) FROM subjects")).scalar(),
            "answers": db.execute(text("SELECT COUNT(*) FROM answers")).scalar(),
            "orphan_answers": db.execute(text("SELECT COUNT(*) FROM answers a LEFT JOIN questions q ON q.id=a.question_id WHERE q.id IS NULL")).scalar(),
            "semantic_clusters": db.execute(text("SELECT COUNT(DISTINCT semantic_cluster_id) FROM questions WHERE semantic_cluster_id IS NOT NULL")).scalar(),
            "user_question_progress": db.execute(text("SELECT COUNT(*) FROM user_question_progress")).scalar(),
            "revision_schedules": db.execute(text("SELECT COUNT(*) FROM revision_schedules")).scalar(),
            "bookmarks": db.execute(text("SELECT COUNT(*) FROM bookmarks")).scalar(),
            "duplicate_number_groups": db.execute(text("""
                SELECT COUNT(*) FROM (
                  SELECT paper_id,section,question_number,subquestion
                  FROM questions GROUP BY 1,2,3,4 HAVING COUNT(*)>1
                ) t
            """)).scalar(),
            "hut300_paper_2789": {
                "questions": db.execute(text("SELECT COUNT(*) FROM questions WHERE paper_id=2789")).scalar(),
                "first_question": db.execute(text("SELECT question_number,question_text FROM questions WHERE paper_id=2789 ORDER BY id LIMIT 1")).first(),
                "part_a_numbers": [r[0] for r in db.execute(text("SELECT question_number FROM questions WHERE paper_id=2789 AND section='Part A' ORDER BY id")).all()],
            },
        }
    qtv = json.loads((ROOT / "data" / "question-topic-videos.json").read_text())
    qids = set()
    with SessionLocal() as db:
        qids = {str(r[0]) for r in db.execute(text("SELECT id FROM questions")).all()}
    stats["youtube_mappings"] = len(qtv["videos"])
    stats["orphan_youtube_mappings"] = sum(1 for k in qtv["videos"] if str(k) not in qids)
    OUT.write_text(json.dumps(stats, indent=2, default=str), encoding="utf-8")
    print(json.dumps(stats, indent=2, default=str))


if __name__ == "__main__":
    main()
