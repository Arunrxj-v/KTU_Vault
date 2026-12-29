"""Build a human-readable, dry-run video replacement report.

Reads ``audit/video-recommendation-run/report.jsonl`` plus the validated
reviews (and optionally validated evidence) produced by
``audit/video_review_intake.py``. Never writes the production overlay or the
checkpoint database; output is a Markdown report and a companion JSON summary.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
for _path in (ROOT, ROOT / "audit"):
    if str(_path) not in sys.path:
        sys.path.insert(0, str(_path))

from recommendation_engine import WEIGHTS, canonical_video_id  # noqa: E402
from video_review_intake import ALLOWED_EVIDENCE_LEVEL, digest, transcript_value  # noqa: E402

DEFAULT_REPORT = ROOT / "audit/video-recommendation-run/report.jsonl"
DEFAULT_OUT = ROOT / "audit/video_review_intake/VIDEO_REPLACEMENT_DRY_RUN.md"
PRODUCTION_PATHS = frozenset({
    (ROOT / "data/verified-question-videos.json").resolve(),
    (ROOT / "data/question-topic-videos.json").resolve(),
    (ROOT / "audit/video-recommendation-run/checkpoint.sqlite").resolve(),
})
CONTENT_EVIDENCE_LEVELS = {"TRANSCRIPT_VERIFIED", "CHAPTER_VERIFIED"}
ACTIONABLE_STATUSES = {"KEEP", "REPLACE", "ADD"}
COLUMNS = (
    "question_id", "subject", "module", "old URL", "proposed URL", "score",
    "dimensions", "evidence", "confidence", "timestamp", "reason", "decision",
)


def _escape(value) -> str:
    if value is None:
        return "—"
    if isinstance(value, dict):
        parts = [f"{key}={value[key]}" for key in WEIGHTS if key in value]
        return ", ".join(parts) or "—"
    return str(value).replace("|", "\\|").replace("\r", " ").replace("\n", " ").strip() or "—"


def _load_jsonl(path: Path) -> list[dict]:
    with path.open(encoding="utf-8") as source:
        return [json.loads(line) for line in source if line.strip()]


def _review_eligible(review: dict, report_hash: str | None, evidence: dict | None) -> bool:
    dimensions = review.get("dimensions")
    if not isinstance(dimensions, dict) or set(dimensions) != set(WEIGHTS):
        return False
    if any(type(dimensions[k]) is not int or not 0 <= dimensions[k] <= 100 for k in WEIGHTS):
        return False
    score = round(sum(dimensions[k] * w for k, w in WEIGHTS.items()))
    if score < 75 or min(dimensions.values()) < 60:
        return False
    if review.get("evidence") not in (None, ALLOWED_EVIDENCE_LEVEL):
        return False
    if report_hash and review.get("question_hash") != report_hash:
        return False
    if evidence is not None and review.get("transcript_hash") != digest(transcript_value(evidence)):
        return False
    return True


def _review_key(review: dict) -> tuple[int, str] | None:
    qid = review.get("question_id")
    vid = canonical_video_id(review.get("url")) or review.get("video_id")
    if type(qid) is not int or not isinstance(vid, str):
        return None
    if canonical_video_id(f"https://www.youtube.com/watch?v={vid}") != vid:
        return None
    return qid, vid


def classify_row(row: dict, reviews: dict, evidence_by_id: dict) -> tuple[str, dict]:
    """Return ``(decision_label, display_fields)`` for one dry-run report row."""
    qid = row.get("question_id")
    recommendation = row.get("recommendation") if isinstance(row.get("recommendation"), dict) else {}
    proposed_url = row.get("proposed_url") or recommendation.get("url")
    vid = canonical_video_id(proposed_url) or recommendation.get("video_id")
    old_vid = canonical_video_id(row.get("old_url"))

    review = reviews.get((qid, vid)) if vid else None
    incumbent_review = reviews.get((qid, old_vid)) if old_vid and old_vid != vid else None
    qhash = row.get("question_hash")
    ev = evidence_by_id.get(vid) or evidence_by_id.get(old_vid)

    selected = review if review and _review_eligible(review, qhash, ev if vid in evidence_by_id else None) else None
    if not selected and incumbent_review and row.get("status") == "KEEP":
        selected = incumbent_review if _review_eligible(incumbent_review, qhash, ev if old_vid in evidence_by_id else None) else None

    status = row.get("status")
    if selected and status in ACTIONABLE_STATUSES and recommendation:
        decision = "RETAINED" if status == "KEEP" else "VERIFIED_REPLACEMENT"
    elif (
        selected and status in ACTIONABLE_STATUSES
        and (proposed_url or row.get("old_url"))
    ):
        decision = "RETAINED" if status == "KEEP" else "VERIFIED_REPLACEMENT"
    elif (
        recommendation
        or review
        or incumbent_review
        or row.get("content_screen")
        or row.get("old_evidence") in CONTENT_EVIDENCE_LEVELS
    ):
        decision = "MANUAL_REVIEW"
    else:
        decision = "EVIDENCE_GAP"

    score = (selected or {}).get("score", recommendation.get("score"))
    dimensions = (selected or {}).get("dimensions") or recommendation.get("dimensions") or {}
    evidence_level = (selected or {}).get("evidence") or recommendation.get("evidence") or row.get("old_evidence")
    confidence = (selected or {}).get("confidence") or recommendation.get("confidence") or row.get("confidence")
    timestamp = (selected or {}).get("timestamp", recommendation.get("timestamp"))
    reason = (selected or {}).get("reason") or recommendation.get("reason") or row.get("reason")
    fields = {
        "question_id": qid,
        "subject": row.get("subject"),
        "module": row.get("module"),
        "old URL": row.get("old_url"),
        "proposed URL": proposed_url,
        "score": score,
        "dimensions": dimensions,
        "evidence": evidence_level,
        "confidence": confidence,
        "timestamp": timestamp,
        "reason": reason,
        "decision": decision,
    }
    return decision, fields


def _render_markdown(entries: dict[str, list[dict]], summary: dict) -> str:
    lines = [
        "# Video Recommendation Dry-Run Replacement Report",
        "",
        "Dry-run only. No production overlay or checkpoint database was modified.",
        "",
        "## Summary",
        "",
        f"- Total report rows: {summary['total_rows']}",
        f"- Verified replacements: {summary['verified_replacements']}",
        f"- Retained: {summary['retained']}",
        f"- Manual review: {summary['manual_review']}",
        f"- Evidence gaps: {summary['evidence_gaps']}",
        f"- Validated reviews: {summary['validated_reviews']}",
        "",
    ]
    for label in ("VERIFIED_REPLACEMENT", "RETAINED", "MANUAL_REVIEW", "EVIDENCE_GAP"):
        lines.extend([
            f"## {label} ({len(entries[label])})",
            "",
            "| " + " | ".join(COLUMNS) + " |",
            "|" + "|".join("---" for _ in COLUMNS) + "|",
        ])
        for fields in entries[label]:
            lines.append("| " + " | ".join(_escape(fields[col]) for col in COLUMNS) + " |")
        lines.append("")
    return "\n".join(lines)


def build_report(
    report_path: Path,
    reviews_path: Path,
    out_path: Path,
    evidence_path: Path | None = None,
    summary_path: Path | None = None,
) -> dict:
    """Generate the Markdown dry-run report and companion JSON summary."""
    for target in (out_path, summary_path):
        if target is not None and target.resolve() in PRODUCTION_PATHS:
            raise ValueError("Dry-run report must never write a production file.")
    report_rows = _load_jsonl(report_path)
    reviews = [row for row in _load_jsonl(reviews_path) if _review_key(row) is not None]
    evidence_by_id = {row["video_id"]: row for row in _load_jsonl(evidence_path) if row.get("video_id")} if evidence_path else {}
    review_index = {key: row for row in reviews if (key := _review_key(row)) is not None}

    entries = {label: [] for label in ("VERIFIED_REPLACEMENT", "RETAINED", "MANUAL_REVIEW", "EVIDENCE_GAP")}
    for row in report_rows:
        decision, fields = classify_row(row, review_index, evidence_by_id)
        entries[decision].append(fields)

    summary = {
        "total_rows": len(report_rows),
        "verified_replacements": len(entries["VERIFIED_REPLACEMENT"]),
        "retained": len(entries["RETAINED"]),
        "manual_review": len(entries["MANUAL_REVIEW"]),
        "evidence_gaps": len(entries["EVIDENCE_GAP"]),
        "validated_reviews": len(review_index),
        "report_path": str(report_path),
        "reviews_path": str(reviews_path),
        "output_path": str(out_path),
        "dry_run_only": True,
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(_render_markdown(entries, summary), encoding="utf-8")
    target_summary = summary_path or out_path.with_name(out_path.stem + ".summary.json")
    target_summary.parent.mkdir(parents=True, exist_ok=True)
    target_summary.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    return summary


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report", type=Path, default=DEFAULT_REPORT, help="Dry-run audit report JSONL.")
    parser.add_argument("--reviews", type=Path, required=True, help="Validated reviews JSONL from video_review_intake.py.")
    parser.add_argument("--evidence", type=Path, help="Optional validated evidence JSONL from video_review_intake.py.")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT, help="Markdown report output path.")
    parser.add_argument("--summary-out", type=Path, help="Optional JSON summary output path.")
    args = parser.parse_args()
    summary = build_report(args.report, args.reviews, args.out, args.evidence, args.summary_out)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
