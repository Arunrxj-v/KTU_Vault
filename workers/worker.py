"""Background worker: consumes queued IngestionJob rows and dispatches tasks.

Supported tasks:
  generate_predictions  rebuild predicted papers for all subjects with clusters
  parse_pending         re-parse papers that are not yet in the database
  generate_answers      generate a bounded batch of answers with the configured AI

The worker never invents content: unsupported tasks are marked failed with a reason.
"""

import signal
import sys
import time
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
for p in (PROJECT_ROOT, PROJECT_ROOT / "backend", PROJECT_ROOT / "ai-engine"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from datetime import UTC, datetime  # noqa: E402

from sqlalchemy import select  # noqa: E402

from app.db import SessionLocal  # noqa: E402
from app.models import IngestionJob  # noqa: E402

_running = True


def _stop(signum, frame):  # noqa: ARG001
    global _running
    _running = False


def run_task(task: str, stats: dict) -> dict:
    if task == "generate_predictions":
        from ingestion.prediction import generate_all, reset_predictions

        with SessionLocal() as db:
            removed = reset_predictions(db)
            result = generate_all(db)
        return {"removed": removed, **result}
    if task == "parse_pending":
        import subprocess

        proc = subprocess.run(
            [sys.executable, str(PROJECT_ROOT / "scripts" / "parse_papers.py")],
            capture_output=True, text=True, timeout=3600,
        )
        return {"returncode": proc.returncode, "tail": proc.stdout[-1200:]}
    if task == "generate_answers":
        import subprocess

        limit = str(stats.get("limit") or 5)
        args = [sys.executable, str(PROJECT_ROOT / "workers" / "generate_answers.py"),
                "--limit", limit]
        if stats.get("subject_id"):
            from app.models import Subject

            with SessionLocal() as db:
                subject = db.get(Subject, stats["subject_id"])
                if subject:
                    args += ["--subject", subject.code]
        proc = subprocess.run(args, capture_output=True, text=True, timeout=7200)
        return {"returncode": proc.returncode, "tail": proc.stdout[-1200:]}
    raise ValueError(f"unsupported task: {task}")


def main() -> None:
    signal.signal(signal.SIGTERM, _stop)
    signal.signal(signal.SIGINT, _stop)
    print("worker started", flush=True)
    while _running:
        with SessionLocal() as db:
            job = db.scalar(
                select(IngestionJob).where(IngestionJob.status == "queued")
                .order_by(IngestionJob.id).limit(1)
            )
            if job is None:
                pass
            else:
                job.status = "running"
                job.started_at = datetime.now(UTC)
                db.commit()
                task = (job.stats or {}).get("task", "")
                try:
                    result = run_task(task, job.stats or {})
                    job.status = "completed"
                    job.stats = {**(job.stats or {}), "result": result}
                except Exception as exc:  # noqa: BLE001
                    job.status = "failed"
                    job.error = f"{type(exc).__name__}: {exc}"
                finally:
                    job.finished_at = datetime.now(UTC)
                    db.commit()
                    print(f"job {job.id} ({task}) -> {job.status}", flush=True)
        time.sleep(5)


if __name__ == "__main__":
    main()
