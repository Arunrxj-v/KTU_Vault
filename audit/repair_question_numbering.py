#!/usr/bin/env python3
"""Repair shifted sequential Part A numbering after deleting phantom header rows.

Only affects papers with a confirmed high-confidence high-confidence bare 'Marks'
header deletion (recorded in audit/backups/question_extraction_repair_*.jsonl).
Never touches answers/videos/progress; question IDs stay stable.
"""
from __future__ import annotations

import glob
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))
sys.path.insert(0, str(PROJECT_ROOT / "backend"))

from sqlalchemy import text  # noqa: E402
from app.db import SessionLocal  # noqa: E402

BACKUP_GLOB = str(PROJECT_ROOT / "audit" / "backups" / "question_extraction_repair_*.jsonl")


def deleted_marks_papers() -> dict[int, list[int]]:
    out: dict[int, list[int]] = {}
    for path in sorted(glob.glob(BACKUP_GLOB)):
        for line in Path(path).read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            r = json.loads(line)
            if r.get("reason") == "bare_marks_header" and r.get("action") == "delete":
                out.setdefault(int(r["paper_id"]), []).append(int(r["id"]))
    return out


def main() -> None:
    affected = deleted_marks_papers()
    report = {"generated_at": datetime.now(timezone.utc).isoformat(), "mode": "APPLY", "papers_checked": len(affected), "papers_updated": 0, "questions_updated": 0, "changes": []}
    with SessionLocal() as db:
        for pid, deleted_ids in affected.items():
            rows = [dict(r._mapping) for r in db.execute(text(
                "SELECT id,section,question_number,question_text,review_flags FROM questions WHERE paper_id=:pid ORDER BY id"
            ), {"pid": pid}).all()]
            # Only shift when first Part A top-level numeric number is 2 and no 1 exists.
            part_a = [r for r in rows if r["section"] == "Part A" and str(r["question_number"] or "").isdigit()]
            if not part_a:
                continue
            nums = sorted(int(r["question_number"]) for r in part_a)
            if nums[0] != 2 or 1 in nums:
                continue
            # Confirm at least one deleted record was Part A with question_number 1.
            deleted_q1 = False
            for did in deleted_ids:
                d = db.execute(text("SELECT review_flags FROM questions WHERE id=:id"), {"id": did}).first()
                if d is None:
                    deleted_q1 = True  # deleted by previous repair
                    break
            if not deleted_q1:
                continue
            for r in rows:
                if r["section"] != "Part A" or not str(r["question_number"] or "").isdigit():
                    continue
                old = str(r["question_number"])
                new = str(int(old) - 1)
                flags = r.get("review_flags")
                if isinstance(flags, str):
                    try:
                        flags = json.loads(flags)
                    except json.JSONDecodeError:
                        import ast
                        flags = ast.literal_eval(flags)
                elif isinstance(flags, (list, tuple)):
                    flags = list(flags)
                else:
                    flags = []
                if "numbering_repaired_after_header_deletion" not in flags:
                    flags.append("numbering_repaired_after_header_deletion")
                db.execute(text("UPDATE questions SET question_number=:n, review_flags=:f WHERE id=:id"),
                           {"n": new, "f": json.dumps(flags), "id": r["id"]})
                report["questions_updated"] += 1
                if len(report["changes"]) < 40:
                    report["changes"].append({"paper_id": pid, "question_id": r["id"], "old": old, "new": new})
            report["papers_updated"] += 1
        db.commit()
    Path(PROJECT_ROOT / "audit" / "QUESTION_NUMBERING_REPAIR.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps({k: v for k, v in report.items() if k != "changes"}, indent=2))


if __name__ == "__main__":
    main()
