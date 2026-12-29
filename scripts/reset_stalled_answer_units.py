#!/usr/bin/env python3
"""Re-open any unfinished answer unit that is not currently claimable.

Fixes two stuck states observed after the authoring run:
- pending units left at attempts == MAX_ATTEMPTS (claim always skips them)
- units marked loaded while still carrying unanswered question_ids
"""
from __future__ import annotations

import json
import shutil
import sys
from datetime import UTC, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from scripts.orchestration import (  # noqa: E402
    ORCH_DIR, OUT_DIR, QUEUE, load_queue, queue_lock, write_json,
)


def main() -> None:
    stamp = datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")
    archive = ORCH_DIR / "out-archive" / f"stalled-{stamp}"
    archive.mkdir(parents=True, exist_ok=True)
    reset = []
    with queue_lock():
        queue = load_queue()
        for item in queue["items"]:
            if item["status"] not in ("pending", "failed", "in_progress", "loaded"):
                continue
            if not item.get("question_ids") or not item.get("unanswered"):
                continue
            unit_id = item["unit_id"]
            src = OUT_DIR / unit_id
            if src.exists():
                shutil.move(str(src), str(archive / unit_id))
            item["status"] = "pending"
            item["attempts"] = 0
            item["assigned_worker"] = None
            item["batches"] = []
            item.pop("last_error", None)
            reset.append((unit_id, item["unanswered"]))
        queue["updated_at"] = datetime.now(UTC).isoformat()
        write_json(QUEUE, queue)
    print(json.dumps({"archived": str(archive), "reset_units": len(reset),
                      "questions": sum(n for _, n in reset),
                      "units": reset}, indent=2))


if __name__ == "__main__":
    main()
