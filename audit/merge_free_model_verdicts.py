#!/usr/bin/env python3
"""Merge validated free-model job verdicts into FREE_MODEL_VERDICTS_{C,D}.jsonl.

Read-only against the production database; writes only audit output files.
"""
from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "audit" / "job_outputs"
TARGETS = {
    "C": ROOT / "audit" / "FREE_MODEL_VERDICTS_C.jsonl",
    "D": ROOT / "audit" / "FREE_MODEL_VERDICTS_D.jsonl",
}


def main() -> None:
    merged: dict[str, dict] = {"C": {}, "D": {}}
    files = sorted(OUT_DIR.glob("*.jsonl"))
    for path in files:
        stage = path.name.split("-", 1)[0]
        if stage not in merged:
            continue
        for line in path.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            rec = json.loads(line)
            key = rec.get("verdict_key")
            if isinstance(key, str) and key.startswith(stage + ":"):
                merged[stage][key] = rec
    for stage, target in TARGETS.items():
        rows = [merged[stage][k] for k in sorted(merged[stage])]
        target.write_text("".join(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n" for r in rows), encoding="utf-8")
        print(json.dumps({"stage": stage, "verdicts": len(rows), "statuses": dict(Counter(r.get("status") for r in rows)), "target": str(target)}))


if __name__ == "__main__":
    main()
