#!/usr/bin/env python3
"""Backfill per-question video mappings for every individual KTU PYQ.

Keeps existing question-task video mappings, inherits mappings from split
parent rows where available, and falls back to the subject/module class video
from data/youtube-classes.json so every individual question has a mapping.
"""
from __future__ import annotations

import json
import shutil
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for p in (ROOT, ROOT / "backend"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from sqlalchemy import select  # noqa: E402

from app.db import SessionLocal  # noqa: E402
from app.models import ExaminationPaper, Question, Subject  # noqa: E402

MAP_PATH = ROOT / "data" / "question-topic-videos.json"
CLASSES_PATH = ROOT / "data" / "youtube-classes.json"
MAPPINGS_PATH = ROOT / "audit" / "extraction_repair" / "id_mappings.jsonl"
BACKUP_DIR = ROOT / "backups"
REPORT_PATH = ROOT / "audit" / "video_mapping_backfill_report.json"


def _video_from_class(entry: dict | None, module: int | None) -> dict | None:
    if not isinstance(entry, dict):
        return None
    modules = entry.get("modules") or {}
    if module is not None:
        videos = modules.get(str(module)) or []
        if videos:
            best = max(videos, key=lambda v: float(v.get("score") or 0))
            return {"title": best.get("title"), "url": best.get("url"),
                    "channel": best.get("channel"), "source": "module_class"}
    if entry.get("url"):
        return {"title": entry.get("title"), "url": entry.get("url"),
                "channel": entry.get("channel"), "source": "subject_class"}
    return None


def main() -> None:
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    BACKUP_DIR.mkdir(parents=True, exist_ok=True)
    backup = BACKUP_DIR / f"question-topic-videos.{stamp}.json"
    shutil.copy2(MAP_PATH, backup)

    doc = json.loads(MAP_PATH.read_text(encoding="utf-8"))
    videos = dict(doc.get("videos") or {})
    classes = json.loads(CLASSES_PATH.read_text(encoding="utf-8"))

    with SessionLocal() as db:
        rows = db.execute(
            select(Question.id, Question.question_text, Question.module_number,
                   Subject.code)
            .join(ExaminationPaper, ExaminationPaper.id == Question.paper_id)
            .join(Subject, Subject.id == ExaminationPaper.subject_id)
        ).all()
    valid_ids = {int(r[0]) for r in rows}
    question_info = {int(r[0]): (r[1] or "", r[2], r[3]) for r in rows}
    current = {str(k): v for k, v in videos.items() if str(k).isdigit() and int(k) in valid_ids}

    counts = Counter()
    # Inherit from split parents recorded in id_mappings.jsonl.
    if MAPPINGS_PATH.exists():
        for line in MAPPINGS_PATH.read_text(encoding="utf-8").splitlines():
            try:
                rec = json.loads(line)
            except ValueError:
                continue
            old_id = rec.get("old_id")
            new_ids = rec.get("new_ids") or []
            if not old_id or not new_ids:
                continue
            parent = current.get(str(old_id)) or videos.get(str(old_id))
            if not isinstance(parent, dict) or not parent.get("url"):
                continue
            for nid in new_ids:
                key = str(nid)
                if key in current:
                    continue
                copied = dict(parent)
                copied.setdefault("source", "split_parent")
                if not copied.get("topic"):
                    copied["topic"] = question_info.get(int(nid), ("", None, ""))[0][:240]
                current[key] = copied
                counts["split_parent"] += 1

    # Fall back to subject/module class videos for all remaining questions.
    for qid, (text, module, code) in question_info.items():
        key = str(qid)
        if key in current:
            continue
        entry = _video_from_class(classes.get(code), module)
        if not entry:
            counts["no_class_video"] += 1
            continue
        current[key] = {
            "title": entry.get("title") or f"{code} class",
            "url": entry.get("url"),
            "channel": entry.get("channel"),
            "topic": (text or "")[:240],
            "source": entry.get("source") or "subject_class",
        }
        counts[entry.get("source") or "subject_class"] += 1

    updated = {
        "subject_code": "*",
        "mapped": len(current),
        "videos": {k: current[k] for k in sorted(current, key=lambda x: int(x))},
    }
    MAP_PATH.write_text(json.dumps(updated, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    report = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "before": len(videos),
        "after": len(current),
        "added": sum(counts.values()),
        "counts": dict(counts),
        "backup": str(backup),
        "total_questions": len(valid_ids),
    }
    REPORT_PATH.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
