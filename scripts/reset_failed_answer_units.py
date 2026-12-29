#!/usr/bin/env python3
"""Release failed and stale in-progress answer units for a fresh authoring pass.

Archives the partial/broken batch output of those units so a new worker starts
clean, then resets the unit to pending with attempts=0. Uses the shared queue
lock so the running supervisor sees a consistent queue.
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
    ORCH_DIR, OUT_DIR, load_queue, queue_lock, write_json, QUEUE,
)


def main() -> None:
    stamp = datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")
    archive = ORCH_DIR / "out-archive" / f"pre-retry-{stamp}"
    archive.mkdir(parents=True, exist_ok=True)
    reset = []
    with queue_lock():
        queue = load_queue()
        for item in queue["items"]:
            if item["status"] not in ("failed", "in_progress"):
                continue
            unit_id = item["unit_id"]
            src = OUT_DIR / unit_id
            if src.exists():
                shutil.move(str(src), str(archive / unit_id))
            item["status"] = "pending"
            item["attempts"] = 0
            item["assigned_worker"] = None
            item.pop("last_error", None)
            item["batches"] = []
            reset.append(unit_id)
        queue["updated_at"] = datetime.now(UTC).isoformat()
        write_json(QUEUE, queue)
    report = {"archived": str(archive), "reset_units": len(reset), "units": reset}
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
