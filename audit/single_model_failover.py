#!/usr/bin/env python3
"""Single-model-at-a-time free-worker queue runner with automatic failover.

Policy: never run Beam and Iceman concurrently. Use one model until it hits a
provider rate limit, then switch exclusively to the other model and vice versa.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "audit"))
import run_job_queue as rq  # noqa: E402

MODELS = ("iceman", "beam")


def session_error(state: dict | None) -> str | None:
    retry = (state or {}).get("retry") or {}
    err = retry.get("error") or {}
    if err.get("type") == "provider.rate-limit" or err.get("status") == 429:
        return str(err.get("message") or "rate_limited")
    return None


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--start-model", choices=MODELS, default="iceman")
    ap.add_argument("--concurrency", type=int, default=8)
    ap.add_argument("--limit", type=int, default=None)
    ap.add_argument("--max-switches", type=int, default=20)
    ap.add_argument("--poll-seconds", type=int, default=45)
    args = ap.parse_args()

    store = rq.QueueStore(rq.JOB_QUEUE_PATH)
    usage = rq.UsageStore(rq.MODEL_USAGE_PATH)
    active = args.start_model
    switches = 0
    log_path = PROJECT_ROOT / "audit" / "MODEL_FAILOVER_LOG.jsonl"
    last_switch = 0.0

    def log(event: str, **kw) -> None:
        rec = {"ts": datetime.now(timezone.utc).isoformat(), "event": event, "active_model": active, **kw}
        with log_path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        print(json.dumps(rec, ensure_ascii=False), flush=True)

    log("start", concurrency=args.concurrency, limit=args.limit)
    while switches <= args.max_switches:
        jobs = store.snapshot()
        selected = rq.select_jobs(jobs, limit=None)
        pending = [j for j in selected if str(j.get("status")) == "PENDING"]
        if not pending:
            log("queue_complete")
            break
        # Reassign active model's pending jobs exclusively to the active free model.
        for j in pending:
            if str(j.get("assigned_model")) != active:
                store.update_job(str(j["job_id"]), assigned_model=active)
        batch = rq.select_jobs(store.snapshot(), limit=args.concurrency)
        if not batch:
            log("no_pending")
            break
        # Single model session for this entire batch.
        session = rq.OpenCodeWorkerSession(active)
        log("batch_start", job_ids=[j["job_id"] for j in batch])
        import concurrent.futures
        import threading
        sessions = {active: session}
        sessions_lock = threading.Lock()
        with concurrent.futures.ThreadPoolExecutor(max_workers=len(batch)) as ex:
            futs = {ex.submit(rq.run_worker, j, store, usage, sessions, sessions_lock, False, 2): j["job_id"] for j in batch}
            for fut in concurrent.futures.as_completed(futs):
                try:
                    res = fut.result()
                except Exception as e:
                    res = {"job_id": futs[fut], "status": "ERROR", "error": f"{type(e).__name__}:{e}"}
                log("job_done", **res)
                if "rate-limit" in str(res.get("error", "")).lower() or "429" in str(res.get("error", "")):
                    active = "beam" if active == "iceman" else "iceman"
                    switches += 1
                    last_switch = time.time()
                    # Reset running jobs from failed model back to pending.
                    for j in store.snapshot():
                        if j["status"] == "RUNNING":
                            store.update_job(j["job_id"], status="PENDING", retry_count=0, last_error=None)
                    log("failover", reason="rate_limit", switches=switches)
                    break
        if time.time() - last_switch < 2:
            time.sleep(5)
        else:
            time.sleep(1)
    log("stop", switches=switches)


if __name__ == "__main__":
    main()
