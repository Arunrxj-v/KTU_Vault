#!/usr/bin/env python3
"""Reusable, resumable batch runner for KTU Vault audit stages A/B/C/D.

Features
--------
* Persistent JSON checkpoint with atomic replacement (``audit/CHECKPOINT.json``).
* Resumable JSONL streams: completed entity IDs are discovered from the output
  file itself, so an interrupted run never duplicates or rewrites results.
* Configurable batch size and worker concurrency (ThreadPoolExecutor).
* Content-hash caching and deduplication via an append-only JSONL cache
  (``audit/RESULT_CACHE.jsonl``) keyed by ``<namespace>:<sha256>``.
* Bounded retries with linear backoff and structured JSON error logging
  (``audit/ERRORS.jsonl``).
* Usage tracking skeleton (``audit/USAGE_LOG.jsonl``) and a 10% budget guard for
  later LLM stages (Stage B/C/D). Stage A never makes LLM or network calls.
* Progress reporting and per-subject progress stored in the checkpoint.

Library use (by ``deterministic_checks.py`` and later stages)::

    engine = AuditEngine(EngineConfig(stage="A"))
    stats = engine.run_stream(
        name="questions",
        items=question_items,
        output_path=AUDIT_DIR / "QUESTION_RESULTS.jsonl",
        processor=check_question,
        content_of=lambda item: item,
        id_field="id",
        subject_of=lambda item: item["subject_key"],
    )

No production database writes are ever performed by this module.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import logging
import os
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from dataclasses import asdict, dataclass, field
from datetime import UTC, datetime
from pathlib import Path
from typing import Any, Callable

PROJECT_ROOT = Path(__file__).resolve().parents[1]
AUDIT_DIR = PROJECT_ROOT / "audit"
DEFAULT_MODEL = "opencode-go/hy4-flash"
BUDGET_GUARD_FRACTION = 0.10

LOG = logging.getLogger("audit_engine")

# Keys that identify an entity rather than describing its content. On a cache
# hit these are always copied from the current item so cached results computed
# for a different entity with identical content are never misattributed.
IDENTITY_KEYS = (
    "id",
    "question_id",
    "answer_id",
    "subject_id",
    "paper_id",
    "scheme",
    "subject_code",
    "question_number",
    "subquestion",
    "choice_group",
    "video_id",
    "canonical_video_id",
    "batch_index",
)


def utc_now() -> str:
    return datetime.now(UTC).isoformat()


def canonical_json(value: Any) -> str:
    return json.dumps(
        value, sort_keys=True, separators=(",", ":"), ensure_ascii=False, default=str
    )


def content_hash(value: Any) -> str:
    """Stable SHA-256 content hash for caching and deduplication."""
    return hashlib.sha256(canonical_json(value).encode("utf-8")).hexdigest()


def load_jsonl(path: Path) -> list[dict]:
    if not path.is_file():
        return []
    out: list[dict] = []
    with path.open("r", encoding="utf-8") as handle:
        for line_no, line in enumerate(handle, 1):
            line = line.strip()
            if not line:
                continue
            try:
                obj = json.loads(line)
            except json.JSONDecodeError as exc:
                LOG.warning("Ignoring malformed JSONL line %s:%d (%s)", path, line_no, exc)
                continue
            if isinstance(obj, dict):
                out.append(obj)
    return out


def append_jsonl(path: Path, records: list[dict]) -> None:
    if not records:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        for record in records:
            handle.write(json.dumps(record, ensure_ascii=False, separators=(",", ":")) + "\n")
        handle.flush()


def completed_ids(path: Path, id_field: str = "id") -> set[str]:
    """Recover completed entity IDs from an existing output stream."""
    if not path.is_file():
        return set()
    done: set[str] = set()
    with path.open("r", encoding="utf-8") as handle:
        for line_no, line in enumerate(handle, 1):
            line = line.strip()
            if not line:
                continue
            try:
                obj = json.loads(line)
            except json.JSONDecodeError as exc:
                LOG.warning("Ignoring malformed output line %s:%d (%s)", path, line_no, exc)
                continue
            if isinstance(obj, dict) and obj.get(id_field) is not None:
                done.add(str(obj[id_field]))
    return done


def atomic_write_json(path: Path, payload: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    os.replace(tmp, path)


@dataclass
class EngineConfig:
    stage: str = "A"
    model: str = DEFAULT_MODEL
    batch_size: int = 500
    concurrency: int = 1
    max_retries: int = 3
    retry_backoff_seconds: float = 0.25
    checkpoint_every: int = 2
    progress_every: int = 5
    checkpoint_path: Path = field(default_factory=lambda: AUDIT_DIR / "CHECKPOINT.json")
    cache_path: Path = field(default_factory=lambda: AUDIT_DIR / "RESULT_CACHE.jsonl")
    errors_path: Path = field(default_factory=lambda: AUDIT_DIR / "ERRORS.jsonl")
    usage_path: Path = field(default_factory=lambda: AUDIT_DIR / "USAGE_LOG.jsonl")
    resume: bool = True
    strict: bool = False
    deterministic: bool = True
    budget_guard_fraction: float = BUDGET_GUARD_FRACTION

    def to_dict(self) -> dict:
        payload = asdict(self)
        for key in ("checkpoint_path", "cache_path", "errors_path", "usage_path"):
            payload[key] = str(payload[key])
        return payload


class AuditEngine:
    """Resumable batch execution with content-hash caching and structured logs."""

    def __init__(self, config: EngineConfig | None = None) -> None:
        self.config = config or EngineConfig()
        self._io_lock = threading.Lock()
        self._cache: dict[str, dict] = {}
        self._load_cache()
        self.checkpoint = self._load_checkpoint()
        self._sync_checkpoint_config()

    # ------------------------------------------------------------------ setup
    def _load_cache(self) -> None:
        for row in load_jsonl(self.config.cache_path):
            key = row.get("key")
            if isinstance(key, str) and "result" in row:
                self._cache[key] = row["result"]

    def _load_checkpoint(self) -> dict:
        if self.config.resume and self.config.checkpoint_path.is_file():
            try:
                data = json.loads(self.config.checkpoint_path.read_text(encoding="utf-8"))
                if isinstance(data, dict):
                    return data
            except (OSError, json.JSONDecodeError) as exc:
                LOG.warning("Could not read checkpoint %s: %s", self.config.checkpoint_path, exc)
        return {
            "schema_version": "1.0",
            "stage": self.config.stage,
            "status": "RUNNING",
            "model": self.config.model,
            "deterministic": self.config.deterministic,
            "llm_calls": 0,
            "started_at": utc_now(),
            "updated_at": utc_now(),
            "config": self.config.to_dict(),
            "counters": {},
            "streams": {},
            "usage": self._empty_usage(),
            "per_subject_progress": {},
            "reconciliation": {},
        }

    def _sync_checkpoint_config(self) -> None:
        self.checkpoint["stage"] = self.config.stage
        self.checkpoint["model"] = self.config.model
        self.checkpoint["deterministic"] = self.config.deterministic
        self.checkpoint["config"] = self.config.to_dict()
        self.checkpoint.setdefault("counters", {})
        self.checkpoint.setdefault("streams", {})
        self.checkpoint.setdefault("per_subject_progress", {})
        self.checkpoint.setdefault("reconciliation", {})
        self.checkpoint.setdefault("usage", self._empty_usage())

    @staticmethod
    def _empty_usage() -> dict:
        return {
            "llm_calls": 0,
            "input_tokens": 0,
            "output_tokens": 0,
            "total_tokens": 0,
            "estimated_cost_usd": 0.0,
            "model": DEFAULT_MODEL,
            "budget_guard_fraction": BUDGET_GUARD_FRACTION,
            "events": 0,
        }

    def save_checkpoint(self, status: str | None = None, extra: dict | None = None) -> None:
        self.checkpoint["updated_at"] = utc_now()
        if status:
            self.checkpoint["status"] = status
        if extra:
            self.checkpoint.update(extra)
        atomic_write_json(self.config.checkpoint_path, self.checkpoint)

    def load_checkpoint(self) -> dict:
        return self.checkpoint

    # ------------------------------------------------------------ logging/usage
    def log_error(self, payload: dict) -> None:
        record = {"timestamp": utc_now(), "stage": self.config.stage, **payload}
        with self._io_lock:
            append_jsonl(self.config.errors_path, [record])
        self.checkpoint["counters"]["errors"] = self.checkpoint["counters"].get("errors", 0) + 1

    def record_usage(
        self,
        *,
        llm_calls: int = 0,
        input_tokens: int = 0,
        output_tokens: int = 0,
        estimated_cost_usd: float = 0.0,
        namespace: str = "",
        note: str = "",
    ) -> dict:
        """Usage tracking skeleton; later LLM stages call this per batch."""
        usage = self.checkpoint["usage"]
        usage["llm_calls"] += llm_calls
        usage["input_tokens"] += input_tokens
        usage["output_tokens"] += output_tokens
        usage["total_tokens"] += input_tokens + output_tokens
        usage["estimated_cost_usd"] = round(
            usage["estimated_cost_usd"] + estimated_cost_usd, 6
        )
        usage["events"] += 1
        usage["model"] = self.config.model
        self.checkpoint["llm_calls"] = usage["llm_calls"]
        event = {
            "timestamp": utc_now(),
            "stage": self.config.stage,
            "namespace": namespace,
            "llm_calls": llm_calls,
            "input_tokens": input_tokens,
            "output_tokens": output_tokens,
            "estimated_cost_usd": estimated_cost_usd,
            "note": note,
        }
        with self._io_lock:
            append_jsonl(self.config.usage_path, [event])
        return event

    def can_call_llm(
        self,
        *,
        remaining_monthly_allowance: float,
        estimated_cost_usd: float,
        guard_fraction: float | None = None,
    ) -> bool:
        """Budget guard: never exceed the configured fraction of remaining allowance."""
        fraction = (
            self.config.budget_guard_fraction if guard_fraction is None else guard_fraction
        )
        ceiling = max(0.0, remaining_monthly_allowance) * fraction
        spent = float(self.checkpoint["usage"]["estimated_cost_usd"])
        return (spent + estimated_cost_usd) <= ceiling

    # ----------------------------------------------------------- batch runner
    def _process_one(
        self,
        item: dict,
        *,
        processor: Callable[[dict], dict],
        content_of: Callable[[dict], Any],
        namespace: str,
        dedup: bool,
        item_id: str,
        batch_index: int,
    ) -> dict:
        payload = content_of(item)
        digest = content_hash(payload)
        cache_key = f"{namespace}:{digest}"
        cached = self._cache.get(cache_key) if dedup else None
        if cached is not None:
            result = dict(cached)
            for key in IDENTITY_KEYS:
                if key in item:
                    result[key] = item[key]
            result["content_hash"] = digest
            result["cache_hit"] = True
            return result

        last_exc: Exception | None = None
        for attempt in range(1, self.config.max_retries + 1):
            try:
                result = dict(processor(item))
                result.setdefault("content_hash", digest)
                result["cache_hit"] = False
                if dedup:
                    with self._io_lock:
                        self._cache[cache_key] = result
                        append_jsonl(
                            self.config.cache_path,
                            [{"key": cache_key, "sha256": digest, "result": result}],
                        )
                return result
            except Exception as exc:  # bounded retries + structured error logging
                last_exc = exc
                if attempt < self.config.max_retries:
                    time.sleep(self.config.retry_backoff_seconds * attempt)
        self.log_error(
            {
                "level": "ERROR",
                "namespace": namespace,
                "batch_index": batch_index,
                "item_id": item_id,
                "content_hash": digest,
                "attempts": self.config.max_retries,
                "error_type": type(last_exc).__name__,
                "error_message": str(last_exc),
            }
        )
        if self.config.strict:
            raise RuntimeError(f"Processing failed for {namespace}:{item_id}") from last_exc
        return {
            "id": item_id,
            "content_hash": digest,
            "status": "ERROR",
            "error_type": type(last_exc).__name__ if last_exc else "UnknownError",
            "cache_hit": False,
        }

    def run_stream(
        self,
        *,
        name: str,
        items: list[dict],
        output_path: Path,
        processor: Callable[[dict], dict],
        content_of: Callable[[dict], Any] | None = None,
        id_field: str = "id",
        subject_of: Callable[[dict], str | None] | None = None,
        cache_namespace: str | None = None,
        dedup: bool = True,
        reset: bool = False,
        on_record: Callable[[dict], None] | None = None,
    ) -> dict:
        """Process all pending items in resumable batches and append JSONL results."""
        content_of = content_of or (lambda item: item)
        namespace = cache_namespace or name
        output_path.parent.mkdir(parents=True, exist_ok=True)
        if reset or not self.config.resume:
            output_path.write_text("", encoding="utf-8")
            done = set()
        else:
            done = completed_ids(output_path, id_field)

        pending = [
            item for item in items if str(item.get(id_field, "")) not in done
        ]
        total = len(items)
        stream = self.checkpoint["streams"].setdefault(name, {})
        batch_size = max(1, self.config.batch_size)
        total_batches = (len(pending) + batch_size - 1) // batch_size
        stream.update(
            {
                "output_path": str(output_path),
                "id_field": id_field,
                "total_items": total,
                "total_batches": (total + batch_size - 1) // batch_size,
                "resumed_completed": len(done),
                "pending_items": len(pending),
                "processed_this_run": 0,
            }
        )
        started = time.monotonic()
        LOG.info(
            "[%s/%s] stream=%s items=%d pending=%d batches=%d concurrency=%d",
            self.config.stage,
            namespace,
            name,
            total,
            len(pending),
            total_batches,
            self.config.concurrency,
        )

        executor = (
            ThreadPoolExecutor(max_workers=max(1, self.config.concurrency))
            if self.config.concurrency > 1
            else None
        )
        try:
            for batch_index in range(total_batches):
                batch = pending[batch_index * batch_size : (batch_index + 1) * batch_size]
                if executor:
                    futures = [
                        executor.submit(
                            self._process_one,
                            item,
                            processor=processor,
                            content_of=content_of,
                            namespace=namespace,
                            dedup=dedup,
                            item_id=str(item.get(id_field, "")),
                            batch_index=batch_index,
                        )
                        for item in batch
                    ]
                    results = [future.result() for future in futures]
                else:
                    results = [
                        self._process_one(
                            item,
                            processor=processor,
                            content_of=content_of,
                            namespace=namespace,
                            dedup=dedup,
                            item_id=str(item.get(id_field, "")),
                            batch_index=batch_index,
                        )
                        for item in batch
                    ]

                append_jsonl(output_path, results)
                for item, result in zip(batch, results):
                    if on_record:
                        on_record(result)
                    if subject_of:
                        subject_key = subject_of(item)
                        if subject_key is not None:
                            progress = self.checkpoint["per_subject_progress"].setdefault(
                                str(subject_key),
                                {
                                    "questions": 0,
                                    "answers": 0,
                                    "videos": 0,
                                    "fixes": 0,
                                    "status": "RUNNING",
                                },
                            )
                            bucket = {"questions": "questions", "answers": "answers", "videos": "videos"}.get(name)
                            if bucket:
                                progress[bucket] += 1

                stream["processed_this_run"] += len(results)
                stream["batches_completed"] = stream.get("batches_completed", 0) + 1
                cache_hits = sum(1 for r in results if r.get("cache_hit"))
                errors = sum(1 for r in results if r.get("status") == "ERROR")
                counters = self.checkpoint["counters"]
                counters["records_written"] = counters.get("records_written", 0) + len(results)
                counters["cache_hits"] = counters.get("cache_hits", 0) + cache_hits

                if stream["batches_completed"] % max(1, self.config.checkpoint_every) == 0:
                    self.save_checkpoint()
                if stream["batches_completed"] % max(1, self.config.progress_every) == 0 or (
                    batch_index + 1 == total_batches
                ):
                    elapsed = max(0.001, time.monotonic() - started)
                    rate = stream["processed_this_run"] / elapsed
                    print(
                        f"[{self.config.stage}] {name}: batch "
                        f"{batch_index + 1}/{total_batches} | "
                        f"{stream['processed_this_run']}/{len(pending)} pending "
                        f"({len(done) + stream['processed_this_run']}/{total} total) | "
                        f"{rate:.0f} rec/s | cache_hits={cache_hits} errors={errors}",
                        flush=True,
                    )
        finally:
            if executor:
                executor.shutdown(wait=True)

        stream["elapsed_seconds"] = round(time.monotonic() - started, 3)
        stream["status"] = "COMPLETED" if len(done) + stream["processed_this_run"] >= total else "PARTIAL"
        self.save_checkpoint()
        return stream


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage", default="A")
    parser.add_argument("--batch-size", type=int, default=500)
    parser.add_argument("--concurrency", type=int, default=1)
    parser.add_argument("--checkpoint", type=Path, default=AUDIT_DIR / "CHECKPOINT.json")
    parser.add_argument("--status", action="store_true", help="Print checkpoint status")
    parser.add_argument("--reset", action="store_true", help="Ignore cached/completed state")
    args = parser.parse_args(argv)
    config = EngineConfig(
        stage=args.stage,
        batch_size=args.batch_size,
        concurrency=args.concurrency,
        checkpoint_path=args.checkpoint,
        resume=not args.reset,
    )
    engine = AuditEngine(config)
    if args.status:
        print(
            json.dumps(
                {
                    "stage": engine.checkpoint.get("stage"),
                    "status": engine.checkpoint.get("status"),
                    "counters": engine.checkpoint.get("counters"),
                    "streams": engine.checkpoint.get("streams"),
                },
                indent=2,
            )
        )
    else:
        engine.save_checkpoint()
        print(f"Initialized checkpoint {config.checkpoint_path} (stage={config.stage})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
