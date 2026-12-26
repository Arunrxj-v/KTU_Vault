#!/usr/bin/env python3
"""Read-only dry-run scan of KTU Vault question extraction integrity.

No database writes, no production changes. Produces a deterministic JSON/Markdown
report of non-question candidates, numbering anomalies, and dependent record counts.
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))
sys.path.insert(0, str(PROJECT_ROOT / "backend"))
sys.path.insert(0, str(PROJECT_ROOT / "audit"))

from sqlalchemy import text  # noqa: E402
from app.db import SessionLocal  # noqa: E402
from ingestion.non_question_detection import is_non_question_record  # noqa: E402

OUT_JSON = PROJECT_ROOT / "audit" / "QUESTION_EXTRACTION_DRY_RUN.json"
OUT_MD = PROJECT_ROOT / "audit" / "QUESTION_EXTRACTION_DRY_RUN.md"

SQL = """
SELECT q.id, q.paper_id, q.section, q.question_number, q.subquestion,
       q.question_text, q.marks, q.review_flags, q.question_hash,
       q.semantic_cluster_id,
       p.subject_id, s.code AS subject_code, s.name AS subject_name,
       p.exam_year, p.exam_month,
       (SELECT COUNT(*) FROM answers a WHERE a.question_id = q.id) AS answer_count
FROM questions q
JOIN examination_papers p ON p.id = q.paper_id
JOIN subjects s ON s.id = p.subject_id
ORDER BY q.paper_id, q.id
"""

OTHER_NON_QUESTION_RE = re.compile(
    r"^(?:page\s*\d+\s*(?:of\s*\d+)?|\d+\s*of\s*\d+|\*{2,}|\|?\s*q(?:n|\.?\s*no\.?)\s*\|.*(?:question|marks?)|\(?answer\s+(?:all|any|one|two)\b.*|mark|max\.?\s*marks|total\s*marks|part\s*[ab8]\b.*)$",
    re.I,
)


def classify(text_value: str) -> str | None:
    raw = (text_value or "").strip()
    low = raw.lower()
    if is_non_question_record(raw):
        if low in {"marks", "mark"}:
            return "bare_marks_header"
        if re.fullmatch(r"\d{1,3}", raw):
            return "numeric_only_record"
        if low.startswith("part "):
            # PART C/D/E may be a genuine section prefix on real question text;
            # only classify pure headings/instructions as non-question.
            if re.fullmatch(r"part\s*[ab8cde](?:\s*\([^)]*\))?[\s.:;\-]*", raw, re.I) or "answer" in low or low.endswith("marks"):
                return "part_heading"
            return None
        if re.match(r"^\(?answer\s+(?:all|any|one|two|three|four|five)\b", raw, re.I):
            return "instruction"
        if low.startswith("page ") or re.fullmatch(r"\d+\s*of\s*\d+", low):
            return "page_footer"
        if re.match(r"^(?:max\.?\s*marks|total\s*marks)\s*[:\-]?\s*\d*\s*$", raw, re.I):
            return "marks_header"
        if "***" in raw:
            return "separator"
        return "non_question_pattern"
    if OTHER_NON_QUESTION_RE.match(raw) and not re.match(r"^part\s*[cde]\b.*[a-z]{4,}", raw, re.I):
        return "non_question_pattern"
    return None


def main() -> None:
    with SessionLocal() as db:
        rows = [dict(r._mapping) for r in db.execute(text(SQL)).all()]
        progress_rows = [dict(r._mapping) for r in db.execute(text("SELECT question_id FROM user_question_progress")).all()]
        bookmark_rows = [dict(r._mapping) for r in db.execute(text("SELECT question_id FROM bookmarks")).all()]
        revision_rows = [dict(r._mapping) for r in db.execute(text("SELECT question_id FROM revision_schedules")).all()]

    protected = {
        "user_question_progress": {int(r["question_id"]) for r in progress_rows if r.get("question_id")},
        "bookmarks": {int(r["question_id"]) for r in bookmark_rows if r.get("question_id")},
        "revision_schedules": {int(r["question_id"]) for r in revision_rows if r.get("question_id")},
    }

    candidates = []
    by_paper = defaultdict(list)
    by_reason = Counter()
    duplicate_groups = defaultdict(list)
    paper_sections = defaultdict(lambda: defaultdict(list))
    answer_linked_candidates = 0
    progress_linked_candidates = 0

    for r in rows:
        qid = int(r["id"])
        reason = classify(r.get("question_text"))
        if reason:
            r["reason"] = reason
            r["answer_count"] = int(r.get("answer_count") or 0)
            r["linked_progress"] = sorted(k for k, ids in protected.items() if qid in ids)
            if r["answer_count"] > 0:
                answer_linked_candidates += 1
            if r["linked_progress"]:
                progress_linked_candidates += 1
            candidates.append(r)
            by_paper[int(r["paper_id"])].append(r)
            by_reason[reason] += 1
        key = (int(r["paper_id"]), r.get("section"), str(r.get("question_number")), r.get("subquestion"))
        duplicate_groups[key].append(qid)
        if reason is None and str(r.get("question_number") or "").isdigit() and r.get("subquestion") is None:
            paper_sections[int(r["paper_id"])][r.get("section")].append(int(str(r["question_number"])))

    duplicates = [
        {"key": list(k), "question_ids": v}
        for k, v in duplicate_groups.items() if len(v) > 1
    ]
    missing = []
    for pid, sections in paper_sections.items():
        for section, nums in sections.items():
            lo, hi = min(nums), max(nums)
            if lo < 1 or hi > 200 or hi - lo > 50 or len(set(nums)) < 3:
                continue
            gaps = sorted(set(range(lo, hi + 1)) - set(nums))
            if gaps:
                missing.append({"paper_id": pid, "section": section, "min": lo, "max": hi, "missing": gaps})

    report = {
        "schema_version": "1.0",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "mode": "DRY_RUN_READ_ONLY",
        "db_writes": 0,
        "totals": {
            "questions_scanned": len(rows),
            "papers_scanned": len({int(r["paper_id"]) for r in rows}),
            "subjects_scanned": len({r["subject_code"] for r in rows}),
            "candidate_non_question_records": len(candidates),
            "affected_papers": len(by_paper),
            "candidates_by_reason": dict(sorted(by_reason.items(), key=lambda x: -x[1])),
            "candidates_with_answers": answer_linked_candidates,
            "candidates_with_student_progress_or_bookmarks_or_revision": progress_linked_candidates,
            "duplicate_number_groups": len(duplicates),
            "missing_number_sections": len(missing),
        },
        "hut300_dec_2021_paper_2789": {
            "total_questions": sum(1 for r in rows if int(r["paper_id"]) == 2789),
            "candidates": [r for r in candidates if int(r["paper_id"]) == 2789],
        },
        "top_affected_papers": [
            {
                "paper_id": pid,
                "subject_code": by_paper[pid][0]["subject_code"],
                "exam_year": by_paper[pid][0]["exam_year"],
                "exam_month": by_paper[pid][0]["exam_month"],
                "candidate_count": len(items),
                "reasons": dict(Counter(x["reason"] for x in items)),
            }
            for pid, items in sorted(by_paper.items(), key=lambda kv: -len(kv[1]))[:50]
        ],
        "candidate_action_summary": dict(Counter(
            "manual_review" if (r["answer_count"] > 0 or r["linked_progress"]) else
            ("delete_high_confidence" if r["reason"] in {"bare_marks_header", "part_heading", "page_footer", "marks_header", "separator", "instruction"} else "review_low_confidence")
            for r in candidates
        )),
        "candidate_samples": candidates[:200],
        "duplicate_samples": duplicates[:100],
        "missing_samples": missing[:100],
    }
    OUT_JSON.write_text(json.dumps(report, indent=2, ensure_ascii=False, default=str), encoding="utf-8")
    lines = [
        "# Question Extraction Dry-Run Report",
        "",
        f"Generated: {report['generated_at']} — **READ ONLY, 0 DB writes**",
        "",
        "## Totals",
        "",
    ]
    for k, v in report["totals"].items():
        lines.append(f"- `{k}`: {v}")
    lines += [
        "",
        "## HUT300 December 2021 (paper 2789)",
        "",
        f"Total stored questions: {report['hut300_dec_2021_paper_2789']['total_questions']}",
        f"Candidates: {len(report['hut300_dec_2021_paper_2789']['candidates'])}",
        "",
        "## Top Affected Papers",
        "",
        "| Paper ID | Subject | Exam | Candidates | Reasons |",
        "|---:|---|---|---:|---|",
    ]
    for p in report["top_affected_papers"][:25]:
        lines.append(f"| {p['paper_id']} | {p['subject_code']} | {p['exam_month']} {p['exam_year']} | {p['candidate_count']} | {p['reasons']} |")
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps(report["totals"], indent=2))
    print("HUT300 paper 2789 candidates:", len(report["hut300_dec_2021_paper_2789"]["candidates"]))
    print("Wrote", OUT_JSON, OUT_MD)


if __name__ == "__main__":
    main()
