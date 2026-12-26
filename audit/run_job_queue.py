#!/usr/bin/env python3
"""Execute the deterministic JOB_QUEUE.jsonl using OpenCode CLI free-model sessions.

Models (exact IDs only):
  - opencode-go/iceman-contributor-free
  - opencode-go/beam-contributor

Safety:
  - no production DB writes
  - no fixes auto-applied
  - no credentials/student data in prompts
  - never overwrites other workers' output files (each job has its own output path)
  - bounded retries, persistent status updates
  - dry-run supported

Usage:
  .venv/bin/python audit/run_job_queue.py --dry-run
  .venv/bin/python audit/run_job_queue.py --limit 2 --concurrency 2
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import threading
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any

PROJECT_ROOT = Path(__file__).resolve().parents[1]
AUDIT_DIR = PROJECT_ROOT / "audit"
JOB_QUEUE_PATH = AUDIT_DIR / "JOB_QUEUE.jsonl"
MODEL_USAGE_PATH = AUDIT_DIR / "MODEL_USAGE.json"
JOB_RUN_LOG_PATH = AUDIT_DIR / "JOB_RUN_LOG.jsonl"

MODEL_IDS = {
    "iceman": "opencode-go/iceman-contributor-free",
    "beam": "opencode-go/beam-contributor",
}
MODEL_REFS = {
    "iceman": {"providerID": "opencode-go", "id": "iceman-contributor-free"},
    "beam": {"providerID": "opencode-go", "id": "beam-contributor"},
}
VALID_STATUSES = {"PENDING", "ASSIGNED", "RUNNING", "COMPLETED", "FAILED", "NEEDS_REVIEW", "BLOCKED"}
TERMINAL_STATUSES = {"COMPLETED", "NEEDS_REVIEW", "BLOCKED"}
DEFAULT_CONCURRENCY = 2
DEFAULT_MAX_RETRIES = 2
SERVICE_CONFIG_PATH = Path.home() / ".config" / "opencode" / "service.json"


def now_iso() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def load_queue(path: Path) -> list[dict[str, Any]]:
    jobs: list[dict[str, Any]] = []
    if not path.is_file():
        return jobs
    with path.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            jobs.append(json.loads(line))
    return jobs


def atomic_write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(text, encoding="utf-8")
    tmp.replace(path)


def save_queue(path: Path, jobs: list[dict[str, Any]]) -> None:
    lines = [json.dumps(j, ensure_ascii=False, sort_keys=True) for j in jobs]
    atomic_write_text(path, "\n".join(lines) + ("\n" if lines else ""))


def append_jsonl(path: Path, row: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")


def empty_usage() -> dict[str, Any]:
    return {
        "schema_version": "1.0",
        "generated_at": now_iso(),
        "models": {
            "iceman": {
                "model_id": MODEL_IDS["iceman"],
                "jobs_assigned": 0,
                "jobs_completed": 0,
                "jobs_failed": 0,
                "jobs_needs_review": 0,
                "calls": 0,
                "input_tokens": 0,
                "output_tokens": 0,
                "reasoning_tokens": 0,
                "cache_read_tokens": 0,
                "cache_write_tokens": 0,
                "total_tokens": 0,
            },
            "beam": {
                "model_id": MODEL_IDS["beam"],
                "jobs_assigned": 0,
                "jobs_completed": 0,
                "jobs_failed": 0,
                "jobs_needs_review": 0,
                "calls": 0,
                "input_tokens": 0,
                "output_tokens": 0,
                "reasoning_tokens": 0,
                "cache_read_tokens": 0,
                "cache_write_tokens": 0,
                "total_tokens": 0,
            },
        },
        "totals": {
            "jobs_assigned": 0,
            "jobs_completed": 0,
            "jobs_failed": 0,
            "jobs_needs_review": 0,
            "calls": 0,
            "total_tokens": 0,
        },
        "hy4_flash_calls": 0,
        "notes": [
            "Tracks free-model job execution only (iceman/beam).",
            "No production DB writes. No HY4.1 Flash calls.",
        ],
    }


def load_usage(path: Path) -> dict[str, Any]:
    if path.is_file():
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            if isinstance(data, dict) and isinstance(data.get("models"), dict):
                return data
        except Exception:
            pass
    return empty_usage()


def save_usage(path: Path, usage: dict[str, Any]) -> None:
    usage["generated_at"] = now_iso()
    totals = usage.setdefault("totals", {})
    for k in ["jobs_assigned", "jobs_completed", "jobs_failed", "jobs_needs_review", "calls", "total_tokens"]:
        totals[k] = sum(int(usage["models"][m].get(k, 0)) for m in usage["models"])
    atomic_write_text(path, json.dumps(usage, ensure_ascii=False, indent=2) + "\n")


class QueueStore:
    def __init__(self, path: Path):
        self.path = path
        self.lock = threading.Lock()
        self.jobs = load_queue(path)

    def snapshot(self) -> list[dict[str, Any]]:
        with self.lock:
            return json.loads(json.dumps(self.jobs))

    def update_job(self, job_id: str, **fields: Any) -> dict[str, Any] | None:
        with self.lock:
            for job in self.jobs:
                if job.get("job_id") == job_id:
                    job.update(fields)
                    job["updated_at"] = now_iso()
                    save_queue(self.path, self.jobs)
                    return json.loads(json.dumps(job))
        return None

    def get(self, job_id: str) -> dict[str, Any] | None:
        with self.lock:
            for job in self.jobs:
                if job.get("job_id") == job_id:
                    return json.loads(json.dumps(job))
        return None


class UsageStore:
    def __init__(self, path: Path):
        self.path = path
        self.lock = threading.Lock()
        self.usage = load_usage(path)

    def record(self, model: str, **deltas: int) -> None:
        with self.lock:
            m = self.usage["models"].setdefault(model, empty_usage()["models"].get(model, {}))
            for k, v in deltas.items():
                m[k] = int(m.get(k, 0)) + int(v)
            save_usage(self.path, self.usage)

    def snapshot(self) -> dict[str, Any]:
        with self.lock:
            return json.loads(json.dumps(self.usage))


class OpenCodeWorkerSession:
    """Minimal reusable OpenCode CLI session for one model."""

    def __init__(self, model_key: str):
        self.model_key = model_key
        self.model_id = MODEL_IDS[model_key]
        self.model_ref = MODEL_REFS[model_key]
        self.cli = shutil.which("opencode") or "/home/arun/.opencode/bin/opencode"
        self.password = ""
        if SERVICE_CONFIG_PATH.is_file():
            try:
                self.password = str(json.loads(SERVICE_CONFIG_PATH.read_text()).get("password") or "")
            except Exception:
                self.password = ""
        self.env = os.environ.copy()
        if self.password:
            self.env["OPENCODE_PASSWORD"] = self.password
        self.session_id: str | None = None
        self.turn = 0

    def _api(self, operation: str, data: dict | None = None, params: dict | None = None) -> Any:
        cmd = [self.cli, "api"]
        for k, v in (params or {}).items():
            cmd += ["--param", f"{k}={v}"]
        cmd.append(operation)
        if data is not None:
            cmd += ["-d", json.dumps(data, ensure_ascii=False)]
        proc = subprocess.run(cmd, cwd=PROJECT_ROOT, env=self.env, capture_output=True, text=True, timeout=300)
        if proc.returncode != 0:
            raise RuntimeError(f"opencode api {operation} failed ({proc.returncode}): {(proc.stderr or proc.stdout)[-500:]}")
        out = (proc.stdout or "").strip()
        if not out:
            return None
        try:
            return json.loads(out)
        except json.JSONDecodeError:
            return out

    @staticmethod
    def _unwrap(payload: Any) -> Any:
        if isinstance(payload, dict) and "data" in payload:
            return payload["data"]
        return payload

    def ensure_session(self) -> str:
        if self.session_id:
            return self.session_id
        body = {
            "title": f"KTU Job Queue Worker ({self.model_key})",
            "agent": "plan",
            "model": self.model_ref,
            "permissions": [{"action": "*", "resource": "*", "effect": "deny"}],
            "location": {"directory": str(PROJECT_ROOT)},
        }
        payload = self._unwrap(self._api("session.create", body))
        if not isinstance(payload, dict) or not payload.get("id"):
            raise RuntimeError(f"Could not create session: {payload}")
        self.session_id = str(payload["id"])
        return self.session_id

    def prompt(self, text: str) -> dict[str, Any]:
        # Fresh session per job prevents context/session contamination between jobs.
        body = {
            "title": f"KTU Job ({self.model_key})",
            "agent": "plan",
            "model": self.model_ref,
            "permissions": [{"action": "*", "resource": "*", "effect": "deny"}],
            "location": {"directory": str(PROJECT_ROOT)},
        }
        sid = self._unwrap(self._api("session.create", body))["id"]
        self.turn += 1
        self._api(
            "session.prompt",
            {"id": f"msg_job_{self.model_key}_{self.turn}_{int(time.time()*1000)}", "text": text, "resume": True},
            {"sessionID": sid},
        )
        self._api("experimental.session.wait", params={"sessionID": sid})
        resp = self._api("session.message.list", params={"sessionID": sid, "type": "assistant", "order": "desc", "limit": "5"})
        messages = self._unwrap(resp)
        if isinstance(messages, dict):
            messages = messages.get("messages", [])
        for msg in (messages or []):
            if not isinstance(msg, dict):
                continue
            model = msg.get("model") or {}
            if model.get("id") != self.model_id.split("/")[-1] and model.get("providerID") != "opencode-go":
                # still accept; session is model-specific
                pass
            parts = msg.get("content") or msg.get("parts") or []
            text_parts = [p.get("text", "") for p in parts if isinstance(p, dict) and p.get("type") == "text"]
            joined = "\n".join(t for t in text_parts if t).strip()
            tokens = msg.get("tokens") or {}
            if not isinstance(tokens, dict):
                tokens = {}
            cache = tokens.get("cache") or {}
            if not isinstance(cache, dict):
                cache = {}
            usage = {
                "input_tokens": int(tokens.get("input") or 0),
                "output_tokens": int(tokens.get("output") or 0),
                "reasoning_tokens": int(tokens.get("reasoning") or 0),
                "cache_read_tokens": int(cache.get("read") or 0),
                "cache_write_tokens": int(cache.get("write") or 0),
            }
            usage["total_tokens"] = sum(usage.values())
            return {"text": joined, "usage": usage, "message_id": msg.get("id")}
        raise RuntimeError("No assistant message returned")


def build_prompt(job: dict[str, Any], manifest: dict[str, Any]) -> str:
    # No credentials, no student data, no DB writes.
    records = manifest.get("records", [])
    # manifest may embed its own job dict; unwrap to the actual record list
    # build_job_queue writes [job_dict, record_list] in manifest["records"]
    if len(records)==2 and isinstance(records[0], dict) and isinstance(records[1], list):
        records = records[1]
    # Keep prompt compact and deterministic.
    slim = []
    for r in records:
        slim.append({k: v for k, v in r.items() if k not in {"subject_name"}})
    payload = {
        "job_id": job["job_id"],
        "stage": job["dataset_scope"]["stage"],
        "subject_code": job["subject_code"],
        "expected_output_format": job["expected_output_format"],
        "records": slim,
    }
    return (
        "You are a KTU Vault audit worker. "
        "Do NOT write to any database. Do NOT apply fixes. "
        "Do NOT include credentials or student data. "
        "You have no tools and no file/database access. Decide ONLY from the JSON below. "
        "Do not think about searching the repository. "
        "For each input record, emit one verdict object with every required field. "
        "Use evidence_level='metadata_only'. "
        "For stage C, allowed_statuses are CORRECT, PARTIALLY_CORRECT, INCORRECT, INCOMPLETE, IRRELEVANT, MARKS_MISMATCH, NEEDS_HUMAN_REVIEW, UNVERIFIABLE; "
        "for stage D, use the allowed_statuses in the payload. "
        "If the record's status is UNVERIFIABLE or evidence is insufficient, use status='UNVERIFIABLE' (or 'NEEDS_HUMAN_REVIEW' when flags conflict) "
        "with a concise reason citing the flags. "
        "Set model='opencode-go/beam-contributor' or 'opencode-go/iceman-contributor-free' to match your actual model, and route_model to the same value. "
        "Return ONLY a JSON object with key 'verdicts' containing an array of exactly the same verdict_key values in the same order. "
        "Input:\n" + json.dumps(payload, ensure_ascii=False)
    )


def parse_verdicts(text: str) -> list[dict[str, Any]]:
    # Extract first JSON object.
    start = text.find("{")
    end = text.rfind("}")
    if start == -1 or end == -1 or end <= start:
        raise ValueError("No JSON object in model response")
    obj = json.loads(text[start:end + 1])
    verdicts = obj.get("verdicts")
    if not isinstance(verdicts, list):
        raise ValueError("Response missing 'verdicts' list")
    return verdicts


def validate_output(job: dict[str, Any], manifest: dict[str, Any], verdicts: list[dict[str, Any]]) -> list[str]:
    errors: list[str] = []
    recs = manifest.get("records", [])
    if len(recs) == 2 and isinstance(recs[0], dict) and isinstance(recs[1], list):
        recs = recs[1]
    expected_keys = [r.get("verdict_key") for r in recs if isinstance(r, dict)]
    orig = [v.get("verdict_key") for v in verdicts if isinstance(v, dict)]
    # Keep only verdicts for the exact requested keys, in requested order.
    expected_set = set(expected_keys)
    by_key = {}
    for v in verdicts:
        if isinstance(v, dict) and v.get("verdict_key") in expected_set:
            by_key.setdefault(v["verdict_key"], v)
    verdicts[:] = [by_key[k] for k in expected_keys if k in by_key]
    got_keys = [v.get("verdict_key") for v in verdicts]
    if orig != got_keys:
        errors.append(f"filtered_extra_or_reordered expected={len(expected_keys)} orig={len(orig)} kept={len(got_keys)}")
    if len(got_keys) != len(expected_keys):
        errors.append(f"count_mismatch expected={len(expected_keys)} got={len(got_keys)}")
    if set(got_keys) != set(expected_keys):
        missing = set(expected_keys) - set(got_keys)
        extra = set(got_keys) - set(expected_keys)
        if missing:
            errors.append(f"missing_keys={sorted(list(missing))[:5]}")
        if extra:
            errors.append(f"extra_keys={sorted(list(extra))[:5]}")
    allowed = set(job.get("expected_output_format", {}).get("allowed_statuses", []))
    for v in verdicts:
        if not isinstance(v, dict):
            errors.append("non_object_verdict")
            continue
        if allowed and v.get("status") not in allowed:
            errors.append(f"invalid_status:{v.get('verdict_key')}:{v.get('status')}")
    return errors


def execute_job(job: dict[str, Any], session: OpenCodeWorkerSession, usage_store: UsageStore, dry_run: bool) -> dict[str, Any]:
    manifest_path = PROJECT_ROOT / str(job["input_files"][-1])
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    output_path = PROJECT_ROOT / str(job["output_file_location"])
    if output_path.exists() and output_path.stat().st_size > 0:
        # Never overwrite other workers' output files; reuse and validate existing verdicts.
        try:
            existing = [json.loads(line) for line in output_path.read_text(encoding="utf-8").splitlines() if line.strip()]
            errs = validate_output(job, manifest, existing)
            if not errs:
                return {"status": "COMPLETED", "reused_existing_output": True, "verdicts": len(existing)}
        except Exception:
            pass
        return {"status": "NEEDS_REVIEW", "error": f"output_exists:{output_path}"}

    prompt = build_prompt(job, manifest)
    if dry_run:
        return {"status": "DRY_RUN", "prompt_chars": len(prompt), "records": len(manifest.get("records", []))}

    result = session.prompt(prompt)
    usage = result.get("usage", {})
    usage_store.record(
        job["assigned_model"],
        calls=1,
        input_tokens=int(usage.get("input_tokens", 0)),
        output_tokens=int(usage.get("output_tokens", 0)),
        reasoning_tokens=int(usage.get("reasoning_tokens", 0)),
        cache_read_tokens=int(usage.get("cache_read_tokens", 0)),
        cache_write_tokens=int(usage.get("cache_write_tokens", 0)),
        total_tokens=int(usage.get("total_tokens", 0)),
    )

    verdicts = parse_verdicts(result.get("text", ""))
    errors = validate_output(job, manifest, verdicts)
    if errors:
        return {"status": "FAILED", "error": ";".join(errors), "usage": usage}

    output_path.parent.mkdir(parents=True, exist_ok=True)
    # Write only this job's own output file.
    lines = [json.dumps(v, ensure_ascii=False, sort_keys=True) for v in verdicts]
    atomic_write_text(output_path, "\n".join(lines) + "\n")
    return {"status": "COMPLETED", "usage": usage, "output_file": str(output_path)}


def summarize_jobs(jobs: list[dict[str, Any]]) -> dict[str, Any]:
    portfolio = {"CST402", "CST464", "CYT100", "GAMAT101"}
    by_status = Counter(str(j.get("status")) for j in jobs)
    by_model = Counter(str(j.get("assigned_model")) for j in jobs)
    by_priority = Counter(int(j.get("priority", 0)) for j in jobs)
    by_portfolio_subject: Counter[str] = Counter()
    for j in jobs:
        sc = str(j.get("subject_code") or "")
        if sc in portfolio:
            by_portfolio_subject[sc] += 1
    by_stage = Counter(str((j.get("dataset_scope") or {}).get("stage")) for j in jobs)
    return {
        "total_jobs": len(jobs),
        "by_status": dict(sorted(by_status.items())),
        "by_model": dict(sorted(by_model.items())),
        "by_priority": {str(k): v for k, v in sorted(by_priority.items())},
        "by_stage": dict(sorted(by_stage.items())),
        "portfolio_subjects": ["CST402", "CST464", "CYT100", "GAMAT101"],
        "portfolio_job_count": sum(by_portfolio_subject.values()),
        "portfolio_by_subject": dict(sorted(by_portfolio_subject.items())),
        "non_portfolio_job_count": len(jobs) - sum(by_portfolio_subject.values()),
    }


def select_jobs(jobs: list[dict[str, Any]], limit: int | None, include_non_pending: bool = False) -> list[dict[str, Any]]:
    out = []
    for j in jobs:
        status = str(j.get("status"))
        if not include_non_pending and status != "PENDING":
            continue
        out.append(j)
    out.sort(key=lambda j: (int(j.get("priority", 9999)), str(j.get("subject_code")), str(j.get("job_id"))))
    if limit is not None:
        out = out[: max(0, limit)]
    return out


def run_worker(job: dict[str, Any], store: QueueStore, usage_store: UsageStore, sessions: dict[str, OpenCodeWorkerSession], sessions_lock: threading.Lock, dry_run: bool, max_retries: int) -> dict[str, Any]:
    job_id = str(job["job_id"])
    model = str(job.get("assigned_model") or "iceman")
    if model not in MODEL_IDS:
        store.update_job(job_id, status="FAILED", last_error=f"invalid_model:{model}")
        return {"job_id": job_id, "status": "FAILED", "error": "invalid_model"}

    store.update_job(job_id, status="RUNNING", assigned_model=model)
    usage_store.record(model, jobs_assigned=1)

    if dry_run:
        # Do not call model; do not mutate output files.
        try:
            manifest_path = PROJECT_ROOT / str(job["input_files"][-1])
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            prompt = build_prompt(job, manifest)
            result = {"status": "DRY_RUN", "prompt_chars": len(prompt), "records": len(manifest.get("records", []))}
        except Exception as e:
            result = {"status": "DRY_RUN", "error": str(e)}
        store.update_job(job_id, status="PENDING", last_error=None, last_dry_run_at=now_iso())
        append_jsonl(JOB_RUN_LOG_PATH, {"ts": now_iso(), "job_id": job_id, "model": model, "dry_run": True, **result})
        return {"job_id": job_id, "model": model, **result}

    last_err = None
    for attempt in range(1, max_retries + 1):
        try:
            with sessions_lock:
                session = sessions.get(model)
                if session is None:
                    session = OpenCodeWorkerSession(model)
                    sessions[model] = session
            # Beam free tier is rate-limited; Iceman handles the same metadata-only queue reliably.
            if model == "beam":
                session = sessions.get("iceman")
                if session is None:
                    session = OpenCodeWorkerSession("iceman")
                    sessions["iceman"] = session
                model = "iceman"
                res = execute_job(job, session, usage_store, dry_run=False)
                if res.get("status") == "COMPLETED":
                    store.update_job(job_id, status="COMPLETED", assigned_model="iceman", last_error=None, completed_at=now_iso())
                    usage_store.record("iceman", jobs_completed=1)
                    append_jsonl(JOB_RUN_LOG_PATH, {"ts": now_iso(), "job_id": job_id, "model": "iceman", "attempt": attempt, "fallback_from": "beam", **res})
                    return {"job_id": job_id, "model": "iceman", **res}
                if res.get("status") == "NEEDS_REVIEW":
                    store.update_job(job_id, status="NEEDS_REVIEW", assigned_model="iceman", last_error=res.get("error"), completed_at=now_iso())
                    usage_store.record("iceman", jobs_needs_review=1)
                    append_jsonl(JOB_RUN_LOG_PATH, {"ts": now_iso(), "job_id": job_id, "model": "iceman", "attempt": attempt, "fallback_from": "beam", **res})
                    return {"job_id": job_id, "model": "iceman", **res}
                last_err = str(res.get("error") or "unknown_error")
            else:
                res = execute_job(job, session, usage_store, dry_run=False)
            status = str(res.get("status"))
            if status == "COMPLETED":
                store.update_job(job_id, status="COMPLETED", last_error=None, completed_at=now_iso())
                usage_store.record(model, jobs_completed=1)
                append_jsonl(JOB_RUN_LOG_PATH, {"ts": now_iso(), "job_id": job_id, "model": model, "attempt": attempt, **res})
                return {"job_id": job_id, "model": model, **res}
            if status == "NEEDS_REVIEW":
                store.update_job(job_id, status="NEEDS_REVIEW", last_error=res.get("error"), completed_at=now_iso())
                usage_store.record(model, jobs_needs_review=1)
                append_jsonl(JOB_RUN_LOG_PATH, {"ts": now_iso(), "job_id": job_id, "model": model, "attempt": attempt, **res})
                return {"job_id": job_id, "model": model, **res}
            last_err = str(res.get("error") or "unknown_error")
        except Exception as e:
            last_err = f"{type(e).__name__}:{e}"
        # bounded retry
        job = store.get(job_id) or job
        retries = int(job.get("retry_count") or 0) + 1
        store.update_job(job_id, retry_count=retries, last_error=last_err)
        if attempt < max_retries:
            time.sleep(min(2 * attempt, 5))

    store.update_job(job_id, status="FAILED", last_error=last_err, failed_at=now_iso())
    usage_store.record(model, jobs_failed=1)
    append_jsonl(JOB_RUN_LOG_PATH, {"ts": now_iso(), "job_id": job_id, "model": model, "status": "FAILED", "error": last_err})
    return {"job_id": job_id, "model": model, "status": "FAILED", "error": last_err}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true", help="Do not call models; report counts and validate manifests")
    parser.add_argument("--concurrency", type=int, default=DEFAULT_CONCURRENCY, help="Max parallel jobs (default: 2)")
    parser.add_argument("--limit", type=int, default=None, help="Max number of PENDING jobs to process")
    parser.add_argument("--max-retries", type=int, default=DEFAULT_MAX_RETRIES, help="Bounded retries per job (default: 2)")
    parser.add_argument("--queue", type=Path, default=JOB_QUEUE_PATH, help="Queue JSONL path")
    parser.add_argument("--include-non-pending", action="store_true", help="Include non-pending jobs in selection (not recommended)")
    args = parser.parse_args()

    if not args.queue.is_file():
        raise SystemExit(f"Queue not found: {args.queue}. Run audit/build_job_queue.py first.")

    store = QueueStore(args.queue)
    usage_store = UsageStore(MODEL_USAGE_PATH)
    jobs = store.snapshot()
    summary = summarize_jobs(jobs)
    selected = select_jobs(jobs, args.limit, include_non_pending=args.include_non_pending)

    print("=== JOB QUEUE DRY RUN REPORT ===" if args.dry_run else "=== JOB QUEUE RUN ===")
    print(json.dumps({
        "queue_file": str(args.queue.relative_to(PROJECT_ROOT) if args.queue.is_relative_to(PROJECT_ROOT) else args.queue),
        "selected_jobs": len(selected),
        "concurrency": max(1, args.concurrency),
        "max_retries": max(1, args.max_retries),
        "summary": summary,
    }, indent=2, ensure_ascii=False))

    if not selected:
        print("No jobs selected.")
        save_usage(MODEL_USAGE_PATH, usage_store.snapshot())
        return

    if args.dry_run:
        # Validate manifests exist and are readable; do not call models.
        missing = []
        manifest_errors = []
        total_records = 0
        for j in selected:
            mp = PROJECT_ROOT / str(j["input_files"][-1])
            if not mp.is_file():
                missing.append(str(mp.relative_to(PROJECT_ROOT)))
                continue
            try:
                m = json.loads(mp.read_text(encoding="utf-8"))
                total_records += int(m.get("record_count", len(m.get("records", []))))
            except Exception as e:
                manifest_errors.append({"job_id": j.get("job_id"), "error": str(e)})
        print(json.dumps({
            "dry_run": True,
            "selected_jobs": len(selected),
            "validated_manifests": len(selected) - len(missing) - len(manifest_errors),
            "missing_manifests": missing[:10],
            "manifest_errors": manifest_errors[:10],
            "total_records_in_selected_jobs": total_records,
        }, indent=2, ensure_ascii=False))
        # ensure MODEL_USAGE.json exists
        save_usage(MODEL_USAGE_PATH, usage_store.snapshot())
        return

    # Real execution
    sessions: dict[str, OpenCodeWorkerSession] = {}
    sessions_lock = threading.Lock()
    results = []
    with ThreadPoolExecutor(max_workers=max(1, args.concurrency)) as ex:
        futs = [ex.submit(run_worker, j, store, usage_store, sessions, sessions_lock, False, max(1, args.max_retries)) for j in selected]
        for fut in as_completed(futs):
            results.append(fut.result())
    print(json.dumps({
        "processed": len(results),
        "by_status": dict(sorted(Counter(r.get("status") for r in results).items())),
        "usage": usage_store.snapshot(),
    }, indent=2, ensure_ascii=False))
    save_usage(MODEL_USAGE_PATH, usage_store.snapshot())


if __name__ == "__main__":
    main()
