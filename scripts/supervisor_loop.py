"""Continuous orchestrator supervisor: load authored units, refresh queue and checkpoint.

Run as a single background process while authoring subagents work. Never claims or
releases units; only loads units explicitly marked "authored" by a worker.
"""

from __future__ import annotations

import json
import subprocess
import sys
import time
from datetime import UTC, datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.orchestration import (  # noqa: E402
    ORCH_DIR, OUT_DIR, _load_unit, _validate_unit, load_queue, mark_unit, update_checkpoint,
)

HARVEST_AGE = 90  # seconds since last batch-file write before harvesting an in_progress unit

STOP_FILE = ORCH_DIR / "STOP_SUPERVISOR"
INTERVAL = 20


def run(*args: str) -> str:
    result = subprocess.run(
        [sys.executable, "scripts/orchestration.py", *args],
        capture_output=True, text=True, check=False,
    )
    return result.stdout.strip()


def harvest_ready() -> list[str]:
    """Promote in_progress units whose complete, valid batches were left behind by a finished worker."""
    now = datetime.now(UTC).timestamp()
    promoted = []
    for unit in load_queue()["items"]:
        if unit["status"] != "in_progress":
            continue
        files = sorted((OUT_DIR / unit["unit_id"]).glob("batch-*.json"))
        if not files or now - max(f.stat().st_mtime for f in files) < HARVEST_AGE:
            continue
        errors, _info = _validate_unit(unit)
        if not errors:
            mark_unit(unit["unit_id"], "authored")
            promoted.append(unit["unit_id"])
    return promoted


def tick() -> dict:
    queue = load_queue()
    promoted = harvest_ready()
    ready = [i["unit_id"] for i in queue["items"] if i["status"] == "authored"]
    results = []
    for uid in ready:
        try:
            results.append(_load_unit(uid))
        except Exception as exc:  # transient DB lock / error: leave authored for retry
            results.append({"unit": uid, "status": "error", "error": str(exc)})
    failed = [i["unit_id"] for i in load_queue()["items"] if i["status"] == "failed"]
    rebuild_out = run("rebuild", "--include-short")
    checkpoint = update_checkpoint()
    if results or failed:
        subprocess.run([sys.executable, "scripts/answer_progress_report.py"],
                       capture_output=True, check=False)
    return {
        "at": datetime.now(UTC).isoformat(),
        "loaded": results,
        "harvested": promoted,
        "failed_units": len(failed),
        "rebuild": rebuild_out,
        "remaining": checkpoint["remaining"],
    }


def main() -> None:
    while not STOP_FILE.exists():
        try:
            info = tick()
            print(json.dumps({"at": info["at"], "loaded": len(info["loaded"]),
                              "failed_units": info["failed_units"],
                              "remaining": info["remaining"]}), flush=True)
            if info["remaining"] == 0 and not info["loaded"] and not info["failed_units"]:
                break
        except Exception as exc:
            print(f"supervisor error: {exc}", file=sys.stderr, flush=True)
        time.sleep(INTERVAL)
    print("supervisor stopped", flush=True)


if __name__ == "__main__":
    main()
