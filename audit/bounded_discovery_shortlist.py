"""Bounded, topic-grouped YouTube discovery shortlist for one KTU subject.

This is a metadata-only discovery aid: every candidate is marked
UNVERIFIED_NEEDS_REVIEW and never becomes an automatic production replacement.
Uses a dedicated SQLite quota/cache DB and the real YouTubeDataAPI ledger.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass
from datetime import UTC, datetime
import hashlib
import json
import os
from pathlib import Path
import re
import sqlite3
import sys
import time
from zoneinfo import ZoneInfo

from dotenv import dotenv_values

ROOT = Path(__file__).resolve().parents[1]
AUDIT_DIR = ROOT / "audit"
for _path in (AUDIT_DIR, ROOT / "backend"):
    if str(_path) not in sys.path:
        sys.path.insert(0, str(_path))

from recommendation_engine import search_queries, timestamp_url  # noqa: E402
from youtube_data_api import YouTubeDataAPI  # noqa: E402

DEFAULT_RUN_DIR = AUDIT_DIR / "bounded-discovery-run"
CACHE_TTL_SECONDS = 7 * 86400
SEARCH_COST = 100  # youtube_data_api.search() search.list cost
SIMILARITY_THRESHOLD = 0.22
STATUS = "UNVERIFIED_NEEDS_REVIEW"
ALLOWED_LANGUAGES = {"en", "ml"}
STOPWORDS = {
    "about", "after", "against", "all", "also", "among", "any", "are", "brief", "briefly",
    "between", "but", "chapter", "class", "code", "course", "describe", "description",
    "details", "differentiate", "discuss", "distinguish", "does", "each", "example",
    "examples", "explain", "following", "for", "from", "give", "given", "have", "how",
    "illustrate", "into", "its", "just", "lecture", "list", "mark", "marks", "mention",
    "module", "must", "name", "notes", "number", "obtain", "other", "part", "question",
    "questions", "say", "same", "short", "should", "show", "simply", "state", "such",
    "that", "the", "their", "them", "then", "there", "these", "they", "this", "those",
    "three", "through", "two", "under", "unit", "using", "value", "video", "what",
    "when", "where", "which", "while", "who", "why", "with", "write", "would", "your",
}
TEACHING_SIGNALS = {
    "class", "classes", "course", "chapter", "demonstration", "derivation", "detailed",
    "discussion", "engineering", "example", "explained", "explanation", "ktu", "lecture",
    "lesson", "module", "notes", "problem", "session", "solved", "tutorial", "unit",
}
OFF_TOPIC_TERMS = ("music video", "full movie", "trailer", "song", "meme", "reaction video")


def _tokens(text: str) -> set[str]:
    return {token for token in re.findall(r"[a-z0-9+#-]{3,}", (text or "").lower())
            if token not in STOPWORDS}


def _ngrams(text: str) -> set[str]:
    words = list(dict.fromkeys(
        token for token in re.findall(r"[a-z0-9+#-]{3,}", (text or "").lower())
        if token not in STOPWORDS
    ))
    return set(words) | {f"{a}_{b}" for a, b in zip(words, words[1:])}


def _jaccard(first: set[str], second: set[str]) -> float:
    if not first or not second:
        return 0.0
    return len(first & second) / len(first | second)


def _clean_prompt(text: str) -> str:
    cleaned = re.sub(r"\s+", " ", re.sub(r"[^\w\s.+-]", " ", (text or "").lower())).strip()
    return cleaned[:200]


def _digest(value) -> str:
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode("utf-8")).hexdigest()


@dataclass
class QuestionGroup:
    group_id: str
    subject_code: str
    module_number: int | None
    module_title: str | None
    topic: str | None
    question_ids: list[int]
    concept: str
    query: str


def build_groups(questions: list[dict], subject_code: str,
                 module_titles: dict[int, str] | None = None,
                 similarity_threshold: float = SIMILARITY_THRESHOLD) -> list[QuestionGroup]:
    """Group PYQs by subject/module/topic scope and lexical similarity, one query per group."""
    module_titles = module_titles or {}
    scopes: dict[tuple, list[dict]] = defaultdict(list)
    for question in questions:
        if not isinstance(question, dict) or not question.get("id"):
            continue
        scope = (question.get("module_number"),
                 " ".join((question.get("topic") or "").casefold().split()),
                 question.get("semantic_cluster_id"))
        scopes[scope].append(question)

    groups: list[QuestionGroup] = []
    for (module_number, topic, cluster_id), members in scopes.items():
        clusters: list[dict] = []
        for question in sorted(members, key=lambda item: item["id"]):
            ngrams = _ngrams(question.get("question_text") or "")
            words = _tokens(question.get("question_text") or "")
            best, best_score = None, 0.0
            for cluster in clusters:
                score = _jaccard(ngrams, cluster["ngrams"])
                if score > best_score:
                    best, best_score = cluster, score
            if best is not None and best_score >= similarity_threshold:
                best["members"].append(question)
                best["ngrams"] |= ngrams
                best["word_counts"].update(words)
            else:
                clusters.append({"members": [question], "ngrams": set(ngrams),
                                 "word_counts": Counter(words)})
        for cluster in clusters:
            cluster_questions = cluster["members"]
            question_ids = sorted(int(q["id"]) for q in cluster_questions)
            document_frequency: Counter = Counter()
            for question in cluster_questions:
                document_frequency.update(_tokens(question.get("question_text") or ""))
            ranked = sorted(document_frequency,
                            key=lambda token: (-document_frequency[token], -len(token), token))
            concept = " ".join(ranked[:6])
            representative = min(cluster_questions,
                                 key=lambda q: (len(q.get("question_text") or ""), int(q["id"])))
            if not concept:
                concept = " ".join(_clean_prompt(representative.get("question_text") or "").split()[:8])
            context = {
                "topic": concept,
                "question_text": representative.get("question_text") or "",
                "question_type": representative.get("question_type"),
                "marks": representative.get("marks"),
                "has_figure": representative.get("has_figure"),
            }
            module_title = module_titles.get(module_number) if module_number is not None else None
            query = search_queries(context, subject_code, module_title or "")[0][:250]
            groups.append(QuestionGroup(
                group_id="g" + _digest([subject_code, module_number, question_ids])[:12],
                subject_code=subject_code,
                module_number=module_number,
                module_title=module_title,
                topic=topic or None,
                question_ids=question_ids,
                concept=concept,
                query=query,
            ))

    groups.sort(key=lambda group: (group.module_number is None, group.module_number or 0,
                                   -len(group.question_ids), group.group_id))
    return groups


def load_subject_questions(subject_code: str) -> tuple[list[dict], dict[int, str]]:
    """Targeted read-only PostgreSQL queries for one subject; never loads the full vault."""
    from sqlalchemy import text
    from app.db import SessionLocal

    with SessionLocal() as db:
        db.execute(text("SET TRANSACTION READ ONLY"))
        exists = db.scalar(text("SELECT 1 FROM subjects WHERE code = :code"),
                           {"code": subject_code})
        if not exists:
            raise ValueError(f"Subject {subject_code} not found in the database")
        rows = db.execute(text(
            "SELECT q.id, q.module_number, q.topic, q.semantic_cluster_id, q.question_text, "
            "q.question_type, q.marks, q.has_figure "
            "FROM questions q "
            "JOIN examination_papers p ON p.id = q.paper_id "
            "JOIN subjects s ON s.id = p.subject_id "
            "WHERE s.code = :code ORDER BY q.id"
        ), {"code": subject_code}).all()
        module_rows = db.execute(text(
            "SELECT m.number, m.title FROM modules m "
            "JOIN syllabi sy ON sy.id = m.syllabus_id "
            "JOIN subjects s ON s.id = sy.subject_id "
            "WHERE s.code = :code ORDER BY m.number"
        ), {"code": subject_code}).all()
    questions = [
        {"id": row[0], "module_number": row[1], "topic": row[2],
         "semantic_cluster_id": row[3], "question_text": row[4] or "",
         "question_type": row[5], "marks": row[6], "has_figure": bool(row[7])}
        for row in rows
    ]
    return questions, {int(number): title for number, title in module_rows if number is not None}


def load_api_key() -> str:
    return os.environ.get("YOUTUBE_API_KEY") or dotenv_values(ROOT / ".env").get("YOUTUBE_API_KEY") or ""


def make_api(db: sqlite3.Connection, key: str, budget: int) -> YouTubeDataAPI:
    return YouTubeDataAPI(db, key, budget)


def title_channel_relevant(title: str, channel: str, concept: str) -> bool:
    """Deterministic lexical screen on candidate title/channel only."""
    lower_title = (title or "").lower()
    if not lower_title.strip() or any(term in lower_title for term in OFF_TOPIC_TERMS):
        return False
    title_tokens, channel_tokens = _tokens(title), _tokens(channel)
    concept_tokens = _tokens(concept)
    if not title_tokens or not concept_tokens:
        return False
    if title_tokens & concept_tokens:
        return True
    return bool(channel_tokens & concept_tokens and title_tokens & TEACHING_SIGNALS)


def eligible_metadata(video: dict, concept: str) -> bool:
    """Defense-in-depth checks: public, India-playable, en/ml, title/channel relevance."""
    if not video or not video.get("video_id"):
        return False
    if video.get("availability", "available") != "available":
        return False
    status = video.get("status") or {}
    if status.get("privacyStatus") and status["privacyStatus"] != "public":
        return False
    snippet = video.get("snippet") or {}
    language = (video.get("language") or snippet.get("defaultAudioLanguage") or "").split("-")[0].lower()
    if language and language not in ALLOWED_LANGUAGES:
        return False
    region = (video.get("contentDetails") or {}).get("regionRestriction") or {}
    if ("allowed" in region and "IN" not in region["allowed"]) or "IN" in region.get("blocked", []):
        return False
    title = video.get("title") or snippet.get("title") or ""
    channel = video.get("channel") or snippet.get("channelTitle") or ""
    return title_channel_relevant(title, channel, concept)


def _quota_usage(db: sqlite3.Connection) -> int:
    day = datetime.now(ZoneInfo("America/Los_Angeles")).date().isoformat()
    row = db.execute("SELECT units FROM youtube_usage WHERE day=?", (day,)).fetchone()
    return int(row[0]) if row else 0


def _scrub(value: str, key: str) -> str:
    return value.replace(key, "<redacted>") if key else value


def _init_db(db: sqlite3.Connection) -> None:
    db.execute("CREATE TABLE IF NOT EXISTS discovery_queries "
               "(query TEXT PRIMARY KEY, language TEXT, result TEXT, checked REAL)")
    db.commit()


def _cached_query(db: sqlite3.Connection, query: str):
    row = db.execute("SELECT result, checked FROM discovery_queries WHERE query=?", (query,)).fetchone()
    if row and time.time() - row[1] < CACHE_TTL_SECONDS:
        return json.loads(row[0])
    return None


def _store_query(db: sqlite3.Connection, query: str, language: str, videos: list[dict]) -> None:
    db.execute("INSERT OR REPLACE INTO discovery_queries VALUES (?,?,?,?)",
               (query, language, json.dumps(videos, ensure_ascii=False), time.time()))
    db.commit()


def _write_shortlist(path: Path, rows: list[dict], groups: list[QuestionGroup]) -> None:
    with path.open("w", encoding="utf-8") as output:
        for row in rows:
            output.write(json.dumps(row, ensure_ascii=False) + "\n")
    lines = [
        "# Bounded Discovery Shortlist (metadata only)",
        "",
        "All candidates are `UNVERIFIED_NEEDS_REVIEW`. Metadata-only lexical screening is not "
        "evidence of teaching quality; no production video mapping is proposed or replaced.",
        "",
        "## Question groups",
        "",
        "| Group | Module | Questions | Targeted query |",
        "| --- | --- | --- | --- |",
    ]
    for group in groups:
        module = f"{group.module_number or '-'}: {group.module_title}" if group.module_title else str(group.module_number or "-")
        lines.append(f"| {group.group_id} | {module} | {', '.join(map(str, group.question_ids))} | "
                     f"{group.query.replace('|', chr(92) + '|')} |")
    lines.extend([
        "", "## Candidate videos", "",
        "| Group | Query | video_id | Title | Channel | Language | Availability | Status | URL |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- |",
    ])
    for row in rows:
        lines.append("| {group_id} | {query} | {video_id} | {title} | {channel} | {language} | "
                     "{availability} | {status} | {url} |".format(
                         group_id=row["group_id"], query=row["query"], video_id=row["video_id"],
                         title=str(row["title"]).replace("|", "\\|"),
                         channel=str(row["channel"] or "").replace("|", "\\|"),
                         language=row["language"] or "-", availability=row["availability"],
                         status=row["status"], url=row["url"]))
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def run(subject_code: str, max_queries: int = 20, daily_api_units: int = 3000,
        run_dir: Path | None = None, questions: list[dict] | None = None,
        module_titles: dict[int, str] | None = None, api_factory=None) -> dict:
    """Generate the bounded shortlist; `api_factory` and `questions` allow offline testing."""
    started = time.monotonic()
    run_dir = Path(run_dir) if run_dir else DEFAULT_RUN_DIR
    run_dir.mkdir(parents=True, exist_ok=True)
    db_path = run_dir / "discovery.sqlite"
    db = sqlite3.connect(db_path)
    key = load_api_key()
    api = (api_factory or make_api)(db, key, daily_api_units)
    _init_db(db)
    if questions is None:
        questions, db_modules = load_subject_questions(subject_code)
        module_titles = {**(db_modules or {}), **(module_titles or {})}

    groups = build_groups(questions, subject_code, module_titles)
    shortlist: list[dict] = []
    seen_video_ids: set[str] = set()
    executed_queries = 0
    cache_hits = 0
    api_calls_before = getattr(api, "calls", 0)
    stop_reason = "completed"
    processed_groups = 0

    try:
        for group in groups:
            if executed_queries >= max_queries:
                stop_reason = "max_queries"
                break
            if _quota_usage(db) + SEARCH_COST > daily_api_units:
                stop_reason = "quota_budget"
                break
            language = "ml" if "Malayalam" in group.query else "en"
            cached = _cached_query(db, group.query)
            if cached is not None:
                videos = cached
                cache_hits += 1
            else:
                try:
                    videos = api.search(group.query, language)
                except ValueError as exc:
                    stop_reason = "api_stopped: " + _scrub(str(exc), key)
                    break
                executed_queries += 1
                _store_query(db, group.query, language, videos)
            processed_groups += 1
            for video in videos:
                video_id = video.get("video_id")
                if not video_id or video_id in seen_video_ids:
                    continue
                if not eligible_metadata(video, group.concept):
                    continue
                seen_video_ids.add(video_id)
                shortlist.append({
                    "group_id": group.group_id,
                    "subject_code": subject_code,
                    "module_number": group.module_number,
                    "module_title": group.module_title,
                    "topic": group.topic,
                    "question_ids": group.question_ids,
                    "query": group.query,
                    "video_id": video_id,
                    "title": video.get("title"),
                    "channel": video.get("channel"),
                    "language": video.get("language"),
                    "url": timestamp_url(video_id, None),
                    "availability": video.get("availability", "available"),
                    "status": STATUS,
                })
    finally:
        db.close()

    jsonl_path = run_dir / "shortlist.jsonl"
    with jsonl_path.open("w", encoding="utf-8") as output:
        for row in shortlist:
            output.write(json.dumps(row, ensure_ascii=False) + "\n")
    _write_shortlist(run_dir / "shortlist.md", shortlist, groups)
    check_db = sqlite3.connect(db_path)
    try:
        quota_used = _quota_usage(check_db)
    finally:
        check_db.close()
    summary = {
        "subject_code": subject_code,
        "run_dir": str(run_dir),
        "db_path": str(db_path),
        "max_queries": max_queries,
        "daily_api_units": daily_api_units,
        "api_calls": max(0, getattr(api, "calls", 0) - api_calls_before),
        "executed_queries": executed_queries,
        "cache_hits": cache_hits,
        "quota_units_used": quota_used,
        "quota_units_remaining": max(0, daily_api_units - quota_used),
        "unique_candidates": len(seen_video_ids),
        "grouped_questions": sum(len(group.question_ids) for group in groups),
        "question_groups": len(groups),
        "processed_groups": processed_groups,
        "elapsed_seconds": round(time.monotonic() - started, 3),
        "stop_reason": stop_reason,
        "status": STATUS,
    }
    (run_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    return summary


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--subject-code", default="HUT300")
    parser.add_argument("--max-queries", type=int, default=20)
    parser.add_argument("--daily-api-units", type=int, default=3000)
    parser.add_argument("--run-dir", type=Path, default=DEFAULT_RUN_DIR)
    args = parser.parse_args()
    summary = run(args.subject_code, args.max_queries, args.daily_api_units, args.run_dir)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
