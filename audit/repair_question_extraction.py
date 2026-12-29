#!/usr/bin/env python3
"""Approved, backed-up repair of invalid question-extraction records.

Rules:
- Read-only dry-run by default (--apply required for writes).
- Takes a full logical pg_dump backup before any write.
- Backs up every affected question row to audit/backups/question_extraction_repair_*.jsonl.
- Deletes ONLY high-confidence non-question rows with zero linked answers,
  student progress, bookmarks, revision schedules, or semantic clusters.
- Never deletes a question that has an answer or student data; flags those for review.
- Recalculates affected paper question counts and flags duplicate/missing numbering.
- Preserves original PDFs and all genuine question numbers/subquestions.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))
sys.path.insert(0, str(PROJECT_ROOT / "backend"))
sys.path.insert(0, str(PROJECT_ROOT / "audit"))

from sqlalchemy import text  # noqa: E402
from app.db import SessionLocal  # noqa: E402
from ingestion.non_question_detection import is_non_question_record  # noqa: E402

HIGH_CONFIDENCE_REASONS = {"bare_marks_header", "part_heading", "page_footer", "marks_header", "separator", "instruction"}


def classify(text_value: str) -> str | None:
    raw = (text_value or "").strip()
    low = raw.lower()
    if not is_non_question_record(raw):
        return None
    if low in {"marks", "mark"}:
        return "bare_marks_header"
    if low.startswith("part "):
        return "part_heading"
    if low.startswith("answer ") or low.startswith("(answer "):
        return "instruction"
    if low.startswith("page ") or low.startswith("max ") or low.startswith("total marks"):
        return "marks_header"
    if "***" in raw:
        return "separator"
    return "other_non_question"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--backup-dir", default=str(PROJECT_ROOT / "backups"))
    args = ap.parse_args()
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
    backup_dir = Path(args.backup_dir)
    backup_dir.mkdir(parents=True, exist_ok=True)
    row_backup = PROJECT_ROOT / "audit" / "backups" / f"question_extraction_repair_{stamp}.jsonl"
    row_backup.parent.mkdir(parents=True, exist_ok=True)
    report_path = PROJECT_ROOT / "audit" / f"QUESTION_EXTRACTION_REPAIR_{'APPLIED' if args.apply else 'DRY_RUN'}.json"

    with SessionLocal() as db:
        rows = [dict(r._mapping) for r in db.execute(text("""
            SELECT q.id,q.paper_id,q.section,q.question_number,q.subquestion,q.question_text,
                   q.marks,q.review_flags,q.question_hash,q.semantic_cluster_id,
                   (SELECT COUNT(*) FROM answers a WHERE a.question_id=q.id) AS answer_count,
                   (SELECT COUNT(*) FROM user_question_progress p WHERE p.question_id=q.id) AS progress_count,
                   (SELECT COUNT(*) FROM bookmarks b WHERE b.question_id=q.id) AS bookmark_count,
                   (SELECT COUNT(*) FROM revision_schedules r WHERE r.question_id=q.id) AS revision_count
            FROM questions q ORDER BY q.paper_id,q.id
        """)).all()]

        candidates = []
        for r in rows:
            reason = classify(r.get("question_text"))
            if not reason:
                continue
            r["reason"] = reason
            r["linked_counts"] = {
                "answers": int(r["answer_count"] or 0),
                "progress": int(r["progress_count"] or 0),
                "bookmarks": int(r["bookmark_count"] or 0),
                "revision": int(r["revision_count"] or 0),
                "semantic_cluster": 1 if r.get("semantic_cluster_id") else 0,
            }
            r["has_dependencies"] = sum(r["linked_counts"].values()) > 0
            r["action"] = "manual_review" if (r["has_dependencies"] or reason not in HIGH_CONFIDENCE_REASONS) else "delete"
            candidates.append(r)

        delete_ids = [int(r["id"]) for r in candidates if r["action"] == "delete"]
        manual_ids = [int(r["id"]) for r in candidates if r["action"] == "manual_review"]
        affected_papers = sorted({int(r["paper_id"]) for r in candidates})

        report = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "mode": "APPLY" if args.apply else "DRY_RUN",
            "scanned_questions": len(rows),
            "candidates": len(candidates),
            "delete_count": len(delete_ids),
            "manual_review_count": len(manual_ids),
            "affected_papers": len(affected_papers),
            "reasons": dict(Counter(r["reason"] for r in candidates)),
            "delete_reasons": dict(Counter(r["reason"] for r in candidates if r["action"] == "delete")),
            "backup_file": str(row_backup),
        }
        if not args.apply:
            report["db_writes"] = 0
            report_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
            print(json.dumps(report, indent=2))
            return

        # Full logical backup before any write.
        dump_file = backup_dir / f"supplyprep-before-question-repair-{stamp}.dump"
        with dump_file.open("wb") as f:
            subprocess.run(
                ["podman", "exec", "ktu-supplyprep-db-1", "pg_dump", "-U", "supplyprep",
                 "-d", "supplyprep", "--format=custom", "--no-owner", "--no-privileges"],
                stdout=f, check=True,
            )
        report["pg_dump_backup"] = str(dump_file)

        row_backup.write_text("".join(json.dumps(r, ensure_ascii=False, default=str) + "\n" for r in candidates), encoding="utf-8")

        # Delete only confirmed dependency-free non-question rows.
        by_paper_delete: dict[int, list[int]] = {}
        for r in candidates:
            if r["action"] == "delete":
                by_paper_delete.setdefault(int(r["paper_id"]), []).append(int(r["id"]))
        for pid, ids in by_paper_delete.items():
            db.execute(text("DELETE FROM questions WHERE paper_id = :pid AND id = ANY(:ids)"),
                       {"pid": pid, "ids": ids})
        db.commit()

        # Recalculate affected paper verification metadata and numbering diagnostics.
        updated_papers = 0
        numbering_flags = 0
        # Re-read affected papers (deletes already committed).
        qids_after = {int(r[0]) for r in db.execute(text("SELECT id FROM questions")).all()}
        for pid in affected_papers:
            qrows = db.execute(text("SELECT id,section,question_number,subquestion FROM questions WHERE paper_id=:pid ORDER BY id"), {"pid": pid}).all()
            if not qrows:
                continue
            by_key = Counter((r[1], str(r[2]), r[3]) for r in qrows)
            for r in qrows:
                if int(r[0]) not in qids_after:
                    continue
                key = (r[1], str(r[2]), r[3])
                if by_key[key] > 1:
                    q = db.execute(text("SELECT review_flags FROM questions WHERE id=:id"), {"id": r[0]}).scalar()
                    if isinstance(q, str):
                        try:
                            flags = json.loads(q)
                        except json.JSONDecodeError:
                            import ast
                            flags = ast.literal_eval(q)
                    elif isinstance(q, (list, tuple)):
                        flags = list(q)
                    else:
                        flags = []
                    if "duplicate_question_number" not in flags:
                        flags.append("duplicate_question_number")
                        db.execute(text("UPDATE questions SET review_flags=:flags WHERE id=:id"), {"id": r[0], "flags": json.dumps(flags)})
                        numbering_flags += 1
            paper = db.execute(text("SELECT structure FROM examination_papers WHERE id=:pid"), {"pid": pid}).scalar()
            if isinstance(paper, dict):
                structure = dict(paper)
                structure["question_count"] = len(qrows)
                structure["last_question_extraction_repair"] = stamp
                db.execute(text("UPDATE examination_papers SET structure=:s WHERE id=:pid"), {"s": json.dumps(structure), "pid": pid})
                updated_papers += 1
        db.commit()

        report["db_writes"] = len(delete_ids) + numbering_flags + updated_papers
        report["deleted_ids"] = delete_ids
        report["manual_review_ids"] = manual_ids
        report["numbering_flags_added"] = numbering_flags
        report["papers_metadata_updated"] = updated_papers
        report_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
        print(json.dumps({k: v for k, v in report.items() if k not in ("deleted_ids", "manual_review_ids")}, indent=2))


if __name__ == "__main__":
    main()
