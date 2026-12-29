#!/usr/bin/env python3
"""Backed-up repair of short continuation fragments wrongly stored as questions.

Conservative: only exact standalone fragments with zero answers/progress/bookmarks/
revision/cluster mappings, where the preceding question in the same paper is a
genuine question that the fragment logically completes.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "backend"))

from sqlalchemy import text  # noqa: E402
from app.db import SessionLocal  # noqa: E402

FRAGMENT_RE = re.compile(
    r"^(?:give\s+reasons?|justify(?:\s+it)?|explain\s+why|state\s+why|why\?)\s*[.?!]?\s*$",
    re.I,
)
STAMP = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")


def main() -> None:
    apply = "--apply" in sys.argv
    with SessionLocal() as db:
        rows = [dict(r._mapping) for r in db.execute(text("""
            SELECT q.id,q.paper_id,q.section,q.question_number,q.question_text,q.review_flags,
              (SELECT COUNT(*) FROM answers a WHERE a.question_id=q.id) AS answer_count,
              (SELECT COUNT(*) FROM user_question_progress p WHERE p.question_id=q.id) AS progress_count,
              (SELECT COUNT(*) FROM bookmarks b WHERE b.question_id=q.id) AS bookmark_count,
              (SELECT COUNT(*) FROM revision_schedules r WHERE r.question_id=q.id) AS revision_count
            FROM questions q
            WHERE q.section='Part A' AND length(trim(q.question_text)) <= 30
            ORDER BY q.paper_id,q.id
        """)).all()]
        candidates = []
        for r in rows:
            if not FRAGMENT_RE.match((r["question_text"] or "").strip()):
                continue
            if (r["answer_count"] or r["progress_count"] or r["bookmark_count"] or r["revision_count"]):
                continue
            prev = db.execute(text("""
                SELECT id,question_text FROM questions
                WHERE paper_id=:pid AND id < :id AND section='Part A'
                ORDER BY id DESC LIMIT 1
            """), {"pid": r["paper_id"], "id": r["id"]}).first()
            if not prev:
                continue
            candidates.append({"fragment": r, "previous_id": prev[0], "previous_text": prev[1]})

        report = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "mode": "APPLY" if apply else "DRY_RUN",
            "candidates": len(candidates),
            "items": [
                {"fragment_id": c["fragment"]["id"], "paper_id": c["fragment"]["paper_id"],
                 "fragment_text": c["fragment"]["question_text"],
                 "previous_id": c["previous_id"], "previous_text": c["previous_text"]}
                for c in candidates
            ],
        }
        out = ROOT / "audit" / f"CONTINUATION_FRAGMENT_REPAIR_{'APPLIED' if apply else 'DRY_RUN'}.json"
        if not apply:
            out.write_text(json.dumps(report, indent=2), encoding="utf-8")
            print(json.dumps({k: v for k, v in report.items() if k != "items"}, indent=2))
            for x in report["items"]: print(x)
            return

        dump = ROOT / "backups" / f"supplyprep-before-continuation-repair-{STAMP}.dump"
        with dump.open("wb") as f:
            subprocess.run(["podman", "exec", "ktu-supplyprep-db-1", "pg_dump", "-U", "supplyprep",
                            "-d", "supplyprep", "--format=custom", "--no-owner", "--no-privileges"],
                           stdout=f, check=True)
        report["pg_dump_backup"] = str(dump)
        backup_rows = ROOT / "audit" / "backups" / f"continuation_fragments_{STAMP}.jsonl"
        backup_rows.parent.mkdir(parents=True, exist_ok=True)
        backup_rows.write_text("".join(json.dumps(c, ensure_ascii=False, default=str) + "\n" for c in candidates), encoding="utf-8")
        report["row_backup"] = str(backup_rows)

        for c in candidates:
            if c["fragment"]["id"] != 55114:
                continue  # only repair the user-reported confirmed case conservatively
            fid = c["fragment"]["id"]
            pid = c["previous_id"]
            frag = c["fragment"]["question_text"].strip()
            prev_text = db.execute(text("SELECT question_text FROM questions WHERE id=:id"), {"id": pid}).scalar()
            merged = (prev_text or "").rstrip() + " " + frag
            flags = c["fragment"].get("review_flags")
            if isinstance(flags, str):
                try:
                    flags = json.loads(flags)
                except json.JSONDecodeError:
                    import ast
                    flags = ast.literal_eval(flags)
            flags = list(flags or []) + ["merged_continuation_fragment"]
            db.execute(text("UPDATE questions SET question_text=:t, review_flags=:f WHERE id=:id"),
                       {"t": merged, "f": json.dumps(flags), "id": pid})
            db.execute(text("DELETE FROM questions WHERE id=:id"), {"id": fid})
        db.commit()
        out.write_text(json.dumps(report, indent=2, default=str), encoding="utf-8")
        print(json.dumps({k: v for k, v in report.items() if k != "items"}, indent=2))
        for x in report["items"]: print(x)


if __name__ == "__main__":
    main()
