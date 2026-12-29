#!/usr/bin/env python3
"""Persistent, resumable KTU Vault video quality-control worker.

Stages:
  * read-only question/subject/module metadata from PostgreSQL via
    ``app.db.SessionLocal`` (never writes to PostgreSQL);
  * register legacy mappings from ``data/question-topic-videos.json``;
  * gate evaluation on extraction-repair integrity state;
  * fetch temporary media/captions with yt-dlp, analyze deterministically,
    request a vision-only OpenCode review, fuse with ``evaluate_video``;
  * discover replacement candidates with the budgeted YouTube Data API and
    write admin review-queue items (never modifies production mappings);
  * run a bounded, resumable batch with per-video SQLite commits.

All SQLite state lives in ``<run-dir>/quality.sqlite`` (WAL); discovery uses a
separate ``<run-dir>/discovery.sqlite``. Operational logs go to stderr; CLI
summaries are JSON on stdout.
"""
from __future__ import annotations

import argparse
import hashlib
import html
import json
import math
import os
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import time
from collections import Counter, defaultdict
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Any, Iterable

ROOT = Path(__file__).resolve().parents[1]
for _path in (ROOT, ROOT / "backend"):
    if str(_path) not in sys.path:
        sys.path.insert(0, str(_path))

from audit.deepseek_quality_review import ReviewUnavailable, review_teaching  # noqa: E402
from audit.media_quality import analyze_media  # noqa: E402
from audit.recommendation_engine import (  # noqa: E402
    canonical_video_id,
    classify_question,
    search_queries,
)
from audit.video_quality import evaluate_video  # noqa: E402
from audit.youtube_data_api import YouTubeDataAPI  # noqa: E402

DEFAULT_RUN_DIR = ROOT / "audit" / "video-quality-run"
QTV_PATH = ROOT / "data" / "question-topic-videos.json"
VIDEO_CACHE_PATH = ROOT / "audit" / "VIDEO_CACHE.jsonl"
TRUSTED_SOURCES_PATH = ROOT / "audit" / "trusted_sources.json"
STATE_DIR = ROOT / "audit" / "extraction_repair" / "state"
TEMP_BASE = Path("/tmp/ktu-vq")
SCHEMA_VERSION = 1
DEFAULT_DAILY_API_UNITS = 8000
DEFAULT_MAX_QUERIES = 2
DEFAULT_MAX_CANDIDATES = 4
RATE_LIMIT_BACKOFF_MINUTES = 60
MODEL_CALLS_FILENAME = "model_calls.jsonl"
REVIEW_QUEUE_FILENAME = "review_queue.json"
MEDIA_SAMPLE_COUNT = 12
EVIDENCE_FRAME_COUNT = 4
MAX_TRANSCRIPT_WORDS_DISPLAY = 500
STOPWORDS = {
    "the", "a", "an", "and", "or", "but", "if", "then", "than", "that", "this",
    "these", "those", "of", "to", "in", "on", "for", "with", "from", "by", "as",
    "at", "is", "are", "was", "were", "be", "been", "being", "it", "its", "or",
    "you", "your", "we", "our", "they", "their", "he", "she", "his", "her",
    "what", "which", "who", "whom", "whose", "when", "where", "why", "how",
    "all", "any", "both", "each", "few", "more", "most", "other", "some", "such",
    "no", "nor", "not", "only", "own", "same", "so", "too", "very", "can",
    "will", "just", "should", "now", "do", "does", "did", "doing", "have", "has",
    "had", "having", "about", "above", "after", "again", "against", "below",
    "between", "during", "into", "through", "under", "until", "up", "down",
    "out", "off", "over", "under", "further", "once", "here", "there", "also",
    "explain", "describe", "discuss", "define", "state", "list", "write", "draw",
    "differentiate", "compare", "mention", "give", "marks", "mark", "question",
    "answer", "example", "using", "used", "use", "may", "might", "must", "shall",
}
TRUSTED_CHANNEL_MATCH_NOTE = "ranking only; never auto-approves"

POLICY_KEY = "media_processing_policy"
POLICY_TEXT = (
    "Media is processed only for public, access-unrestricted YouTube videos "
    "recommended on this platform. Media files are temporary and deleted after "
    "feature extraction; only representative evidence frames are retained for "
    "admin review. Private, members-only, age-restricted or otherwise access-"
    "controlled videos are never attempted and access controls are never bypassed."
)

REPORT_CATEGORIES = (
    "video_poor_audio",
    "video_unclear_explanation",
    "video_unreadable_writing",
    "video_wrong_topic",
    "video_incorrect_teaching",
    "video_broken_link",
)

RATE_LIMIT_PATTERNS = (
    "429", "too many requests", "rate limit", "rate-limit", "rate_limit",
    "sign in to confirm", "confirm you're not a bot", "confirm you are not a bot",
    "bot check", "temporarily unavailable", "try again later",
)
RESTRICTED_PATTERNS = (
    "private video", "members-only", "member-only", "join this channel",
    "age-restricted", "video unavailable", "this video is unavailable",
    "has been removed", "uploader has not made this video available",
)

_MEDIA_TABLES_SQL = """
CREATE TABLE IF NOT EXISTS kv (
    key TEXT PRIMARY KEY,
    value TEXT,
    updated_at TEXT
);
CREATE TABLE IF NOT EXISTS policy (
    id INTEGER PRIMARY KEY CHECK (id = 1),
    key TEXT,
    value TEXT,
    updated_at TEXT
);
CREATE TABLE IF NOT EXISTS questions (
    id INTEGER PRIMARY KEY,
    question_text TEXT,
    paper_id INTEGER,
    module_number INTEGER,
    topic TEXT,
    marks INTEGER,
    subject_code TEXT,
    subject_name TEXT,
    module_title TEXT,
    question_hash TEXT,
    question_integrity TEXT,
    state_status TEXT,
    ok_for_evaluation INTEGER DEFAULT 0,
    requires_admin_approval INTEGER DEFAULT 0,
    integrity_reason TEXT,
    report_total INTEGER DEFAULT 0,
    report_counts_json TEXT,
    updated_at TEXT
);
CREATE TABLE IF NOT EXISTS question_reports (
    question_id INTEGER PRIMARY KEY,
    total INTEGER DEFAULT 0,
    counts_json TEXT,
    updated_at TEXT
);
CREATE TABLE IF NOT EXISTS mappings (
    question_id INTEGER PRIMARY KEY,
    video_id TEXT,
    url TEXT,
    title TEXT,
    channel TEXT,
    topic TEXT,
    updated_at TEXT
);
CREATE TABLE IF NOT EXISTS videos (
    video_id TEXT PRIMARY KEY,
    url TEXT,
    title TEXT,
    channel TEXT,
    duration REAL,
    language TEXT,
    availability TEXT,
    description_excerpt TEXT,
    metadata_json TEXT,
    transcript_status TEXT,
    review_status TEXT,
    last_error TEXT,
    updated_at TEXT
);
CREATE TABLE IF NOT EXISTS media (
    video_id TEXT PRIMARY KEY,
    status TEXT,
    media_json TEXT,
    frames_json TEXT,
    error TEXT,
    analyzed_at TEXT
);
CREATE TABLE IF NOT EXISTS transcripts (
    video_id TEXT PRIMARY KEY,
    status TEXT,
    language TEXT,
    source TEXT,
    text TEXT,
    sha256 TEXT,
    word_count INTEGER,
    error TEXT,
    fetched_at TEXT
);
CREATE TABLE IF NOT EXISTS reviews (
    video_id TEXT NOT NULL,
    question_hash TEXT NOT NULL,
    review_json TEXT,
    usage_json TEXT,
    confidence TEXT,
    created_at TEXT,
    PRIMARY KEY (video_id, question_hash)
);
CREATE TABLE IF NOT EXISTS evaluations (
    video_id TEXT NOT NULL,
    question_id INTEGER NOT NULL,
    question_hash TEXT,
    decision_json TEXT,
    status TEXT,
    total_score REAL,
    confidence TEXT,
    question_integrity TEXT,
    requires_admin_approval INTEGER DEFAULT 0,
    updated_at TEXT,
    PRIMARY KEY (video_id, question_id)
);
CREATE TABLE IF NOT EXISTS review_queue (
    id TEXT PRIMARY KEY,
    question_id INTEGER,
    item_json TEXT,
    status TEXT,
    created_at TEXT,
    updated_at TEXT
);
CREATE TABLE IF NOT EXISTS guard (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    question_id INTEGER,
    video_id TEXT,
    paper_id INTEGER,
    reason TEXT,
    question_integrity TEXT,
    created_at TEXT
);
CREATE TABLE IF NOT EXISTS candidate_runs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    question_id INTEGER,
    video_id TEXT,
    decision_status TEXT,
    total_score REAL,
    details_json TEXT,
    created_at TEXT
);
CREATE INDEX IF NOT EXISTS idx_mappings_video_id ON mappings(video_id);
CREATE INDEX IF NOT EXISTS idx_evaluations_question_id ON evaluations(question_id);
CREATE INDEX IF NOT EXISTS idx_review_queue_status ON review_queue(status);
CREATE INDEX IF NOT EXISTS idx_candidate_runs_question_id ON candidate_runs(question_id);
"""

MIGRATION_COLUMNS: dict[str, list[tuple[str, str]]] = {
    "questions": [
        ("question_integrity", "TEXT"),
        ("state_status", "TEXT"),
        ("ok_for_evaluation", "INTEGER DEFAULT 0"),
        ("requires_admin_approval", "INTEGER DEFAULT 0"),
        ("integrity_reason", "TEXT"),
        ("report_total", "INTEGER DEFAULT 0"),
        ("report_counts_json", "TEXT"),
    ],
    "evaluations": [
        ("question_integrity", "TEXT"),
        ("requires_admin_approval", "INTEGER DEFAULT 0"),
    ],
    "videos": [
        ("transcript_status", "TEXT"),
        ("review_status", "TEXT"),
        ("last_error", "TEXT"),
    ],
}


class RateLimited(RuntimeError):
    """yt-dlp hit a rate-limit/bot wall; caller should persist backoff."""


class MediaUnavailable(RuntimeError):
    """Media could not be downloaded or is not accessible."""


def utc_now() -> str:
    return datetime.now(UTC).isoformat()


def log(message: str) -> None:
    print(message, file=sys.stderr, flush=True)


def init_db(conn: sqlite3.Connection) -> None:
    """Create/migrate the quality-control SQLite schema idempotently."""
    conn.executescript(_MEDIA_TABLES_SQL)
    for table, columns in MIGRATION_COLUMNS.items():
        existing = {row[1] for row in conn.execute(f"PRAGMA table_info({table})").fetchall()}
        for name, ddl in columns:
            if name not in existing:
                conn.execute(f"ALTER TABLE {table} ADD COLUMN {name} {ddl}")
    now = utc_now()
    conn.execute(
        "INSERT OR IGNORE INTO kv(key, value, updated_at) VALUES (?,?,?)",
        ("schema_version", str(SCHEMA_VERSION), now),
    )
    conn.execute(
        "INSERT OR IGNORE INTO policy(id, key, value, updated_at) VALUES (1, ?, ?, ?)",
        (POLICY_KEY, POLICY_TEXT, now),
    )
    conn.commit()


def connect_db(run_dir: str | Path) -> sqlite3.Connection:
    run_path = Path(run_dir)
    run_path.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(run_path / "quality.sqlite"), timeout=30)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA busy_timeout=30000")
    conn.execute("PRAGMA synchronous=NORMAL")
    init_db(conn)
    return conn


def load_video_cache(path: str | Path | None = None) -> dict[str, dict]:
    """Load audit/VIDEO_CACHE.jsonl latest-wins, keyed by canonical video_id."""
    cache_path = Path(path) if path is not None else VIDEO_CACHE_PATH
    cached: dict[str, dict] = {}
    try:
        if not cache_path.is_file():
            return cached
        with cache_path.open("r", encoding="utf-8") as handle:
            for line in handle:
                line = line.strip()
                if not line:
                    continue
                try:
                    record = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if not isinstance(record, dict):
                    continue
                video_id = record.get("video_id")
                if isinstance(video_id, str) and video_id:
                    cached[video_id] = record
    except OSError:
        return cached
    return cached


def load_mappings(path: str | Path | None = None) -> dict[str, dict]:
    mapping_path = Path(path) if path is not None else QTV_PATH
    try:
        data = json.loads(mapping_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}
    videos = data.get("videos") if isinstance(data, dict) and isinstance(data.get("videos"), dict) else data
    if not isinstance(videos, dict):
        return {}
    return {str(k): dict(v) for k, v in videos.items() if isinstance(v, dict)}


def load_trusted_channels(path: str | Path | None = None) -> list[str]:
    trusted_path = Path(path) if path is not None else TRUSTED_SOURCES_PATH
    try:
        data = json.loads(trusted_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return []
    if isinstance(data, dict):
        channels = data.get("channels", [])
    elif isinstance(data, list):
        channels = data
    else:
        channels = []
    return [str(ch).strip() for ch in channels if isinstance(ch, str) and ch.strip()]


def _norm_channel(value: Any) -> str:
    return re.sub(r"[^a-z0-9]+", "", str(value or "").lower())


def is_trusted_channel(channel: Any, trusted: Iterable[str]) -> bool:
    norm = _norm_channel(channel)
    if not norm:
        return False
    for candidate in trusted:
        t_norm = _norm_channel(candidate)
        if t_norm and (t_norm == norm or t_norm in norm):
            return True
    return False


def compute_question_hash(question: dict) -> str:
    payload = {
        "id": question.get("id", question.get("question_id")),
        "question_text": question.get("question_text") or "",
        "subject_code": question.get("subject_code"),
        "module_number": question.get("module_number", question.get("module")),
        "module_title": question.get("module_title"),
        "topic": question.get("topic"),
        "marks": question.get("marks"),
    }
    return hashlib.sha256(
        json.dumps(payload, sort_keys=True, ensure_ascii=False).encode("utf-8")
    ).hexdigest()


def check_question_integrity(paper_id: Any, state_dir: str | Path | None = None) -> dict[str, Any]:
    """Return integrity gate info from extraction-repair paper state."""
    base = Path(state_dir) if state_dir is not None else STATE_DIR
    result = {
        "paper_id": paper_id,
        "state_status": "missing",
        "question_integrity": "unverified",
        "ok": False,
        "ok_for_evaluation": False,
        "requires_admin_approval": True,
        "reason": "extraction repair state file is missing",
    }
    if paper_id is None:
        return result
    state_path = base / f"{paper_id}.json"
    if not state_path.is_file():
        return result
    try:
        state = json.loads(state_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        result["state_status"] = "invalid"
        result["reason"] = f"extraction repair state file unreadable: {exc}"
        return result
    status = str(state.get("status") or "unknown") if isinstance(state, dict) else "invalid"
    result["state_status"] = status
    if status == "verified":
        result.update(
            {
                "question_integrity": "verified",
                "ok": True,
                "ok_for_evaluation": True,
                "requires_admin_approval": False,
                "reason": "paper extraction state is verified",
            }
        )
    elif status == "manual_review":
        result.update(
            {
                "question_integrity": "manual_review",
                "ok": False,
                "ok_for_evaluation": True,
                "requires_admin_approval": True,
                "reason": "paper extraction is in manual_review; admin approval required",
            }
        )
    else:
        result.update(
            {
                "question_integrity": "unverified",
                "ok": False,
                "ok_for_evaluation": False,
                "requires_admin_approval": True,
                "reason": f"paper extraction state is {status or 'unknown'} (not verified)",
            }
        )
    return result


def load_questions_from_db(session_factory: Any = None) -> list[dict[str, Any]]:
    """Read question rows + subjects/modules/report counts once (read-only)."""
    try:
        if session_factory is None:
            from app.db import SessionLocal

            session_factory = SessionLocal
        from sqlalchemy import select
        from app.models import (
            ErrorReport, ExaminationPaper, Module, Question, Subject, Syllabus,
        )

        session = session_factory()
    except Exception as exc:  # pragma: no cover - depends on runtime environment
        raise RuntimeError(f"unable to connect to PostgreSQL read-only: {exc}") from exc
    try:
        module_map: dict[tuple[int, int], str] = {}
        try:
            rows = session.execute(
                select(Syllabus.subject_id, Module.number, Module.title)
                .join(Module, Module.syllabus_id == Syllabus.id)
            ).all()
            for subject_id, number, title in rows:
                module_map.setdefault((int(subject_id), int(number)), title)
        except Exception:
            module_map = {}

        report_counts: dict[int, dict[str, int]] = defaultdict(lambda: defaultdict(int))
        try:
            rows = session.execute(
                select(ErrorReport.question_id, ErrorReport.category).where(
                    ErrorReport.question_id.is_not(None),
                    ErrorReport.category.in_(REPORT_CATEGORIES),
                )
            ).all()
            for qid, category in rows:
                if qid is not None and category in REPORT_CATEGORIES:
                    report_counts[int(qid)][category] += 1
        except Exception:
            report_counts = defaultdict(lambda: defaultdict(int))

        rows = session.execute(
            select(
                Question.id,
                Question.question_text,
                Question.paper_id,
                Question.module_number,
                Question.topic,
                Question.marks,
                Question.question_hash,
                Subject.id,
                Subject.code,
                Subject.name,
            )
            .join(ExaminationPaper, ExaminationPaper.id == Question.paper_id)
            .join(Subject, Subject.id == ExaminationPaper.subject_id)
        ).all()
        questions: list[dict[str, Any]] = []
        for row in rows:
            qid = int(row[0])
            subject_id = int(row[7])
            module_number = int(row[3]) if row[3] is not None else None
            counts = {
                cat: int(report_counts.get(qid, {}).get(cat, 0))
                for cat in REPORT_CATEGORIES
            }
            question = {
                "id": qid,
                "question_id": qid,
                "question_text": row[1] or "",
                "paper_id": int(row[2]) if row[2] is not None else None,
                "module_number": module_number,
                "module": module_number,
                "topic": row[4],
                "marks": row[5],
                "db_question_hash": row[6],
                "subject_id": subject_id,
                "subject_code": row[8],
                "subject_name": row[9],
                "module_title": module_map.get((subject_id, module_number)) if module_number is not None else None,
                "report_counts": counts,
                "report_total": sum(counts.values()),
            }
            question["question_hash"] = compute_question_hash(question)
            questions.append(question)
        return questions
    finally:
        try:
            session.close()
        except Exception:
            pass


def parse_vtt(text: str) -> str:
    """Parse WebVTT into plain text, stripping tags/timestamps and rolling duplicates."""
    if not isinstance(text, str) or not text.strip():
        return ""
    normalized = text.replace("\r\n", "\n").replace("\r", "\n")
    cues: list[str] = []
    for block in re.split(r"\n\s*\n", normalized):
        if not block.strip():
            continue
        lines = [line.rstrip() for line in block.split("\n")]
        first_nonempty = next((line.strip() for line in lines if line.strip()), "")
        if first_nonempty.startswith(("WEBVTT", "NOTE", "STYLE", "REGION")):
            continue
        timing_index = next((i for i, line in enumerate(lines) if "-->" in line), None)
        if timing_index is None:
            continue
        cleaned_lines: list[str] = []
        for raw_line in lines[timing_index + 1:]:
            cleaned = re.sub(r"<[^>]*>", "", raw_line)
            cleaned = re.sub(r"\d{1,2}:\d{2}(?::\d{2})?\.\d{3}", " ", cleaned)
            cleaned = html.unescape(cleaned)
            cleaned = " ".join(cleaned.split())
            if not cleaned:
                continue
            if cleaned_lines and cleaned_lines[-1].casefold() == cleaned.casefold():
                continue
            cleaned_lines.append(cleaned)
        if not cleaned_lines:
            continue
        cue = " ".join(cleaned_lines).strip()
        if cue:
            cues.append(cue)

    output_lines: list[str] = []
    for cue in cues:
        if output_lines:
            last = output_lines[-1]
            if cue.casefold() == last.casefold():
                continue
            if cue.casefold().startswith(last.casefold() + " "):
                # Rolling auto-caption cue grew from the preceding line.
                output_lines[-1] = cue
                continue
            if last.casefold().startswith(cue.casefold() + " "):
                continue
        output_lines.append(cue)
    return " ".join(output_lines).strip()


def _caption_file_info(path: Path) -> tuple[str, str]:
    stem = path.name[:-4] if path.name.lower().endswith(".vtt") else path.name
    parts = [part for part in stem.split(".") if part]
    tokens = parts[1:] if parts and parts[0] == "caps" else parts
    source = "auto" if any(part.lower() == "auto" for part in tokens) else "manual"
    language = "unknown"
    for part in tokens:
        if part.lower() in {"auto", "vtt"}:
            continue
        if re.fullmatch(r"[A-Za-z]{2,3}(?:-[A-Za-z0-9]+)?", part):
            language = part.split("-")[0].lower()
            break
    return source, language


def parse_caption_files(dest_dir: str | Path) -> dict[str, Any] | None:
    dest = Path(dest_dir)
    files = sorted(dest.glob("*.vtt"))
    if not files:
        return None
    ranked: list[tuple[int, int, int, str, Path, str, str]] = []
    for path in files:
        source, language = _caption_file_info(path)
        ranked.append(
            (
                0 if source == "manual" else 1,
                0 if language == "en" else 1 if language == "ml" else 2,
                0,
                path.name,
                path,
                source,
                language,
            )
        )
    ranked.sort(key=lambda item: item[:4])
    for _auto_rank, _lang_rank, _x, _name, path, source, language in ranked:
        try:
            raw = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        plain = parse_vtt(raw)
        if not plain:
            continue
        word_count = len(plain.split())
        if word_count < 1:
            continue
        return {
            "text": plain,
            "language": language,
            "source": "captions",
            "caption_kind": source,
            "word_count": word_count,
            "sha256": hashlib.sha256(plain.encode("utf-8")).hexdigest(),
        }
    return None


def _yt_dlp_binary() -> str:
    found = shutil.which("yt-dlp")
    if found:
        return found
    return str(Path.home() / ".local" / "bin" / "yt-dlp")


def fetch_media(video_id: str, dest_dir: str | Path, max_height: int = 720, timeout: int = 420) -> Path:
    """Download temporary media for a public video with yt-dlp."""
    dest = Path(dest_dir)
    dest.mkdir(parents=True, exist_ok=True)
    url = f"https://www.youtube.com/watch?v={video_id}"
    height = int(max_height)
    cmd = [
        _yt_dlp_binary(),
        "--no-warnings",
        "--no-playlist",
        "--no-progress",
        "-f",
        f"bestvideo[height<={height}][ext=mp4]+bestaudio[ext=m4a]/best[height<={height}]/best",
        "--merge-output-format",
        "mp4",
        "-o",
        str(dest / "media.%(ext)s"),
        url,
    ]
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, check=False)
    except subprocess.TimeoutExpired:
        raise MediaUnavailable(f"media download timed out after {timeout}s") from None
    except OSError as exc:
        raise MediaUnavailable(f"failed to start yt-dlp: {exc}") from None
    stderr = (proc.stderr or "").strip()
    low = stderr.lower()
    if proc.returncode != 0:
        if any(pattern in low for pattern in RATE_LIMIT_PATTERNS):
            raise RateLimited(stderr[-500:] or f"yt-dlp rate limited (exit {proc.returncode})")
        if any(pattern in low for pattern in RESTRICTED_PATTERNS):
            raise MediaUnavailable(
                f"video is unavailable or access-restricted: {(stderr[-300:] or 'restricted')}"
            )
        raise MediaUnavailable(
            f"yt-dlp media download failed (exit {proc.returncode}): {stderr[-500:] or 'no stderr'}"
        )
    candidates = [
        path for path in sorted(dest.glob("media.*"))
        if path.is_file() and path.stat().st_size > 0 and not path.name.endswith((".part", ".ytdl"))
    ]
    if not candidates:
        raise MediaUnavailable("yt-dlp produced no media file")
    return candidates[0]


def fetch_captions(video_id: str, dest_dir: str | Path, timeout: int = 120) -> dict[str, Any] | None:
    """Download and parse available manual/auto captions; never fabricates text."""
    dest = Path(dest_dir)
    dest.mkdir(parents=True, exist_ok=True)
    url = f"https://www.youtube.com/watch?v={video_id}"
    cmd = [
        _yt_dlp_binary(),
        "--skip-download",
        "--write-subs",
        "--write-auto-subs",
        "--sub-langs",
        "en.*,ml.*",
        "--sub-format",
        "vtt",
        "--no-warnings",
        "--no-playlist",
        "-o",
        str(dest / "caps.%(ext)s"),
        url,
    ]
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, check=False)
    except subprocess.TimeoutExpired:
        raise RateLimited(f"caption download timed out after {timeout}s") from None
    except OSError:
        return None
    stderr = (proc.stderr or "").strip()
    low = stderr.lower()
    if proc.returncode != 0:
        parsed = parse_caption_files(dest)
        if parsed:
            return parsed
        if any(pattern in low for pattern in RATE_LIMIT_PATTERNS):
            raise RateLimited(stderr[-500:] or f"yt-dlp captions rate limited (exit {proc.returncode})")
        return None
    return parse_caption_files(dest)


def tokenize_content(text: str) -> set[str]:
    tokens = {
        token for token in re.findall(r"[a-z0-9+#-]{3,}", (text or "").lower())
        if token not in STOPWORDS
    }
    return tokens


def _stem_token(token: str) -> str:
    """Light suffix normalization so balancer/balancing/balanced overlap."""
    for suffix in ("ations", "ation", "ings", "ing", "ers", "er", "ies", "ied", "ed", "es", "s"):
        if len(token) > len(suffix) + 3 and token.endswith(suffix):
            stem = token[: -len(suffix)]
            if suffix in ("ies", "ied"):
                stem += "y"
            return stem
    return token


def lexical_overlap(question_text: str, content_text: str) -> float:
    q_tokens = {_stem_token(token) for token in tokenize_content(question_text)}
    if not q_tokens:
        return 0.0
    c_tokens = {_stem_token(token) for token in tokenize_content(content_text)}
    return len(q_tokens & c_tokens) / max(1, len(q_tokens))


def _parse_iso_duration(value: Any) -> float | None:
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return float(value)
    if not isinstance(value, str) or not value.startswith("PT"):
        return None
    match = re.fullmatch(
        r"PT(?:(?P<h>\d+(?:\.\d+)?)H)?(?:(?P<m>\d+(?:\.\d+)?)M)?(?:(?P<s>\d+(?:\.\d+)?)S)?",
        value.strip(),
    )
    if not match:
        return None
    hours = float(match.group("h") or 0)
    minutes = float(match.group("m") or 0)
    seconds = float(match.group("s") or 0)
    total = hours * 3600 + minutes * 60 + seconds
    return total if total > 0 else None


def _normalize_candidate_record(raw: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(raw, dict):
        return {}
    item = dict(raw)
    snippet = item.get("snippet") if isinstance(item.get("snippet"), dict) else {}
    content = item.get("contentDetails") if isinstance(item.get("contentDetails"), dict) else {}
    status = item.get("status") if isinstance(item.get("status"), dict) else {}
    if snippet:
        item.setdefault("title", snippet.get("title"))
        item.setdefault("channel", snippet.get("channelTitle") or snippet.get("channel"))
        item.setdefault("description", snippet.get("description"))
        language = snippet.get("defaultAudioLanguage") or snippet.get("defaultLanguage")
        if language:
            item.setdefault("language", str(language).split("-")[0].lower())
    if content and item.get("duration") is None:
        item["duration"] = _parse_iso_duration(content.get("duration"))
    if status:
        privacy = status.get("privacyStatus")
        if privacy and privacy != "public":
            item.setdefault("availability", privacy)
        elif privacy == "public":
            item.setdefault("availability", "available")
    video_id = item.get("video_id")
    if not video_id:
        raw_id = item.get("id")
        if isinstance(raw_id, dict):
            raw_id = raw_id.get("videoId")
        video_id = raw_id if isinstance(raw_id, str) else canonical_video_id(item.get("url"))
    if not video_id:
        video_id = canonical_video_id(f"https://www.youtube.com/watch?v={item.get('id')}")
    if video_id:
        item["video_id"] = video_id
    if not item.get("url") and video_id:
        item["url"] = f"https://www.youtube.com/watch?v={video_id}"
    if item.get("description") and not item.get("description_excerpt"):
        item["description_excerpt"] = " ".join(str(item["description"]).split())[:400]
    return item


def _merge_video_metadata(
    video_id: str,
    mapping_entry: dict | None = None,
    cache_record: dict | None = None,
    extra: dict | None = None,
) -> dict[str, Any]:
    mapping_entry = mapping_entry or {}
    cache_record = cache_record or {}
    extra = extra or {}
    normalized_extra = _normalize_candidate_record(extra)
    title = (
        normalized_extra.get("title")
        or mapping_entry.get("title")
        or cache_record.get("title")
    )
    channel = (
        normalized_extra.get("channel")
        or mapping_entry.get("channel")
        or cache_record.get("channel")
    )
    description = (
        normalized_extra.get("description")
        or normalized_extra.get("description_excerpt")
        or cache_record.get("description_excerpt")
    )
    duration = normalized_extra.get("duration")
    if duration is None:
        duration = cache_record.get("duration")
    language = normalized_extra.get("language")
    if language is None:
        language = mapping_entry.get("language")
    availability = (
        normalized_extra.get("availability")
        or cache_record.get("availability")
        or "available"
    )
    url = (
        normalized_extra.get("url")
        or mapping_entry.get("url")
        or f"https://www.youtube.com/watch?v={video_id}"
    )
    return {
        "video_id": video_id,
        "url": url,
        "title": title,
        "channel": channel,
        "duration": duration,
        "language": language,
        "availability": availability,
        "description_excerpt": description,
    }


def rank_replacement_candidates(
    candidates: list[dict[str, Any]], trusted_channels: list[str]
) -> list[dict[str, Any]]:
    """Rank candidates: lexical fit first, trusted/Malayalam bonuses, 180-1200s."""
    def key(item: dict[str, Any]) -> tuple:
        duration = item.get("duration")
        try:
            duration_num = float(duration) if duration is not None else -1.0
        except (TypeError, ValueError):
            duration_num = -1.0
        language = str(item.get("language") or "").lower()
        closeness = -abs(duration_num - 600.0) if duration_num > 0 else -10000.0
        return (
            round(float(item.get("lexical_overlap") or 0.0), 3),
            1 if item.get("discovery_source") == "youtube_api" else 0,
            1 if is_trusted_channel(item.get("channel"), trusted_channels) else 0,
            1 if language == "ml" else 0,
            1 if 180 <= duration_num <= 1200 else 0,
            closeness,
            str(item.get("video_id") or ""),
        )

    return sorted(candidates, key=key, reverse=True)


def _candidate_passes_metadata(
    question: dict,
    candidate: dict,
    current_video_id: str | None,
    trusted_channels: list[str],
) -> tuple[bool, dict[str, Any]]:
    video_id = candidate.get("video_id")
    duration = candidate.get("duration")
    try:
        duration_num = float(duration) if duration is not None and not isinstance(duration, bool) else None
    except (TypeError, ValueError):
        duration_num = None
    language = candidate.get("language")
    if isinstance(language, str) and language.strip():
        language_norm = language.split("-")[0].lower()
    else:
        language_norm = None
    content_text = " ".join(
        str(part) for part in (
            candidate.get("title"), candidate.get("description_excerpt") or candidate.get("description")
        ) if part
    )
    question_text = question.get("question_text") or ""
    overlap = lexical_overlap(question_text, content_text)
    details = {
        "video_id": video_id,
        "duration": duration_num,
        "language": language_norm,
        "trusted": is_trusted_channel(candidate.get("channel"), trusted_channels),
        "lexical_overlap": round(overlap, 4),
        "availability": candidate.get("availability"),
    }
    reasons: list[str] = []
    if not video_id or canonical_video_id(f"https://www.youtube.com/watch?v={video_id}") != video_id:
        reasons.append("invalid_video_id")
    if current_video_id and video_id == current_video_id:
        reasons.append("is_current_video")
    if str(candidate.get("availability") or "").lower() != "available":
        reasons.append("not_available")
    if duration_num is None or not (90.0 <= duration_num <= 3600.0):
        reasons.append("duration_out_of_range")
    if language_norm not in {None, "en", "ml"}:
        reasons.append("unsupported_language")
    if overlap < 0.25:
        reasons.append("low_lexical_overlap")
    details["passed"] = not reasons
    details["reject_reasons"] = reasons
    return (not reasons, details)


def is_recommended_candidate(decision: dict | None, transcript: dict | None) -> bool:
    if not isinstance(decision, dict) or decision.get("status") != "recommended":
        return False
    try:
        if float(decision.get("total_score") or 0) < 80.0:
            return False
    except (TypeError, ValueError):
        return False
    dimensions = decision.get("dimensions") if isinstance(decision.get("dimensions"), dict) else {}
    required_dims = {
        "academic_accuracy", "question_relevance", "explanation_quality",
        "audio_clarity", "visual_readability", "language_accessibility",
        "exam_usefulness",
    }
    if set(dimensions) != required_dims:
        return False
    if any(not isinstance(entry, dict) or entry.get("status") != "passed" for entry in dimensions.values()):
        return False
    checks = decision.get("checks") if isinstance(decision.get("checks"), dict) else {}
    if not checks or any(not isinstance(entry, dict) or entry.get("status") != "passed" for entry in checks.values()):
        return False
    if decision.get("mandatory_rejections") or decision.get("unresolved_checks"):
        return False
    if str(decision.get("confidence") or "").lower() not in {"high", "medium"}:
        return False
    if not isinstance(transcript, dict):
        return False
    text = transcript.get("text")
    if not isinstance(text, str) or not text.strip():
        return False
    try:
        if int(transcript.get("word_count") or 0) <= 0:
            return False
    except (TypeError, ValueError):
        return False
    return True


class QualityWorker:
    def __init__(
        self,
        run_dir=None,
        *,
        max_height=720,
        mappings_path=None,
        state_dir=None,
        video_cache_path=None,
        trusted_path=None,
        temp_base=None,
        daily_api_units=DEFAULT_DAILY_API_UNITS,
    ):
        self.run_dir = Path(run_dir) if run_dir is not None else DEFAULT_RUN_DIR
        self.run_dir.mkdir(parents=True, exist_ok=True)
        self.max_height = int(max_height)
        self.mappings_path = Path(mappings_path) if mappings_path is not None else QTV_PATH
        self.state_dir = Path(state_dir) if state_dir is not None else STATE_DIR
        self.video_cache_path = (
            Path(video_cache_path) if video_cache_path is not None else VIDEO_CACHE_PATH
        )
        self.trusted_path = Path(trusted_path) if trusted_path is not None else TRUSTED_SOURCES_PATH
        self.temp_base = Path(temp_base) if temp_base is not None else TEMP_BASE
        self.daily_api_units = int(daily_api_units)
        self.conn = connect_db(self.run_dir)
        self.conn.row_factory = sqlite3.Row
        self.video_cache = load_video_cache(self.video_cache_path)
        self.trusted_channels = load_trusted_channels(self.trusted_path)

    def close(self):
        try:
            self.conn.close()
        except Exception:
            pass

    # ------------------------------------------------------------------ sync
    def sync_mappings(self):
        mappings = load_mappings(self.mappings_path)
        self.video_cache = load_video_cache(self.video_cache_path)
        now = utc_now()
        count = 0
        with self.conn:
            for qid_raw, entry in mappings.items():
                try:
                    qid = int(qid_raw)
                except (TypeError, ValueError):
                    continue
                url = entry.get('url')
                video_id = canonical_video_id(url)
                self.conn.execute(
                    'INSERT INTO mappings(question_id, video_id, url, title, channel, topic, updated_at) '
                    'VALUES (?,?,?,?,?,?,?) '
                    'ON CONFLICT(question_id) DO UPDATE SET video_id=excluded.video_id, url=excluded.url, '
                    'title=excluded.title, channel=excluded.channel, topic=excluded.topic, updated_at=excluded.updated_at',
                    (qid, video_id, url, entry.get('title'), entry.get('channel'), entry.get('topic'), now),
                )
                count += 1
                if video_id:
                    meta = _merge_video_metadata(video_id, entry, self.video_cache.get(video_id), None)
                    self._upsert_video_metadata(meta, now, commit=False)
        return count

    def sync_questions(self):
        questions = load_questions_from_db()
        now = utc_now()
        count = 0
        with self.conn:
            for q in questions:
                q = dict(q)
                qid_raw = q.get('id', q.get('question_id'))
                if qid_raw is None:
                    continue
                qid = int(qid_raw)
                integrity = check_question_integrity(q.get('paper_id'), self.state_dir)
                qhash = compute_question_hash(q)
                raw_counts = q.get('report_counts')
                counts = raw_counts if isinstance(raw_counts, dict) else {}
                normalized_counts = {cat: int(counts.get(cat, 0)) for cat in REPORT_CATEGORIES}
                total = sum(normalized_counts.values())
                q['question_hash'] = qhash
