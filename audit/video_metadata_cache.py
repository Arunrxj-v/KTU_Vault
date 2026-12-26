#!/usr/bin/env python3
"""Deterministic/network YouTube metadata cache (0 LLM calls).

Fetches metadata ONCE per canonical 11-char YouTube video ID found in
``data/question-topic-videos.json`` using
``yt-dlp --dump-single-json --skip-download``. Bounded concurrency (<= 6),
respectful adaptive rate-limit backoff and bounded retries. Results are appended
to ``audit/VIDEO_CACHE.jsonl``; subsequent runs resume strictly by cached ID and
never refetch a cached ID (unless ``--retry-errors`` is explicitly passed).

No transcript is downloaded or inspected: ``transcript_available`` is false and
``transcript_inspected`` is false on every record, so downstream stages never
claim transcript/chapter verification from metadata alone.

Usage::
    .venv/bin/python audit/video_metadata_cache.py --limit 20
    .venv/bin/python audit/video_metadata_cache.py --concurrency 6
"""

from __future__ import annotations

import argparse
import json
import os
import random
import shutil
import subprocess
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

PROJECT_ROOT = Path(__file__).resolve().parents[1]
QTV_PATH = PROJECT_ROOT / "data" / "question-topic-videos.json"
CACHE_PATH = PROJECT_ROOT / "audit" / "VIDEO_CACHE.jsonl"
SUMMARY_PATH = PROJECT_ROOT / "audit" / "VIDEO_CACHE_SUMMARY.json"

MAX_CONCURRENCY = 6
MAX_RETRIES = 3
BASE_BACKOFF = 4.0
RATE_LIMIT_PATTERNS = (
    "429", "too many requests", "rate-limit", "rate limit",
    "sign in to confirm", "bot", "403 forbidden", "temporarily unavailable",
)
UNAVAILABLE_PATTERNS = (
    "video unavailable", "private video", "this video is unavailable",
    "has been removed", "uploader has not made this video available",
    "member-only", "join this channel", "age-restricted",
)
DESCRIPTION_LIMIT = 400


def utc_now() -> str:
    return datetime.now(UTC).isoformat()


def yt_video_id(url: str | None) -> str | None:
    import re

    m = re.search(r"(?:[?&]v=|youtu\.be/|/embed/)([A-Za-z0-9_-]{11})", url or "")
    return m.group(1) if m else None


def canonical_ids() -> list[str]:
    data = json.loads(QTV_PATH.read_text(encoding="utf-8"))
    ids: set[str] = set()
    for entry in (data.get("videos") or {}).values():
        vid = yt_video_id((entry or {}).get("url", ""))
        if vid:
            ids.add(vid)
    return sorted(ids)


def load_cached(*, retry_errors: bool = False) -> dict[str, dict]:
    """Latest-wins cache view; append-only file is never rewritten."""
    out: dict[str, dict] = {}
    if not CACHE_PATH.is_file():
        return out
    with CACHE_PATH.open("r", encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if not line:
                continue
            try:
                obj = json.loads(line)
            except json.JSONDecodeError:
                continue
            vid = obj.get("video_id")
            if isinstance(vid, str) and vid:
                out[vid] = obj
    if retry_errors:
        for vid, obj in list(out.items()):
            if obj.get("availability") == "error":
                del out[vid]
    return out


def fetch_one(video_id: str, yt_dlp: str, timeout: int) -> dict[str, Any]:
    url = f"https://www.youtube.com/watch?v={video_id}"
    cmd = [
        yt_dlp, "--dump-single-json", "--skip-download", "--no-playlist",
        "--socket-timeout", "10", "--retries", "1", "--no-warnings",
        url,
    ]
    stderr_tail = ""
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            proc = subprocess.run(
                cmd, capture_output=True, text=True, timeout=timeout,
                check=False,
            )
            stderr_tail = (proc.stderr or "")[-800:]
            stdout = (proc.stdout or "").strip()
            if proc.returncode == 0 and stdout.startswith("{"):
                try:
                    meta = json.loads(stdout)
                except json.JSONDecodeError as exc:
                    raise RuntimeError(f"Invalid yt-dlp JSON: {exc}") from exc
                return summarize_metadata(video_id, meta, stderr_tail)
            low = stderr_tail.lower()
            if any(p in low for p in UNAVAILABLE_PATTERNS):
                return {
                    "video_id": video_id,
                    "title": None,
                    "channel": None,
                    "description_excerpt": None,
                    "duration": None,
                    "availability": "unavailable",
                    "chapters_available": False,
                    "chapter_count": 0,
                    "subtitle_tracks_detected": False,
                    "transcript_available": False,
                    "transcript_inspected": False,
                    "last_checked": utc_now(),
                    "error": stderr_tail.strip()[:300] or "video unavailable",
                }
            rate_limited = any(p in low for p in RATE_LIMIT_PATTERNS)
            if attempt < MAX_RETRIES:
                backoff = BASE_BACKOFF * (3 ** (attempt - 1)) if rate_limited else BASE_BACKOFF * attempt
                time.sleep(backoff + random.uniform(0.0, 1.5))
                continue
            return error_record(video_id, stderr_tail or f"yt-dlp exit {proc.returncode}", rate_limited)
        except subprocess.TimeoutExpired:
            stderr_tail = "yt-dlp timeout"
            if attempt < MAX_RETRIES:
                time.sleep(BASE_BACKOFF * attempt + random.uniform(0.0, 1.0))
                continue
            return error_record(video_id, stderr_tail, False)
        except Exception as exc:  # noqa: BLE001
            stderr_tail = f"{type(exc).__name__}: {exc}"
            if attempt < MAX_RETRIES:
                time.sleep(BASE_BACKOFF * attempt)
                continue
            return error_record(video_id, stderr_tail, False)
    return error_record(video_id, stderr_tail or "unknown failure", False)


def summarize_metadata(video_id: str, meta: dict[str, Any], stderr: str) -> dict[str, Any]:
    chapters = meta.get("chapters") or []
    subs = meta.get("subtitles") or {}
    auto_subs = meta.get("automatic_captions") or {}
    description = (meta.get("description") or "").strip()
    excerpt = " ".join(description.split())[:DESCRIPTION_LIMIT] if description else None
    return {
        "video_id": video_id,
        "title": (meta.get("title") or "").strip() or None,
        "channel": (meta.get("channel") or meta.get("uploader") or "").strip() or None,
        "description_excerpt": excerpt,
        "duration": meta.get("duration"),
        "availability": "available",
        "chapters_available": bool(chapters),
        "chapter_count": len(chapters),
        "subtitle_tracks_detected": bool(subs or auto_subs),
        "transcript_available": False,
        "transcript_inspected": False,
        "last_checked": utc_now(),
        "error": None,
    }


def error_record(video_id: str, error: str, rate_limited: bool) -> dict[str, Any]:
    return {
        "video_id": video_id,
        "title": None,
        "channel": None,
        "description_excerpt": None,
        "duration": None,
        "availability": "error",
        "chapters_available": False,
        "chapter_count": 0,
        "subtitle_tracks_detected": False,
        "transcript_available": False,
        "transcript_inspected": False,
        "rate_limited": rate_limited,
        "last_checked": utc_now(),
        "error": error.strip()[:300],
    }


class RateLimiter:
    """Adaptive polite pacing shared by all worker threads."""

    def __init__(self, base_delay: float = 0.15) -> None:
        self.base_delay = base_delay
        self.delay = base_delay
        self.lock = threading.Lock()
        self.next_slot = time.monotonic()

    def wait(self) -> None:
        with self.lock:
            now = time.monotonic()
            slot = max(now, self.next_slot)
            self.next_slot = slot + self.delay
        time.sleep(max(0.0, slot - time.monotonic()))

    def note_error(self, rate_limited: bool) -> None:
        with self.lock:
            self.delay = min(3.0, self.delay * (3.0 if rate_limited else 1.5))

    def note_success(self) -> None:
        with self.lock:
            self.delay = max(self.base_delay, self.delay * 0.9)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--concurrency", type=int, default=4)
    parser.add_argument("--limit", type=int, default=0, help="Process at most N uncached IDs")
    parser.add_argument("--timeout", type=int, default=35, help="Per yt-dlp call timeout (s)")
    parser.add_argument("--retry-errors", action="store_true",
                        help="Explicitly retry previously errored IDs (default: never refetch cached ID)")
    args = parser.parse_args(argv)
    concurrency = max(1, min(MAX_CONCURRENCY, args.concurrency))
    yt_dlp = shutil.which("yt-dlp") or str(Path.home() / ".local" / "bin" / "yt-dlp")
    if not Path(yt_dlp).is_file():
        raise RuntimeError(f"yt-dlp binary not found: {yt_dlp}")

    all_ids = canonical_ids()
    cached = load_cached(retry_errors=args.retry_errors)
    pending = [vid for vid in all_ids if vid not in cached]
    if args.limit:
        pending = pending[: args.limit]
    started = time.monotonic()
    print(
        f"[VIDEO CACHE] unique_ids={len(all_ids)} cached={len(cached)} "
        f"pending={len(pending)} concurrency={concurrency}",
        flush=True,
    )

    limiter = RateLimiter()
    write_lock = threading.Lock()
    counts = {"available": 0, "unavailable": 0, "error": 0}
    with CACHE_PATH.open("a", encoding="utf-8") as handle:

        def worker(video_id: str) -> dict[str, Any]:
            limiter.wait()
            res = fetch_one(video_id, yt_dlp, args.timeout)
            if res["availability"] == "error":
                limiter.note_error(bool(res.get("rate_limited")))
            else:
                limiter.note_success()
            with write_lock:
                handle.write(json.dumps(res, ensure_ascii=False, separators=(",", ":")) + "\n")
                handle.flush()
                counts[res["availability"]] = counts.get(res["availability"], 0) + 1
                done = sum(counts.values())
                if done % 100 == 0 or done == len(pending):
                    elapsed = max(0.001, time.monotonic() - started)
                    print(
                        f"[VIDEO CACHE] {done}/{len(pending)} | "
                        f"available={counts['available']} unavailable={counts['unavailable']} "
                        f"error={counts['error']} | {done / elapsed:.2f}/s | "
                        f"pacing={limiter.delay:.2f}s",
                        flush=True,
                    )
            return res

        with ThreadPoolExecutor(max_workers=concurrency) as executor:
            futures = [executor.submit(worker, vid) for vid in pending]
            for future in as_completed(futures):
                future.result()

    summary = {
        "generated_at": utc_now(),
        "elapsed_seconds": round(time.monotonic() - started, 3),
        "llm_calls": 0,
        "yt_dlp_command": "--dump-single-json --skip-download --no-playlist",
        "concurrency": concurrency,
        "unique_video_ids": len(all_ids),
        "cached_before": len(load_cached()),
        "fetched_this_run": sum(counts.values()),
        "counts_this_run": counts,
        "transcript_inspected": False,
    }
    SUMMARY_PATH.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
