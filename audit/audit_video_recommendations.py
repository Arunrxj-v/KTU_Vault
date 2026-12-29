"""Audit all PYQs using the read-only snapshot and optionally search YouTube."""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from datetime import UTC, datetime
import hashlib
import json
import os
from dotenv import dotenv_values
from pathlib import Path
import shutil
import sqlite3
import subprocess
import time
import re
import tempfile

from deterministic_checks import load_snapshot
from youtube_data_api import YouTubeDataAPI
from recommendation_engine import (
    WEIGHTS, assess, cache_is_valid, canonical_video_id, classify_question,
    search_queries, timestamp_url,
)

ROOT = Path(__file__).resolve().parents[1]


def records(path):
    if path.exists():
        with path.open() as source:
            yield from (json.loads(line) for line in source if line.strip())


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()


class DiscoveryGroups:
    """Reuse queries for near-duplicate prompts within a curriculum context."""

    def __init__(self):
        self.postings = defaultdict(list)
        self.groups = {}

    def key(self, scope, question_id, question):
        topic = " ".join((question.get("topic") or "").casefold().split())
        cluster = question.get("semantic_cluster_id")
        if cluster or topic:
            return (*scope, "catalog", cluster or topic)
        tokens = re.findall(r"[^\W_]+", question["question_text"].casefold())
        pairs = set(zip(tokens, tokens[1:]))
        neighbors = Counter(
            peer for pair in pairs for peer in self.postings[(*scope, pair)][-24:]
        )
        for peer, shared in sorted(neighbors.items(), key=lambda item: (-item[1], item[0])):
            size = len(pairs) + len(self.groups[peer]) - shared
            if shared >= 3 and shared >= 0.72 * size:
                return (*scope, "prompt", peer)
        self.groups[question_id] = pairs
        for pair in pairs:
            self.postings[(*scope, pair)].append(question_id)
        return (*scope, "prompt", question_id)


class Search:
    def __init__(self, db, budget, api=None):
        self.db = db
        self.budget = budget
        self.api = api
        self.calls = 0
        self.error = None
        self.binary = shutil.which("yt-dlp") or str(Path.home() / ".local/bin/yt-dlp")
        db.execute("CREATE TABLE IF NOT EXISTS search (query TEXT PRIMARY KEY, result TEXT, checked REAL)")
        db.execute("CREATE TABLE IF NOT EXISTS discovery_jobs (query TEXT PRIMARY KEY, status TEXT DEFAULT 'pending', error TEXT)")
        db.execute("INSERT OR IGNORE INTO discovery_jobs SELECT query, 'done', NULL FROM search")
        db.commit()

    def lookup(self, query):
        key = "api-v3:" + query if self.api else query
        self.db.execute("INSERT OR IGNORE INTO discovery_jobs (query) VALUES (?)", (key,))
        row = self.db.execute("SELECT result, checked FROM search WHERE query=?", (key,)).fetchone()
        if row and time.time() - row[1] < 7 * 86400:
            return json.loads(row[0]), True
        completed = self.db.execute("SELECT status FROM discovery_jobs WHERE query=?", (key,)).fetchone()
        if completed[0] == "done":
            return [], True
        if self.calls >= self.budget or self.error:
            return [], False
        self.calls += 1
        self.db.commit()
        try:
            if self.api:
                videos = self.api.search(query, "ml" if "Malayalam" in query else "en")
            else:
                result = subprocess.run(
                    [self.binary, "--ignore-config", "--flat-playlist", "--dump-single-json",
                     "--retries", "0", "--extractor-retries", "0", "--socket-timeout", "7",
                     "ytsearch5:" + query], capture_output=True, text=True, timeout=20,
                )
                if result.returncode:
                    raise ValueError(result.stderr.strip()[-600:])
                videos = [{"video_id": entry.get("id"), "title": entry.get("title")}
                          for entry in json.loads(result.stdout).get("entries", []) if entry]
        except (OSError, ValueError, subprocess.TimeoutExpired) as exc:
            self.error = str(exc)
            if "budget exhausted" not in self.error and "retry window" not in self.error:
                self.db.execute("UPDATE discovery_jobs SET status='retry', error=? WHERE query=?", (self.error, key))
                self.db.commit()
            return [], False
        self.db.execute("INSERT OR REPLACE INTO search VALUES (?,?,?)",
                        (key, json.dumps(videos), time.time()))
        self.db.execute("UPDATE discovery_jobs SET status='done', error=NULL WHERE query=?", (key,))
        self.db.commit()
        time.sleep(1)
        return videos, True


class Captions:
    def __init__(self, db, binary, budget):
        self.db, self.binary, self.budget = db, binary, budget
        self.calls = 0
        self.error = None
        db.execute("CREATE TABLE IF NOT EXISTS captions (id TEXT PRIMARY KEY, result TEXT, checked REAL)")

    def lookup(self, video_id):
        row = self.db.execute("SELECT result, checked FROM captions WHERE id=?", (video_id,)).fetchone()
        if row and time.time() - row[1] < 7 * 86400:
            return json.loads(row[0])
        if self.calls >= self.budget or self.error:
            return {}
        self.calls += 1
        url = timestamp_url(video_id, None)
        try:
            with tempfile.TemporaryDirectory(prefix="ktu-captions-") as directory:
                process = subprocess.run(
                    [self.binary, "--ignore-config", "--skip-download", "--no-playlist",
                     "--write-subs", "--write-auto-subs", "--sub-langs", "en", "--sub-format", "vtt",
                     "--retries", "0", "--extractor-retries", "0", "--socket-timeout", "7",
                     "-o", str(Path(directory) / "caption.%(ext)s"), url],
                    capture_output=True, text=True, timeout=25,
                )
                if process.returncode:
                    raise ValueError(process.stderr.strip()[-600:])
                result = {}
                for path in sorted(Path(directory).glob("*.vtt")):
                    segments = parse_captions(path.read_text())
                    if segments:
                        result = {"transcript": segments, "source": url, "availability": "available",
                                  "last_checked": datetime.now(UTC).isoformat()}
                        break
        except (OSError, ValueError, subprocess.TimeoutExpired) as exc:
            self.error = str(exc)
            return {}
        self.db.execute("INSERT OR REPLACE INTO captions VALUES (?,?,?)",
                        (video_id, json.dumps(result), time.time()))
        self.db.commit()
        time.sleep(1)
        return result


def parse_captions(text):
    segments = []
    for block in re.split(r"\n\s*\n", text):
        match = re.search(r"(?m)^(?:(\d+):)?(\d+):(\d+)\.\d+ --> [^\n]+\n(.+)", block, re.S)
        if match:
            hours, minutes, seconds, content = match.groups()
            clean = " ".join(re.sub(r"<[^>]*>", "", content).split())
            if clean and (not segments or segments[-1]["text"] != clean):
                segments.append({"start_time": int(hours or 0)*3600 + int(minutes)*60 + int(seconds),
                                 "text": clean})
    return segments


def reviewed_candidate(question, candidate, review, question_hash):
    """Require a question-specific content review before proposing publication."""
    if not review or review.get("question_hash") != question_hash:
        return None
    result = assess(question, candidate)
    if result.quality == "REJECTED" or result.evidence_level != "TRANSCRIPT_VERIFIED":
        return None
    if candidate.get("availability") != "available" or not cache_is_valid(candidate):
        return None
    if not candidate.get("source") or not review.get("reason"):
        return None
    if review.get("transcript_hash") != digest(candidate.get("transcript_text") or candidate.get("transcript")):
        return None
    dimensions = review.get("dimensions", {})
    if not all(type(dimensions.get(key)) is int and 0 <= dimensions[key] <= 100 for key in WEIGHTS):
        return None
    score = round(sum(dimensions[key] * weight for key, weight in WEIGHTS.items()))
    if score < 75 or min(dimensions[key] for key in WEIGHTS) < 60:
        return None
    start = review.get("timestamp")
    timings = [*candidate.get("chapters", []),
               *(candidate["transcript"] if isinstance(candidate.get("transcript"), list) else [])]
    verified_start = start if type(start) is int and start >= 0 and any(
        isinstance(segment, dict) and segment.get("start_time") == start for segment in timings
    ) else None
    kind = classify_question(question)
    return {
        "video_id": candidate["video_id"], "title": candidate.get("title") or "YouTube lecture",
        "url": timestamp_url(candidate["video_id"], verified_start),
        "timestamp": verified_start, "score": score, "dimensions": dimensions,
        "reason": review["reason"], "evidence": result.evidence_level,
        "source": candidate["source"], "confidence": "reviewed",
        "kind": {"numerical": "Worked example", "long_answer": "Detailed lecture"}.get(
            kind, "Recommended explanation"),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-dir", type=Path, default=ROOT / "audit/video-recommendation-run")
    parser.add_argument("--evidence", type=Path)
    parser.add_argument("--reviews", type=Path)
    parser.add_argument("--search-budget", type=int, default=0)
    parser.add_argument("--caption-budget", type=int, default=0)
    parser.add_argument("--provider", choices=["api", "legacy"], default="api")
    parser.add_argument("--daily-api-units", type=int, default=500)
    args = parser.parse_args()
    started = time.monotonic()
    args.run_dir.mkdir(parents=True, exist_ok=True)
    import fcntl
    lock = (args.run_dir / "audit.lock").open("a")
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        parser.error("Another audit is already running in this directory.")
    db = sqlite3.connect(args.run_dir / "checkpoint.sqlite")
    db.execute("CREATE TABLE IF NOT EXISTS audit (id INTEGER PRIMARY KEY, fingerprint TEXT, result TEXT)")
    key = os.environ.get("YOUTUBE_API_KEY") or dotenv_values(ROOT / ".env").get("YOUTUBE_API_KEY")
    api = YouTubeDataAPI(db, key, args.daily_api_units) if args.provider == "api" else None
    search = Search(db, args.search_budget, api)
    db.execute("DELETE FROM search WHERE checked < ?", (time.time() - 7 * 86400,))
    db.commit()
    captions = Captions(db, search.binary, args.caption_budget)
    version = digest([Path(__file__).read_text(), Path(__file__).with_name("recommendation_engine.py").read_text()])
    snap = load_snapshot()
    metadata = {row["video_id"]: row for row in records(ROOT / "audit/VIDEO_CACHE.jsonl")}
    previous = {row["question_id"]: row for row in records(ROOT / "audit/VIDEO_RESULTS.jsonl")}
    evidence = {row["video_id"]: row for row in records(args.evidence)} if args.evidence else {}
    reviews = {(row["question_id"], row["video_id"]): row for row in records(args.reviews)} if args.reviews else {}
    modules = {(snap.syllabi[syllabus][0], number): title
               for _, syllabus, number, title, _ in snap.modules if syllabus in snap.syllabi}
    active_ids = sorted(set(snap.questions) | {int(key) for key in snap.qtv})
    counts = Counter()
    cluster_context = {}
    groups = DiscoveryGroups()
    backup = args.run_dir / ("legacy-" + digest(snap.qtv)[:16] + ".json")
    if not backup.exists():
        backup.write_text(json.dumps({"videos": snap.qtv}, ensure_ascii=False))
    report = args.run_dir / "report.jsonl"
    temp = report.with_suffix(".tmp")
    output = temp.open("w")
    try:
        for processed, question_id in enumerate(active_ids, 1):
            old = snap.qtv.get(str(question_id), {})
            old_id = canonical_video_id(old.get("url"))
            question = dict(snap.questions.get(question_id, {}))
            code = snap.question_code.get(question_id, "")
            sid = snap.question_subject.get(question_id)
            module = question.get("module_number")
            question["verified_answer"] = next((row[2] for row in reversed(
                snap.answers_by_question.get(question_id, [])) if row[3] == "human_verified"), "")
            question_hash = digest(question)
            pool = {old_id: old} if old_id else {}
            for video in snap.yc.get(code, {}).get("modules", {}).get(str(module), []):
                video_id = canonical_video_id(video.get("url"))
                if video_id:
                    pool.setdefault(video_id, video)
            search_complete = False
            topic = (question.get("topic") or "").strip().casefold()
            cluster_key = groups.key((sid, module, classify_question(question)), question_id, question) if code else None
            if code and cluster_key not in cluster_context:
                context = dict(question)
                context["question_text"] = question["question_text"][:100]
                if topic:
                    context["question_text"] = ""
                cluster_context[cluster_key] = search_queries(context, code, (modules.get((sid, module)) or "")[:45])
            queries = cluster_context.get(cluster_key, [])
            old_candidate = {**old, **metadata.get(old_id, {}), **evidence.get(old_id, {}), "video_id": old_id}
            incumbent = reviewed_candidate(question, old_candidate, reviews.get((question_id, old_id)), question_hash)
            if queries and not (incumbent and incumbent["score"] >= 90):
                search_complete = True
                for query in queries:
                    discovered, done = search.lookup(query[:250])
                    search_complete &= done
                    for video in discovered:
                        video_id = video.get("video_id")
                        if canonical_video_id(timestamp_url(str(video_id), None)):
                            pool.setdefault(video_id, video)
            candidates = {vid: {**video, **metadata.get(vid, {}), **(evidence.get(vid) or captions.lookup(vid)), "video_id": vid}
                          for vid, video in pool.items()}
            old_candidate = candidates.get(old_id, old_candidate)
            incumbent = reviewed_candidate(question, old_candidate, reviews.get((question_id, old_id)), question_hash)
            fingerprint = digest([question_hash, old, candidates, search_complete, queries,
                                  version,
                                  datetime.now(UTC).date().isoformat(),
                                  [reviews.get((question_id, vid)) for vid in candidates]])
            cached = db.execute("SELECT result FROM audit WHERE id=? AND fingerprint=?",
                                (question_id, fingerprint)).fetchone()
            if cached:
                row = json.loads(cached[0])
                counts["checkpoint_hits"] += 1
            else:
                eligible = [reviewed_candidate(question, candidate, reviews.get((question_id, vid)), question_hash)
                            for vid, candidate in candidates.items()]
                best = max(filter(None, eligible), key=lambda item: (item["score"], item["video_id"] == old_id),
                           default=None) if code else None
                existing = assess(question, old_candidate) if old else None
                status = ("KEEP" if best["video_id"] == old_id else "REPLACE" if old else "ADD") if best else "REVIEW"
                row = {"question_id": question_id, "question_hash": question_hash, "scheme": snap.question_scheme.get(question_id),
                       "subject": code, "module": module, "exam_type": snap.papers.get(question.get("paper_id"), (None,)*5)[4],
                       "old_url": old.get("url"), "proposed_url": best["url"] if best else None,
                       "old_reviewed_score": incumbent["score"] if incumbent else None,
                       "previous_audit_status": previous.get(question_id, {}).get("status"),
                       "old_evidence": existing.evidence_level if existing else None,
                       "old_availability": old_candidate.get("availability"),
                       "status": status, "candidate_ids": list(candidates), "queries": queries,
                       "search_complete": search_complete, "recommendation": best,
                       "content_screen": {vid: {"evidence": result.evidence_level, "reason": result.reason}
                                          for vid, candidate in candidates.items() if candidate.get("transcript") or candidate.get("transcript_text")
                                          for result in [assess(question, candidate)]},
                       "confidence": best["confidence"] if best else "insufficient",
                       "reason": best["reason"] if best else (
                           existing.reason if existing else "No reviewed replacement is available.")}
                db.execute("INSERT OR REPLACE INTO audit VALUES (?,?,?)",
                           (question_id, fingerprint, json.dumps(row, ensure_ascii=False)))
            output.write(json.dumps(row, ensure_ascii=False) + "\n")
            counts[row["status"]] += 1
            counts["mapped"] += bool(old)
            counts["known_unavailable"] += row["old_availability"] == "unavailable"
            counts["search_completed"] += row["search_complete"]
            if processed % 250 == 0:
                db.commit()
                # Keep the atomic published report current for crash recovery.
                output.flush()
                os.replace(temp, report)
                output = temp.open("a")
                summary = dict(counts, association_count=len(snap.qtv), total_rows=len(active_ids),
                               pyqs=len(snap.questions), academic_topics=snap.topics_count,
                               subjects=len(snap.subjects), schemes=len(snap.schemes),
                               branches=len(snap.branches), semesters=len(snap.semesters),
                               search_attempts=search.calls, search_error=search.error,
                               caption_calls=captions.calls, caption_error=captions.error,
                               api_requests=api.calls if api else 0,
                               configured_daily_units=args.daily_api_units,
                               discovery_groups=len(cluster_context), evidence_videos=len(evidence),
                               backup=str(backup), elapsed_seconds=round(time.monotonic()-started, 2),
                               partial=True, processed_rows=processed)
                (args.run_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    finally:
        output.close()
    db.commit()
    os.replace(temp, report)
    summary = dict(counts, association_count=len(snap.qtv), total_rows=len(active_ids),
                   pyqs=len(snap.questions), academic_topics=snap.topics_count,
                   subjects=len(snap.subjects), schemes=len(snap.schemes), branches=len(snap.branches),
                   semesters=len(snap.semesters), search_attempts=search.calls, search_error=search.error,
                   caption_calls=captions.calls, caption_error=captions.error,
                   api_requests=api.calls if api else 0,
                   configured_daily_units=args.daily_api_units, discovery_groups=len(cluster_context),
                   evidence_videos=len(evidence), backup=str(backup), elapsed_seconds=round(time.monotonic()-started, 2))
    (args.run_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
