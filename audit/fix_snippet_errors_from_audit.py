#!/usr/bin/env python3
"""Hide snippet images whose GPU audit found a second question or an exam header/footer."""
from __future__ import annotations

import argparse
import collections
import datetime as dt
import json
import sys
from pathlib import Path

PROJECT = Path("/home/arun/projects/KTU_Supply_Assist/KTU-SupplyPrep")
for path in (PROJECT, PROJECT / "backend"):
    if str(path) not in sys.path:
        sys.path.insert(0, str(path))

from sqlalchemy import select  # noqa: E402
from app.db import SessionLocal  # noqa: E402
from app.models import QuestionFigure  # noqa: E402

ISSUE_TYPES = {
    "POSSIBLE_MULTIPLE_QUESTIONS_IN_IMAGE",
    "ANOTHER_QUESTION_TEXT_IN_SNIPPET",
    "EXAM_HEADER_IN_IMAGE",
    "PAGE_FOOTER_IN_IMAGE",
    "HEADER_FOOTER_IN_OCR",
}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--report", default="/home/arun/projects/KTU_Supply_Assist/audit/snippet_gpu_report.json")
    ap.add_argument("--backup", default="/home/arun/projects/KTU_Supply_Assist/audit/snippet_fix_backup_20261230.json")
    ap.add_argument("--changes", default="/home/arun/projects/KTU_Supply_Assist/audit/snippet_fixes_applied_20261230.json")
    ap.add_argument("--apply", action="store_true")
    args = ap.parse_args()
    report = json.loads(Path(args.report).read_text())
    issues = report.get("question_issues", []) if isinstance(report, dict) else report
    targets: dict[int, list[str]] = {}
    counts = collections.Counter()
    for issue in issues:
        itype = issue.get("issue_type") or issue.get("defect_type")
        if itype not in ISSUE_TYPES:
            continue
        qid = int(issue["question_id"])
        targets.setdefault(qid, []).append(itype)
        counts[itype] += 1
    changes = []
    with SessionLocal() as db:
        figs = db.scalars(
            select(QuestionFigure).where(QuestionFigure.question_id.in_(list(targets)),
                                         QuestionFigure.kind == "snippet")
        ).all()
        by_q = collections.Counter(f.question_id for f in figs)
        for fig in figs:
            changes.append({
                "figure_id": fig.id,
                "question_id": fig.question_id,
                "file_path": fig.file_path,
                "old_kind": fig.kind,
                "old_verification_status": fig.verification_status,
                "issues": sorted(set(targets.get(fig.question_id, []))),
            })
            if args.apply:
                fig.kind = "page_fallback"
                fig.verification_status = "fallback_needs_manual_crop"
        if args.apply:
            db.commit()
    out = {
        "generated_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "issue_types": sorted(ISSUE_TYPES),
        "issue_counts": dict(counts),
        "target_questions": len(targets),
        "questions_with_snippet": len(by_q),
        "figures_hidden_or_would_hide": len(changes),
        "figures_per_question": dict(collections.Counter(by_q.values())) if by_q else {},
        "applied": bool(args.apply),
        "changes": changes,
    }
    Path(args.changes if args.apply else args.backup).write_text(json.dumps(out, indent=2))
    print(json.dumps({k: v for k, v in out.items() if k != "changes"}, indent=2))


if __name__ == "__main__":
    main()
