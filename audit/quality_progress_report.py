#!/usr/bin/env python3
"""Generate audit/VIDEO_QUALITY_PROGRESS.md from actual quality.sqlite counts."""
from __future__ import annotations

import json
import sqlite3
import sys
from datetime import UTC, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RUN_DIR = ROOT / "audit" / "video-quality-run"
DB_PATH = RUN_DIR / "quality.sqlite"
OUT_PATH = ROOT / "audit" / "VIDEO_QUALITY_PROGRESS.md"


def _table(conn, sql, params=()):
    return conn.execute(sql, params).fetchall()


def build_report(db_path=DB_PATH, out_path=OUT_PATH, notes=None):
    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row
    scalar = lambda sql: (conn.execute(sql).fetchone() or [0])[0] or 0
    counts = {
        "generated_at": datetime.now(UTC).isoformat(),
        "questions": scalar("SELECT COUNT(*) FROM questions"),
        "mappings": scalar("SELECT COUNT(*) FROM mappings"),
        "unique_videos": scalar("SELECT COUNT(DISTINCT video_id) FROM mappings WHERE video_id IS NOT NULL"),
        "subjects_with_mappings": scalar(
            "SELECT COUNT(DISTINCT q.subject_code) FROM mappings m JOIN questions q ON q.id=m.question_id "
            "WHERE m.video_id IS NOT NULL"
        ),
        "evaluations": scalar("SELECT COUNT(*) FROM evaluations"),
        "evaluated_unique_videos": scalar("SELECT COUNT(DISTINCT video_id) FROM evaluations"),
        "media_analyzed": scalar("SELECT COUNT(*) FROM media WHERE status='analyzed'"),
        "media_unavailable": scalar("SELECT COUNT(*) FROM media WHERE status!='analyzed'"),
        "transcripts_available": scalar("SELECT COUNT(*) FROM transcripts WHERE status='available'"),
        "reviews_available": scalar("SELECT COUNT(*) FROM reviews WHERE review_json IS NOT NULL"),
        "candidate_runs": scalar("SELECT COUNT(*) FROM candidate_runs"),
        "review_queue_total": scalar("SELECT COUNT(*) FROM review_queue"),
        "review_queue_pending": scalar("SELECT COUNT(*) FROM review_queue WHERE status='pending'"),
        "review_queue_applied": scalar("SELECT COUNT(*) FROM review_queue WHERE status='applied'"),
        "ytdlp_backoff_until": scalar("SELECT value FROM kv WHERE key='yt_dlp_backoff_until'"),
        "ytdlp_last_rate_limit": scalar("SELECT value FROM kv WHERE key='yt_dlp_last_rate_limit'"),
        "guarded": scalar("SELECT COUNT(*) FROM guard"),
        "fetch_errors": scalar(
            "SELECT COUNT(*) FROM fetch_state WHERE status IS NOT NULL AND status != 'ok'"
        ),
        "mappings_remaining_evaluable": scalar(
            "SELECT COUNT(*) FROM mappings m JOIN questions q ON q.id=m.question_id "
            "LEFT JOIN evaluations e ON e.video_id=m.video_id AND e.question_id=m.question_id "
            "WHERE m.video_id IS NOT NULL AND e.video_id IS NULL AND q.ok_for_evaluation=1 "
            "AND COALESCE(q.state_status,'') NOT IN ('processing','in_progress','failed','corrupt','corrupted')"
        ),
        "mappings_skipped_integrity": scalar(
            "SELECT COUNT(*) FROM mappings m JOIN questions q ON q.id=m.question_id "
            "WHERE m.video_id IS NOT NULL AND COALESCE(q.state_status,'') IN "
            "('processing','in_progress','failed','corrupt','corrupted')"
        ),
        "question_integrity": {
            r[0]: r[1] for r in conn.execute(
                "SELECT question_integrity, COUNT(*) FROM questions GROUP BY question_integrity"
            )
        },
        "evaluation_status": {
            r[0]: r[1] for r in conn.execute(
                "SELECT status, COUNT(*) FROM evaluations GROUP BY status"
            )
        },
        "subjects_evaluated": scalar(
            "SELECT COUNT(DISTINCT q.subject_code) FROM evaluations e "
            "JOIN questions q ON q.id=e.question_id"
        ),
        "top_reported": [
            {"question_id": r[0], "report_total": r[1], "subject_code": r[2]}
            for r in conn.execute(
                "SELECT id, report_total, subject_code FROM questions "
                "WHERE report_total>0 ORDER BY report_total DESC, id LIMIT 10"
            )
        ],
        "pending_queue_items": [],
        "candidate_runs_detail": [
            {"question_id": r[0], "video_id": r[1], "status": r[2], "score": r[3]}
            for r in conn.execute(
                "SELECT question_id, video_id, decision_status, total_score FROM candidate_runs "
                "ORDER BY id DESC LIMIT 30"
            )
        ],
    }
    for row in conn.execute("SELECT id, item_json, status FROM review_queue ORDER BY created_at DESC LIMIT 20"):
        try:
            item = json.loads(row[1] or "{}")
        except (TypeError, ValueError):
            item = {}
        counts["pending_queue_items"].append({
            "id": row[0], "status": row[2], "question_id": item.get("question_id"),
            "decision": item.get("decision"),
            "existing_video": (item.get("existing_video") or {}).get("video_id"),
            "proposed_video": (item.get("proposed_video") or {}).get("video_id"),
            "proposed_score": ((item.get("proposed_video") or {}).get("total_score") if isinstance(item.get("proposed_video"), dict) else None),
            "created_at": item.get("created_at"),
        })
    conn.close()
    lines = [
        "# KTU Vault — Video Quality Progress",
        "",
        f"Generated: {counts['generated_at']} from `{db_path.relative_to(ROOT)}` (actual DB queries).",
        "",
        "## Counts",
        "",
        "| Metric | Count |",
        "|---|---:|",
    ]
    for key in (
        "questions", "mappings", "unique_videos", "subjects_with_mappings",
        "evaluations", "evaluated_unique_videos", "subjects_evaluated",
        "media_analyzed", "media_unavailable", "transcripts_available",
        "reviews_available", "candidate_runs", "review_queue_total",
        "review_queue_pending", "review_queue_applied", "guarded",
        "ytdlp_backoff_until",
        "fetch_errors", "mappings_remaining_evaluable", "mappings_skipped_integrity",
    ):
        lines.append(f"| {key} | {counts[key]} |")
    lines.append("")
    lines.append("## Breakdown")
    lines.append("")
    lines.append("- Question integrity: " + json.dumps(counts["question_integrity"], sort_keys=True))
    lines.append("- Evaluation status: " + json.dumps(counts["evaluation_status"], sort_keys=True))
    lines.append("- Top reported questions: " + (json.dumps(counts["top_reported"]) if counts["top_reported"] else "none"))
    lines.append("- yt-dlp last rate limit: " + (counts.get("ytdlp_last_rate_limit") or "none"))
    lines.append("")
    lines.append("## Recent review queue items")
    lines.append("")
    if counts["pending_queue_items"]:
        for item in counts["pending_queue_items"]:
            lines.append("- " + json.dumps(item, ensure_ascii=False, sort_keys=True))
    else:
        lines.append("- none")
    lines.append("")
    lines.append("## Recent candidate runs")
    lines.append("")
    if counts["candidate_runs_detail"]:
        for item in counts["candidate_runs_detail"]:
            lines.append("- " + json.dumps(item, ensure_ascii=False, sort_keys=True))
    else:
        lines.append("- none")
    if notes:
        lines.append("")
        lines.append("## Mission notes")
        lines.append("")
        for note in notes:
            lines.append(f"- {note}")
    lines.append("")
    text = "\n".join(lines) + "\n"
    if out_path is not None:
        Path(out_path).write_text(text, encoding="utf-8")
    return counts, text


if __name__ == "__main__":
    counts, text = build_report()
    if len(sys.argv) > 1 and sys.argv[1] == "--json":
        print(json.dumps(counts, indent=2, default=str))
    else:
        print(text)
