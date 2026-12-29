"""Deterministic status dashboard for the video recommendation audit.

Reads the last published dry-run report, summary and SQLite checkpoint using a
read-only connection with a 30s timeout. System utilization is sampled with
psutil or /proc and nvidia-smi when available. This script makes no AI calls
and never writes to the checkpoint database.
"""
from __future__ import annotations

from collections import Counter
from datetime import datetime, timezone
import fcntl
import json
import os
from pathlib import Path
import re
import shutil
import sqlite3
import subprocess
import sys
import time
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
DIRECTORY = ROOT / "audit/video-recommendation-run"
DB_TIMEOUT_SECONDS = 30
REQUIRED_TABLES = ("audit", "discovery_jobs", "search", "youtube_usage", "youtube_backoff")
REJECTION_MARKERS = (
    "video is unavailable.",
    "no question-concept overlap.",
    "omits the defining steps",
)


def load_json(path: Path):
    try:
        return json.loads(path.read_text())
    except (OSError, ValueError):
        return None


def count_lines(path: Path):
    try:
        with path.open("rb") as source:
            return sum(chunk.count(b"\n") for chunk in iter(lambda: source.read(1 << 20), b""))
    except OSError:
        return None


def read_report(path: Path):
    """Aggregate the last published report without modifying any run files."""
    statuses = Counter()
    verified_by_status = Counter()
    recommended_videos = set()
    candidate_videos = set()
    screen_total = 0
    screen_rejected = set()
    planned_queries = set()
    rows = 0
    try:
        with path.open(encoding="utf-8") as report:
            for line in report:
                if not line.strip():
                    continue
                row = json.loads(line)
                rows += 1
                status = row.get("status")
                statuses[status] += 1
                planned_queries.update(query[:250] for query in row.get("queries", []))
                candidate_videos.update(row.get("candidate_ids") or [])
                recommendation = row.get("recommendation")
                if recommendation and recommendation.get("video_id"):
                    recommended_videos.add(recommendation["video_id"])
                    verified_by_status[status] += 1
                screen = row.get("content_screen") or {}
                if isinstance(screen, dict):
                    for video_id, verdict in screen.items():
                        screen_total += 1
                        reason = str((verdict or {}).get("reason") or "")
                        if any(marker in reason.lower() for marker in REJECTION_MARKERS):
                            screen_rejected.add(video_id)
    except (OSError, ValueError):
        return None
    return {
        "rows": rows,
        "statuses": statuses,
        "verified_by_status": verified_by_status,
        "recommended_videos": recommended_videos,
        "candidate_videos": candidate_videos,
        "content_screen_total": screen_total,
        "content_screen_rejected": len(screen_rejected),
        "planned_queries": planned_queries,
    }


def worker_lock_held(directory: Path):
    """Check the advisory flock without creating or modifying the lock file."""
    path = directory / "audit.lock"
    if not path.exists():
        return False
    try:
        with path.open("rb") as handle:
            try:
                fcntl.flock(handle, fcntl.LOCK_SH | fcntl.LOCK_NB)
            except BlockingIOError:
                return True
            finally:
                fcntl.flock(handle, fcntl.LOCK_UN)
    except OSError:
        return None
    return False


def inspect_database(directory: Path, configured_daily_units: int):
    db_path = directory / "checkpoint.sqlite"
    journal_present = (directory / "checkpoint.sqlite-journal").exists()
    wal_present = (directory / "checkpoint.sqlite-wal").exists()
    lock_held = worker_lock_held(directory)
    result = {
        "path": str(db_path),
        "readonly": True,
        "timeout_seconds": DB_TIMEOUT_SECONDS,
        "readable": False,
        "locked": False,
        "warning": None,
        "journal_present": journal_present,
        "wal_present": wal_present,
        "worker_lock_held": lock_held,
        "page_count": None,
        "required_tables_present": False,
        "jobs_total": None,
        "jobs_completed": None,
        "jobs_pending": None,
        "jobs_failed": None,
        "jobs_failed_pending_retry": None,
        "jobs_by_status": None,
        "discovered_videos_count": None,
        "quota_day": None,
        "quota_units_used_today": None,
        "remaining_local_quota_budget": None,
        "retry_after_local_time": None,
        "throughput": None,
    }
    if not db_path.exists():
        result["warning"] = "Checkpoint database does not exist; database-derived counts are unknown."
        return result, None, None

    def unavailable(reason: str, locked: bool = False):
        result["locked"] = locked
        result["warning"] = reason
        return result, None, None

    try:
        with sqlite3.connect(
            db_path.as_uri() + "?mode=ro", uri=True, timeout=DB_TIMEOUT_SECONDS
        ) as db:
            db.execute("PRAGMA query_only = ON")
            page_count = db.execute("PRAGMA page_count").fetchone()
            result["page_count"] = int(page_count[0]) if page_count else 0
            tables = {
                row[0] for row in db.execute("SELECT name FROM sqlite_master WHERE type='table'")
            }
            missing = [name for name in REQUIRED_TABLES if name not in tables]
            if result["page_count"] == 0 or missing:
                reason = (
                    "Checkpoint database is locked or mid-transaction (read-only snapshot has "
                    f"{result['page_count']} pages, missing tables: {', '.join(missing) or 'none'}); "
                    "database-derived counts are unknown and were not fabricated."
                )
                return unavailable(reason, locked=True)
            result["required_tables_present"] = True

            job_rows = db.execute(
                "SELECT query, status FROM discovery_jobs WHERE query LIKE 'api-v3:%'"
            ).fetchall()
            jobs = {query[7:]: status for query, status in job_rows}
            result["jobs_total"] = len(jobs)
            result["jobs_by_status"] = dict(Counter(jobs.values()))
            done = sum(status == "done" for status in jobs.values())
            retry = sum(status == "retry" for status in jobs.values())
            failed = sum(status not in {"done", "pending"} for status in jobs.values())
            result["jobs_completed"] = done
            result["jobs_failed"] = failed
            result["jobs_failed_pending_retry"] = retry
            result["jobs_pending"] = len(jobs) - done - failed

            metadata = db.execute("SELECT result FROM search WHERE query LIKE 'api-v3:%'")
            discovered = {
                video["video_id"]
                for (payload,) in metadata
                for video in json.loads(payload)
                if isinstance(video, dict) and video.get("video_id")
            }
            result["discovered_videos_count"] = len(discovered)

            day = datetime.now(ZoneInfo("America/Los_Angeles")).date().isoformat()
            result["quota_day"] = day
            units = db.execute("SELECT units FROM youtube_usage WHERE day=?", (day,)).fetchone()
            used = int(units[0]) if units else 0
            result["quota_units_used_today"] = used
            result["remaining_local_quota_budget"] = max(0, configured_daily_units - used)

            backoff = db.execute("SELECT retry_at FROM youtube_backoff WHERE id=1").fetchone()
            if backoff and backoff[0]:
                result["retry_after_local_time"] = datetime.fromtimestamp(
                    backoff[0]
                ).astimezone().isoformat()

            cutoff = time.time() - 86400
            checked = [
                row[0] for row in db.execute(
                    "SELECT checked FROM search WHERE query LIKE 'api-v3:%' AND checked >= ?",
                    (cutoff,),
                ) if row[0] is not None
            ]
            if len(checked) >= 2:
                span = max(checked) - min(checked)
                if span > 5:
                    result["throughput"] = {
                        "evidence": "search.checked (last 24h)",
                        "measured_jobs": len(checked),
                        "window_seconds": round(span, 2),
                        "jobs_per_second": round(len(checked) / span, 6),
                    }
            result["readable"] = True
            if journal_present or wal_present or lock_held:
                result["warning"] = (
                    "Checkpoint readable in read-only mode while a journal or worker lock is present; "
                    "counts reflect the committed snapshot only."
                )
            return result, discovered, set(jobs)
    except sqlite3.OperationalError as exc:
        message = str(exc).lower()
        return unavailable(
            f"Checkpoint database is locked or unavailable ({exc}); "
            "database-derived counts are unknown and were not fabricated.",
            locked="locked" in message or "busy" in message,
        )
    except (sqlite3.DatabaseError, ValueError, OSError) as exc:
        return unavailable(
            f"Checkpoint database could not be read ({exc}); "
            "database-derived counts are unknown and were not fabricated."
        )


def cpu_percent_fallback():
    def read_stat():
        fields = Path("/proc/stat").read_text().splitlines()[0].split()[1:]
        values = [int(x) for x in fields]
        idle = values[3] + values[4]
        return idle, sum(values)

    try:
        idle1, total1 = read_stat()
        time.sleep(0.15)
        idle2, total2 = read_stat()
        delta = total2 - total1
        return round(100 * (1 - (idle2 - idle1) / delta), 1) if delta > 0 else None
    except (OSError, IndexError, ValueError):
        return None


def system_metrics():
    try:
        import psutil

        vm = psutil.virtual_memory()
        cpu = round(float(psutil.cpu_percent(interval=0.15)), 1)
        try:
            load = [round(x, 2) for x in os.getloadavg()]
        except OSError:
            load = None
        ram = {
            "total_bytes": vm.total,
            "available_bytes": vm.available,
            "used_bytes": vm.used,
            "utilization_percent": round(float(vm.percent), 1),
        }
        sources = ["psutil", "/proc/stat", "/proc/meminfo"]
    except (ImportError, OSError):
        cpu = cpu_percent_fallback()
        ram = {}
        try:
            info = dict(
                line.split(":", 1) for line in Path("/proc/meminfo").read_text().splitlines()
                if ":" in line
            )
            total = int(info["MemTotal"].split()[0]) * 1024
            available = int(info.get("MemAvailable", info["MemFree"]).split()[0]) * 1024
            ram = {
                "total_bytes": total,
                "available_bytes": available,
                "used_bytes": total - available,
                "utilization_percent": round(100 * (total - available) / total, 1) if total else None,
            }
        except (OSError, KeyError, ValueError, ZeroDivisionError):
            pass
        load = None
        sources = ["/proc/stat", "/proc/meminfo"]

    gpu = {"available": False, "source": None, "name": None,
           "utilization_percent": None, "memory_used_mb": None,
           "memory_total_mb": None, "memory_utilization_percent": None}
    binary = shutil.which("nvidia-smi")
    if binary:
        try:
            process = subprocess.run(
                [binary, "--query-gpu=name,utilization.gpu,memory.used,memory.total",
                 "--format=csv,noheader,nounits"],
                capture_output=True, text=True, timeout=3, check=False,
            )
            first = next((line for line in process.stdout.splitlines() if line.strip()), "")
            parts = [part.strip() for part in first.split(",")]
            if process.returncode == 0 and len(parts) >= 4:
                gpu_used = float(parts[2])
                gpu_total = float(parts[3])
                gpu = {
                    "available": True,
                    "source": "nvidia-smi",
                    "name": parts[0],
                    "utilization_percent": float(parts[1]),
                    "memory_used_mb": gpu_used,
                    "memory_total_mb": gpu_total,
                    "memory_utilization_percent": round(100 * gpu_used / gpu_total, 1)
                    if gpu_total > 0 else None,
                }
                sources.append("nvidia-smi")
        except (OSError, ValueError, subprocess.SubprocessError):
            pass

    return {
        "cpu_utilization_percent": cpu,
        "cpu_count": os.cpu_count(),
        "load_average_1m": load[0] if load else None,
        "ram_utilization_percent": ram.get("utilization_percent"),
        "ram": ram,
        "gpu_utilization_percent": gpu["utilization_percent"],
        "gpu": gpu,
        "sources": sources,
    }


def model_usage(root: Path):
    usage = {
        "model": "opencode-go/hy4-flash",
        "status_script_ai_calls": 0,
        "sources": [],
        "full_audit": None,
        "video_audit_hy4_flash_calls": None,
        "model_check": None,
    }
    report = load_json(root / "audit/USAGE_REPORT.json")
    if isinstance(report, dict) and report.get("model") == "opencode-go/hy4-flash":
        cumulative = report.get("cumulative") or {}
        usage["full_audit"] = {
            "source": "audit/USAGE_REPORT.json",
            "generated_at": report.get("generated_at"),
            "stage": report.get("stage"),
            "ai_calls": cumulative.get("ai_calls_total"),
            "total_tokens": cumulative.get("total_tokens"),
            "cap_respected": cumulative.get("cap_respected"),
        }
        usage["sources"].append("audit/USAGE_REPORT.json")
    for name in ("MODEL_USAGE.json", "FREE_MODEL_USAGE.json"):
        data = load_json(root / "audit" / name)
        if isinstance(data, dict) and "hy4_flash_calls" in data:
            calls = data["hy4_flash_calls"]
            usage["video_audit_hy4_flash_calls"] = (
                max(usage["video_audit_hy4_flash_calls"] or 0, calls)
                if isinstance(calls, int) else usage["video_audit_hy4_flash_calls"]
            )
            usage["sources"].append("audit/" + name)
    try:
        ledger = (root / "audit/VIDEO_RECOMMENDATION_TASK_LEDGER.md").read_text()
        match = re.search(r"model_check:\s*`?([A-Z0-9_]+)`?", ledger)
        if match:
            usage["model_check"] = match.group(1)
    except OSError:
        pass
    return usage


def catalog_topics(summary):
    """Count distinct academic catalog topics using a read-only snapshot query."""
    value = summary.get("academic_topics")
    if isinstance(value, int):
        return value, "summary.json"
    try:
        backend = ROOT / "backend"
        if str(backend) not in sys.path:
            sys.path.insert(0, str(backend))
        from app.db import SessionLocal
        from sqlalchemy import text
        with SessionLocal() as db:
            db.execute(text("SET TRANSACTION READ ONLY"))
            count = db.execute(text("SELECT count(DISTINCT name) FROM topics")).scalar()
        return int(count or 0), "postgres:topics (read-only)"
    except Exception:
        return None, None


def main():
    summary = load_json(DIRECTORY / "summary.json") or {}
    report = read_report(DIRECTORY / "report.jsonl")
    configured_daily_units = summary.get(
        "configured_daily_units", int(os.environ.get("KTU_VIDEO_DAILY_UNITS", 9000))
    )
    db, discovered_videos, job_queries = inspect_database(DIRECTORY, configured_daily_units)
    system = system_metrics()

    report_rows = report["rows"] if report else None
    statuses = report["statuses"] if report else Counter()
    verified_by_status = report["verified_by_status"] if report else Counter()
    candidate_videos = report["candidate_videos"] if report else set()
    if discovered_videos is not None:
        unique_videos = len(discovered_videos | candidate_videos)
        unique_videos_scope = "sqlite_search_cache_and_report_candidates"
    else:
        unique_videos = len(candidate_videos)
        unique_videos_scope = "report_candidates_only"

    planned_queries = (report["planned_queries"] if report else set()) | (job_queries or set())
    done = db["jobs_completed"]
    pending = db["jobs_pending"]
    failed = db["jobs_failed"]
    remaining_estimated = (
        max(0, len(planned_queries) - (done or 0) - (failed or 0))
        if planned_queries and done is not None else None
    )
    completion_percent = (
        round(100 * done / max(1, len(planned_queries)), 3)
        if done is not None and planned_queries else None
    )
    topics_count, topics_source = catalog_topics(summary)

    throughput = db["throughput"]
    eta_seconds = None
    if throughput and remaining_estimated is not None:
        backlog = remaining_estimated
        if backlog > 0 and throughput["jobs_per_second"] > 0:
            eta_seconds = round(backlog / throughput["jobs_per_second"], 1)
            eta_basis = (
                f"Measured {throughput['measured_jobs']} completed discovery jobs over "
                f"{throughput['window_seconds']}s from {throughput['evidence']}; "
                f"{backlog} planned jobs remaining."
            )
        else:
            eta_basis = "No remaining discovery jobs."
    else:
        eta_basis = (
            "Unknown: no measured discovery throughput available "
            + ("while checkpoint database is locked." if db["locked"] else "yet.")
        )

    print(json.dumps({
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "status": "ok" if db["readable"] else "degraded",
        "database_locked": db["locked"],
        "database_warning": db["warning"],
        "database": db,
        "schemes": summary.get("schemes"),
        "branches": summary.get("branches"),
        "semesters": summary.get("semesters"),
        "subjects": summary.get("subjects"),
        "total_questions": summary.get("total_rows"),
        "total_existing_video_mappings": summary.get("association_count"),
        "unique_academic_topics": topics_count,
        "unique_academic_topics_source": topics_source,
        "unique_videos_discovered": unique_videos,
        "unique_videos_discovered_scope": unique_videos_scope,
        "questions_audited": report_rows,
        "videos_retained": statuses.get("KEEP", 0) if report else None,
        "videos_rejected": report["content_screen_rejected"] if report else None,
        "replacement_candidates": statuses.get("REPLACE", 0) if report else None,
        "verified_replacements": (
            verified_by_status.get("REPLACE", 0) + verified_by_status.get("ADD", 0)
        ) if report else None,
        "manual_review_cases": statuses.get("REVIEW", 0) if report else None,
        "report_status_counts": dict(statuses) if report else None,
        "verified_recommendations_by_status": dict(verified_by_status) if report else None,
        "content_screened_candidates": report["content_screen_total"] if report else None,
        "candidate_videos_considered": len(candidate_videos),
        "in_progress_report_tmp_rows": count_lines(DIRECTORY / "report.tmp"),
        "jobs_total": db["jobs_total"],
        "jobs_in_checkpoint": db["jobs_total"],
        "planned_jobs_total": len(planned_queries) if planned_queries else None,
        "jobs_remaining_estimated": remaining_estimated,
        "jobs_completed": done,
        "jobs_pending": pending,
        "jobs_failed": failed,
        "jobs_failed_pending_retry": db["jobs_failed_pending_retry"],
        "jobs_by_status": db["jobs_by_status"],
        "discovery_completion_percent": completion_percent,
        "quota_day": db["quota_day"],
        "configured_daily_units": configured_daily_units,
        "quota_units_used_today": db["quota_units_used_today"],
        "remaining_local_quota_budget": db["remaining_local_quota_budget"],
        "retry_after_local_time": db["retry_after_local_time"],
        "hy4_flash_usage": model_usage(ROOT),
        "system": system,
        "cpu_utilization_percent": system.get("cpu_utilization_percent"),
        "ram_utilization_percent": system.get("ram_utilization_percent"),
        "gpu_utilization_percent": system.get("gpu_utilization_percent"),
        "throughput": throughput,
        "eta_seconds": eta_seconds,
        "eta": "unknown" if eta_seconds is None else f"{eta_seconds / 3600:.2f} hours",
        "eta_basis": eta_basis,
        # Backwards-compatible keys
        "pyqs": summary.get("pyqs", summary.get("total_rows")),
        "academic_topics": topics_count,
        "existing_mappings": summary.get("association_count"),
        "questions_processed": summary.get("total_rows"),
        "questions_with_completed_discovery": summary.get("search_completed"),
        "videos_discovered_in_cache": db["discovered_videos_count"],
        "videos_verified": len(report["recommended_videos"]) if report else None,
        "proposed_replacements": summary.get("REPLACE", statuses.get("REPLACE", 0) if report else None),
        "proposed_additions": summary.get("ADD", statuses.get("ADD", 0) if report else None),
        "questions_requiring_review": summary.get("REVIEW", statuses.get("REVIEW", 0) if report else None),
        "last_search_error": summary.get("search_error"),
    }, indent=2))


if __name__ == "__main__":
    main()
