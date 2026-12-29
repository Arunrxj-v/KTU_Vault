#!/usr/bin/env python3
"""Wait for the KTU answer queue to drain; exit when remaining hits 0 or the fleet stalls."""
from __future__ import annotations

import json
import subprocess
import time
from pathlib import Path

ROOT = Path("/home/arun/projects/KTU_Supply_Assist/KTU-SupplyPrep")
CP = ROOT / "data/generated-answers/orchestration/checkpoint.json"
WORKERS = [f"ktu-answer-worker@w{i}" for i in range(1, 7)]
SUPERVISOR = "ktu-answer-supervisor"


def active_workers() -> int:
    total = 0
    for unit in WORKERS:
        res = subprocess.run(["systemctl", "--user", "is-active", f"{unit}.service"],
                             capture_output=True, text=True)
        total += res.stdout.strip() == "active"
    return total


def remaining() -> int:
    try:
        return int(json.loads(CP.read_text())["remaining"])
    except Exception:
        return -1


last = remaining()
stalls = 0
started = time.time()
print(f"watch start: remaining={last}", flush=True)
while True:
    time.sleep(60)
    rem = remaining()
    workers = active_workers()
    stalled = workers == 0 and rem == last
    stalls = stalls + 1 if stalled else 0
    if rem == 0:
        print(f"DONE remaining=0 elapsed_min={round((time.time()-started)/60)}", flush=True)
        break
    if stalls >= 10:
        print(f"STALLED remaining={rem} workers=0 for 10 checks", flush=True)
        break
    if rem != last:
        print(f"progress remaining={rem} workers={workers} elapsed_min={round((time.time()-started)/60)}",
              flush=True)
        last = rem
