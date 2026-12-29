#!/usr/bin/env python3
"""Resumable video quality pipeline backed by run-dir SQLite state."""
from __future__ import annotations
import json, os, re, shutil, sqlite3, sys, tempfile, time
from datetime import UTC, datetime
from pathlib import Path
from dotenv import dotenv_values
ROOT = Path(__file__).resolve().parents[1]
for _p in (ROOT, ROOT / "backend"):
    if str(_p) not in sys.path: sys.path.insert(0, str(_p))
from audit.deepseek_quality_review import ReviewUnavailable, review_teaching  # noqa: E402
from audit.media_quality import analyze_media  # noqa: E402
from audit.video_quality import evaluate_video  # noqa: E402
from audit.video_quality_worker import (  # noqa: E402
    DEFAULT_DAILY_API_UNITS, QTV_PATH, REPORT_CATEGORIES, STATE_DIR, STOPWORDS,
    TRUSTED_SOURCES_PATH, VIDEO_CACHE_PATH, MediaUnavailable, RateLimited, YouTubeDataAPI,
    _candidate_passes_metadata, _normalize_candidate_record, canonical_video_id,
    check_question_integrity, compute_question_hash, connect_db, fetch_captions, fetch_media,
    is_recommended_candidate, lexical_overlap, load_mappings, load_questions_from_db,
    load_trusted_channels, load_video_cache, rank_replacement_candidates, search_queries,
    tokenize_content, utc_now)
DEFAULT_RUN_DIR, TEMP_BASE = ROOT / "audit" / "video-quality-run", Path("/tmp/ktu-vq")
DEFAULT_OVERLAY_PATH = ROOT / "data" / "verified-question-videos.json"
YTDLP_BACKOFF_SECONDS = 1800
GENERIC_QUERY_WORDS = {
    "mean", "means", "meaning", "brief", "short", "note", "necessary", "following",
    "explain", "describe", "discuss", "define", "state", "write", "draw", "what",
    "why", "how", "does", "with", "from", "into", "about", "their", "there", "these",
}
SKIP_EXTRACTION_STATUSES = {"processing", "in_progress", "failed", "corrupt", "corrupted"}

class QualityPipeline:
    def __init__(self, run_dir=None, *, max_height=720, mappings_path=None, state_dir=None,
                 video_cache_path=None, trusted_path=None, temp_base=None,
                 daily_api_units=DEFAULT_DAILY_API_UNITS, api_key=None, overlay_path=None,
                 extra_cache_dbs=None):
        self.run_dir = Path(run_dir) if run_dir is not None else DEFAULT_RUN_DIR; self.run_dir.mkdir(parents=True, exist_ok=True); self.max_height = int(max_height)
        self.mappings_path = Path(mappings_path) if mappings_path is not None else QTV_PATH; self.state_dir = Path(state_dir) if state_dir is not None else STATE_DIR
        self.video_cache_path = Path(video_cache_path) if video_cache_path is not None else VIDEO_CACHE_PATH
        self.trusted_path = Path(trusted_path) if trusted_path is not None else TRUSTED_SOURCES_PATH; self.temp_base = Path(temp_base) if temp_base is not None else TEMP_BASE
        if overlay_path is not None:
            self.overlay_path = Path(overlay_path)
        elif mappings_path is None:
            self.overlay_path = DEFAULT_OVERLAY_PATH
        else:
            self.overlay_path = None
        if extra_cache_dbs is not None:
            self.extra_cache_dbs = [Path(p) for p in extra_cache_dbs]
        elif run_dir is None or self.run_dir.resolve() == DEFAULT_RUN_DIR.resolve():
            self.extra_cache_dbs = [
                ROOT / "audit" / "video-recommendation-run" / "checkpoint.sqlite",
                ROOT / "audit" / "bounded-discovery-run" / "discovery.sqlite",
            ]
        else:
            self.extra_cache_dbs = []
        self.daily_api_units, self.api_key = int(daily_api_units), api_key; self.conn = connect_db(self.run_dir)
        self.conn.execute("CREATE TABLE IF NOT EXISTS fetch_state(video_id TEXT PRIMARY KEY, status TEXT, attempts INTEGER DEFAULT 0, last_error TEXT, updated_at TEXT)"); self.conn.commit()
        self.conn.execute("CREATE INDEX IF NOT EXISTS idx_mappings_video_id ON mappings(video_id)")
        self.conn.execute("CREATE INDEX IF NOT EXISTS idx_evaluations_question_id ON evaluations(question_id)")
        self.conn.commit()
        self.video_cache, self.trusted_channels = load_video_cache(self.video_cache_path), load_trusted_channels(self.trusted_path); self._discovery_errors = []
        self._discovery_stats = {}

    def close(self):
        try: self.conn.close()
        except Exception: pass

    def _c(self): self.conn.commit()

    def _set_fetch_state(self, video_id, status, error=None, increment=True):
        inc = 1 if increment else 0
        self.conn.execute("INSERT INTO fetch_state(video_id,status,attempts,last_error,updated_at) VALUES(?,?,?,?,?) ON CONFLICT(video_id) DO UPDATE SET status=excluded.status, attempts=fetch_state.attempts+?, last_error=excluded.last_error, updated_at=excluded.updated_at", (video_id, status, inc, error, utc_now(), inc)); self._c()

    def _kv_float(self, key):
        row = self.conn.execute("SELECT value FROM kv WHERE key=?", (key,)).fetchone()
        try:
            return float(row[0]) if row and row[0] else 0.0
        except (TypeError, ValueError):
            return 0.0

    def _ytdlp_backoff_until(self):
        return self._kv_float("yt_dlp_backoff_until")

    def _ytdlp_media_backoff_until(self):
        return self._kv_float("yt_dlp_media_backoff_until")

    def _ensure_backoff_clear(self, key, label):
        until = self._kv_float(key)
        if until > time.time():
            when = datetime.fromtimestamp(until, UTC).isoformat()
            raise RateLimited(f"yt-dlp persisted backoff active until {when} ({label})")

    def _ensure_ytdlp_available(self):
        self._ensure_backoff_clear("yt_dlp_backoff_until", "captions")

    def _ensure_media_available(self):
        self._ensure_backoff_clear("yt_dlp_media_backoff_until", "media")

    def _mark_ytdlp_rate_limited(self, error, scope="caption"):
        until = time.time() + YTDLP_BACKOFF_SECONDS
        self.conn.execute(
            "INSERT OR REPLACE INTO kv(key,value,updated_at) VALUES('yt_dlp_backoff_until',?,?)",
            (str(until), utc_now()),
        )
        if scope == "media":
            self.conn.execute(
                "INSERT OR REPLACE INTO kv(key,value,updated_at) VALUES('yt_dlp_media_backoff_until',?,?)",
                (str(until), utc_now()),
            )
        self.conn.execute(
            "INSERT OR REPLACE INTO kv(key,value,updated_at) VALUES('yt_dlp_last_rate_limit',?,?)",
            (json.dumps({"at": utc_now(), "until": until, "scope": scope, "error": str(error)[:500]}), utc_now()),
        )
        self._c()

    def _upsert_video_meta(self, video_id, mapping=None, extra=None, now=None):
        mapping, extra, cache = mapping or {}, extra or {}, self.video_cache.get(video_id, {}); now = now or utc_now()
        url = extra.get("url") or mapping.get("url") or cache.get("url") or f"https://www.youtube.com/watch?v={video_id}"
        title = extra.get("title") or mapping.get("title") or cache.get("title"); channel = extra.get("channel") or mapping.get("channel") or cache.get("channel")
        duration = extra.get("duration") if extra.get("duration") is not None else cache.get("duration")
        language = extra.get("language") or mapping.get("language") or cache.get("language"); avail = extra.get("availability") or cache.get("availability") or "available"
        desc = extra.get("description_excerpt") or extra.get("description") or cache.get("description_excerpt")
        meta = dict(cache); meta.update({k: v for k, v in extra.items() if v is not None})
        if mapping.get("topic") is not None: meta["topic"] = mapping.get("topic")
        self.conn.execute("INSERT INTO videos(video_id,url,title,channel,duration,language,availability,description_excerpt,metadata_json,updated_at) VALUES(?,?,?,?,?,?,?,?,?,?) ON CONFLICT(video_id) DO UPDATE SET url=COALESCE(excluded.url,videos.url),title=COALESCE(excluded.title,videos.title),channel=COALESCE(excluded.channel,videos.channel),duration=COALESCE(excluded.duration,videos.duration),language=COALESCE(excluded.language,videos.language),availability=COALESCE(excluded.availability,videos.availability),description_excerpt=COALESCE(excluded.description_excerpt,videos.description_excerpt),metadata_json=excluded.metadata_json,updated_at=excluded.updated_at", (video_id, url, title, channel, duration, language, avail, desc, json.dumps(meta, ensure_ascii=False, default=str), now))

    def _touch_video(self, video_id, transcript_status=None, review_status=None, last_error=None):
        fields, params = [], []
        if transcript_status is not None: fields.append("transcript_status=?"); params.append(transcript_status)
        if review_status is not None: fields.append("review_status=?"); params.append(review_status)
        if last_error is not None: fields.append("last_error=?"); params.append(str(last_error)[:1000])
        fields.append("updated_at=?"); params.extend([utc_now(), video_id])
        self.conn.execute(f"UPDATE videos SET {', '.join(fields)} WHERE video_id=?", params); self._c()

    def _load_media(self, video_id):
        row = self.conn.execute("SELECT media_json FROM media WHERE video_id=?", (video_id,)).fetchone()
        try: value = json.loads(row[0]) if row and row[0] else None
        except (ValueError, TypeError): return None
        return value if isinstance(value, dict) else None

    def _load_transcript(self, video_id):
        row = self.conn.execute("SELECT * FROM transcripts WHERE video_id=?", (video_id,)).fetchone()
        if not row or not row["text"]: return None
        return {"text": row["text"], "language": row["language"], "source": row["source"], "caption_kind": row["source"], "word_count": row["word_count"] or len(row["text"].split()), "sha256": row["sha256"], "status": row["status"]}

    def _load_review(self, video_id, question_hash):
        row = self.conn.execute("SELECT review_json FROM reviews WHERE video_id=? AND question_hash=?", (video_id, question_hash)).fetchone()
        try: value = json.loads(row[0]) if row and row[0] else None
        except (ValueError, TypeError): return None
        return value if isinstance(value, dict) else None

    def _store_media(self, video_id, media, status=None, error=None):
        if status is None: status = "analyzed" if media else "failed"
        visual = media.get("visual") if isinstance(media, dict) and isinstance(media.get("visual"), dict) else {}; frames = visual.get("evidence_frames") or []
        self.conn.execute("INSERT INTO media(video_id,status,media_json,frames_json,error,analyzed_at) VALUES(?,?,?,?,?,?) ON CONFLICT(video_id) DO UPDATE SET status=excluded.status,media_json=excluded.media_json,frames_json=excluded.frames_json,error=excluded.error,analyzed_at=excluded.analyzed_at", (video_id, status, json.dumps(media, ensure_ascii=False, default=str) if media is not None else None, json.dumps(frames, ensure_ascii=False, default=str), error, utc_now())); self._c()

    def _store_transcript(self, video_id, transcript, error=None):
        if isinstance(transcript, dict) and transcript.get("text"):
            text = str(transcript["text"]); status = "available"
            row = (video_id, status, transcript.get("language"), transcript.get("source") or transcript.get("caption_kind"), text, transcript.get("sha256"), int(transcript.get("word_count") or len(text.split())), error, utc_now())
        else:
            status = "failed" if error else "absent"; row = (video_id, status, None, None, None, None, 0, error, utc_now())
        self.conn.execute("INSERT INTO transcripts(video_id,status,language,source,text,sha256,word_count,error,fetched_at) VALUES(?,?,?,?,?,?,?,?,?) ON CONFLICT(video_id) DO UPDATE SET status=excluded.status,language=excluded.language,source=excluded.source,text=excluded.text,sha256=excluded.sha256,word_count=excluded.word_count,error=excluded.error,fetched_at=excluded.fetched_at", row)
        self._c(); return status

    def _store_review(self, video_id, question_hash, review, usage):
        self.conn.execute("INSERT INTO reviews(video_id,question_hash,review_json,usage_json,confidence,created_at) VALUES(?,?,?,?,?,?) ON CONFLICT(video_id,question_hash) DO UPDATE SET review_json=excluded.review_json,usage_json=excluded.usage_json,confidence=excluded.confidence,created_at=excluded.created_at", (video_id, question_hash, json.dumps(review, ensure_ascii=False, default=str) if review is not None else None, json.dumps(usage or {}, ensure_ascii=False, default=str), review.get("confidence") if isinstance(review, dict) else None, utc_now())); self._c()

    def _store_eval(self, video_id, question, decision):
        qid = int(question.get("id", question.get("question_id"))); qrow = self._get_question(qid) or {}
        qhash = question.get("question_hash") or qrow.get("question_hash") or compute_question_hash(question)
        integrity = question.get("question_integrity") or qrow.get("question_integrity") or "unverified"
        requires = bool(question.get("requires_admin_approval", qrow.get("requires_admin_approval", 0))); decision = decision if isinstance(decision, dict) else {}
        self.conn.execute("INSERT INTO evaluations(video_id,question_id,question_hash,decision_json,status,total_score,confidence,question_integrity,requires_admin_approval,updated_at) VALUES(?,?,?,?,?,?,?,?,?,?) ON CONFLICT(video_id,question_id) DO UPDATE SET question_hash=excluded.question_hash,decision_json=excluded.decision_json,status=excluded.status,total_score=excluded.total_score,confidence=excluded.confidence,question_integrity=excluded.question_integrity,requires_admin_approval=excluded.requires_admin_approval,updated_at=excluded.updated_at", (video_id, qid, qhash, json.dumps(decision, ensure_ascii=False, default=str), decision.get("status"), decision.get("total_score"), decision.get("confidence"), integrity, int(requires), utc_now())); self._c()

    def _copy_frames(self, video_id, media):
        visual = media.get("visual") if isinstance(media.get("visual"), dict) else {}; srcs = [Path(p) for p in (visual.get("evidence_frames") or [])]
        dest_dir, abs_paths, rel_paths = self.run_dir / "evidence" / str(video_id), [], []
        if srcs: dest_dir.mkdir(parents=True, exist_ok=True)
        for i, src in enumerate(srcs[:4]):
            if not src.is_file(): continue
            dest = dest_dir / f"frame_{i:02d}.jpg"; shutil.copy2(src, dest); abs_paths.append(str(dest)); rel_paths.append(str(dest.relative_to(self.run_dir)))
        if srcs:
            if len(srcs) > len(rel_paths): visual["source_evidence_frames"] = [str(p) for p in srcs]
            visual["evidence_frames"] = rel_paths
        return abs_paths, rel_paths

    def _record_guard(self, question, reason):
        qid = int(question.get("id", question.get("question_id")) or 0)
        self.conn.execute(
            "INSERT INTO guard(question_id,video_id,paper_id,reason,question_integrity,created_at) "
            "VALUES(?,?,?,?,?,?)",
            (qid, question.get("video_id"), question.get("paper_id"), reason,
             question.get("question_integrity"), utc_now()),
        ); self._c()

    def _skip_reason(self, question):
        status = str(question.get("state_status") or "").lower()
        integrity = str(question.get("question_integrity") or "").lower()
        if status in SKIP_EXTRACTION_STATUSES or integrity in {"corrupt", "corrupted"}:
            return f"paper extraction state is {status or integrity or 'unknown'} (mid-repair/corrupted); skipped"
        return None

    def _overlay_verified_mappings(self):
        path = getattr(self, "overlay_path", None)
        if path is None:
            return {}
        try:
            raw = json.loads(Path(path).read_text(encoding="utf-8"))
        except (OSError, ValueError, TypeError):
            return {}
        videos = raw.get("videos") if isinstance(raw, dict) else None
        if not isinstance(videos, dict):
            return {}
        result = {}
        for qid_raw, entry in videos.items():
            if not isinstance(entry, dict) or entry.get("status") != "verified":
                continue
            video = entry.get("video") if isinstance(entry.get("video"), dict) else {}
            url = video.get("url")
            if not isinstance(url, str) or not canonical_video_id(url):
                continue
            try:
                qid = int(qid_raw)
            except (TypeError, ValueError):
                continue
            result[qid] = {
                "url": url, "title": video.get("title"), "channel": video.get("channel"),
                "topic": video.get("topic"), "source": "verified_overlay",
            }
        return result

    def sync(self, questions=None):
        mappings = load_mappings(self.mappings_path); self.video_cache = load_video_cache(self.video_cache_path); self.trusted_channels = load_trusted_channels(self.trusted_path)
        for qid, entry in self._overlay_verified_mappings().items():
            previous = mappings.get(str(qid)) if isinstance(mappings.get(str(qid)), dict) else {}
            if not entry.get("topic") and previous.get("topic"):
                entry["topic"] = previous.get("topic")
            mappings[str(qid)] = entry
        now, mcount = utc_now(), 0
        for qid_raw, entry in mappings.items():
            try: qid = int(qid_raw)
            except (TypeError, ValueError): continue
            if not isinstance(entry, dict): continue
            url, title, channel, topic = entry.get("url"), entry.get("title"), entry.get("channel"), entry.get("topic"); vid = canonical_video_id(url)
            self.conn.execute("INSERT INTO mappings(question_id,video_id,url,title,channel,topic,updated_at) VALUES(?,?,?,?,?,?,?) ON CONFLICT(question_id) DO UPDATE SET video_id=excluded.video_id,url=excluded.url,title=excluded.title,channel=excluded.channel,topic=excluded.topic,updated_at=excluded.updated_at", (qid, vid, url, title, channel, topic, now))
            if vid: self._upsert_video_meta(vid, mapping=entry, now=now)
            mcount += 1
        if questions is None: questions = load_questions_from_db()
        qcount = 0
        for raw in questions or []:
            q = dict(raw or {}); qid_raw = q.get("id", q.get("question_id"))
            if qid_raw is None: continue
            qid = int(qid_raw); integ = check_question_integrity(q.get("paper_id"), self.state_dir); qhash = q.get("question_hash") or compute_question_hash(q)
            rc = q.get("report_counts") if isinstance(q.get("report_counts"), dict) else {}; counts = {cat: int(rc.get(cat, 0) or 0) for cat in REPORT_CATEGORIES}; total = sum(counts.values())
            if total == 0 and q.get("report_total") is not None:
                try: total = int(q.get("report_total") or 0)
                except (TypeError, ValueError): total = 0
            cjson = json.dumps(counts, ensure_ascii=False, sort_keys=True)
            self.conn.execute("INSERT INTO questions(id,question_text,paper_id,module_number,topic,marks,subject_code,subject_name,module_title,question_hash,question_integrity,state_status,ok_for_evaluation,requires_admin_approval,integrity_reason,report_total,report_counts_json,updated_at) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?) ON CONFLICT(id) DO UPDATE SET question_text=excluded.question_text,paper_id=excluded.paper_id,module_number=excluded.module_number,topic=excluded.topic,marks=excluded.marks,subject_code=excluded.subject_code,subject_name=excluded.subject_name,module_title=excluded.module_title,question_hash=excluded.question_hash,question_integrity=excluded.question_integrity,state_status=excluded.state_status,ok_for_evaluation=excluded.ok_for_evaluation,requires_admin_approval=excluded.requires_admin_approval,integrity_reason=excluded.integrity_reason,report_total=excluded.report_total,report_counts_json=excluded.report_counts_json,updated_at=excluded.updated_at", (qid, q.get("question_text"), q.get("paper_id"), q.get("module_number", q.get("module")), q.get("topic"), q.get("marks"), q.get("subject_code"), q.get("subject_name"), q.get("module_title"), qhash, integ.get("question_integrity"), integ.get("state_status"), int(bool(integ.get("ok_for_evaluation"))), int(bool(integ.get("requires_admin_approval"))), integ.get("reason"), total, cjson, now))
            self.conn.execute("INSERT INTO question_reports(question_id,total,counts_json,updated_at) VALUES(?,?,?,?) ON CONFLICT(question_id) DO UPDATE SET total=excluded.total,counts_json=excluded.counts_json,updated_at=excluded.updated_at", (qid, total, cjson, now))
            qcount += 1
        self._c(); return {"mappings": mcount, "questions": qcount}

    def _get_question(self, qid):
        row = self.conn.execute("SELECT * FROM questions WHERE id=?", (int(qid),)).fetchone()
        if not row: return None
        data = dict(row)
        try: data["report_counts"] = json.loads(data.get("report_counts_json") or "{}")
        except (ValueError, TypeError): data["report_counts"] = {}
        return data

    def _get_mapping(self, qid):
        row = self.conn.execute("SELECT * FROM mappings WHERE question_id=?", (int(qid),)).fetchone(); return dict(row) if row else None

    def _video_record(self, video_id, mapping=None):
        cache, mapping = self.video_cache.get(video_id, {}), mapping or {}; row = self.conn.execute("SELECT * FROM videos WHERE video_id=?", (video_id,)).fetchone(); db = dict(row) if row else {}
        duration = db.get("duration")
        if duration is None: duration = cache.get("duration")
        return {"video_id": video_id, "url": mapping.get("url") or db.get("url") or cache.get("url") or f"https://www.youtube.com/watch?v={video_id}", "title": mapping.get("title") or db.get("title") or cache.get("title"), "channel": mapping.get("channel") or db.get("channel") or cache.get("channel"), "duration": duration, "language": db.get("language") or mapping.get("language") or cache.get("language"), "availability": db.get("availability") or cache.get("availability") or "available"}
    def analyze_video(self, video_id, question, *, media_file=None, skip_review=False,
                      reuse_review=True, deterministic_gate=False):
        question = dict(question or {}); qid = question.get("id", question.get("question_id")); mapping = self._get_mapping(qid) if qid is not None else None
        vrec = self._video_record(video_id, mapping); qhash = question.get("question_hash") or compute_question_hash(question); self._upsert_video_meta(video_id, mapping, {}, utc_now()); self._c()
        mrow = self.conn.execute("SELECT status, media_json FROM media WHERE video_id=?", (video_id,)).fetchone(); cached_media = None
        if mrow and mrow["status"] == "analyzed" and mrow["media_json"]:
            try:
                parsed = json.loads(mrow["media_json"]); cached_media = parsed if isinstance(parsed, dict) else None
            except (ValueError, TypeError): cached_media = None
        cached_review = self._load_review(video_id, qhash) if reuse_review else None
        media, media_status = cached_media, "analyzed" if cached_media is not None else "missing"; transcript = self._load_transcript(video_id) if cached_media is not None else None
        transcript_status, review, review_status, review_error, new_review, fetched = "missing", None, "pending", None, False, False
        if cached_media is not None:
            trow = self.conn.execute("SELECT status FROM transcripts WHERE video_id=?", (video_id,)).fetchone(); transcript_status = trow["status"] if trow else ("available" if transcript else "absent")
        else:
            cached_transcript = self._load_transcript(video_id)
            if cached_transcript is not None:
                transcript = cached_transcript
                transcript_status = "available"
            else:
                self._ensure_ytdlp_available()
            fetched = True; base = self.temp_base / str(video_id); base.mkdir(parents=True, exist_ok=True); work = Path(tempfile.mkdtemp(prefix="run-", dir=str(base))); media_error = None
            try:
                if transcript is None:
                    try: transcript = fetch_captions(video_id, work)
                    except RateLimited as exc:
                        transcript_status = self._store_transcript(video_id, None, str(exc))
                        self._mark_ytdlp_rate_limited(str(exc), scope="caption")
                        raise
                    transcript_status = self._store_transcript(video_id, transcript, None if transcript else "captions unavailable")
                try:
                    try:
                        self._ensure_media_available()
                    except RateLimited:
                        self._set_fetch_state(video_id, "rate_limited", "media backoff active")
                        raise
                    mpath = Path(media_file) if media_file is not None else Path(fetch_media(video_id, work, max_height=self.max_height)); media = analyze_media(mpath, sample_count=12, max_height=self.max_height)
                    self._copy_frames(video_id, media); media_status = self._store_media(video_id, media, "analyzed")
                except RateLimited as exc:
                    self._store_media(video_id, None, "failed", "rate limited")
                    self._mark_ytdlp_rate_limited(str(exc), scope="media")
                    raise
                except MediaUnavailable as exc: media, media_error, media_status = None, str(exc), "unavailable"; self._store_media(video_id, None, "unavailable", media_error)
            except RateLimited as exc:
                self._set_fetch_state(video_id, "rate_limited", str(exc))
                raise
            except Exception as exc: self._set_fetch_state(video_id, "error", str(exc)); raise
            finally:
                shutil.rmtree(work, ignore_errors=True)
                try: base.rmdir()
                except OSError: pass
            self._set_fetch_state(video_id, "ok" if media is not None else "unavailable", media_error)
        if review is None and not skip_review and reuse_review and cached_review is not None: review = cached_review
        gate_reason = None
        if deterministic_gate:
            # Only skip the model call when there is no evidence to review at all.
            # A deterministic audio/visual failure still gets a vision review so
            # per-question relevance and teaching quality stay recorded.
            if media is None:
                gate_reason = "media_unavailable"
            elif not (isinstance(transcript, dict) and str(transcript.get("text") or "").strip()):
                gate_reason = "transcript_unavailable"
        if skip_review: review, review_status = None, "skipped"
        elif review is not None: review_status = "available"
        elif gate_reason is not None:
            review, review_status = None, "skipped_" + gate_reason
        else:
            new_review = True; frame_files = []
            if isinstance(media, dict):
                visual = media.get("visual") if isinstance(media.get("visual"), dict) else {}
                for p in visual.get("evidence_frames") or []:
                    pp = Path(str(p)); frame_files.append(str(pp if pp.is_absolute() else self.run_dir / pp))
            transcript_text = transcript.get("text") if isinstance(transcript, dict) else None
            if media is None and not transcript_text:
                review, review_status = None, "skipped_unavailable"
            else:
                try:
                    result = review_teaching(question, vrec, media or {}, transcript_text, frame_files[:8], run_dir=self.run_dir)
                    if isinstance(result, dict) and isinstance(result.get("review"), dict): review = result["review"]; self._store_review(video_id, qhash, review, result.get("usage") or {}); review_status = "available"
                    else: raise ReviewUnavailable("review_teaching returned no review object")
                except ReviewUnavailable as exc: review, review_status, review_error = None, "failed", str(exc)
        self._touch_video(video_id, transcript_status, review_status, review_error)
        qid_int = int(qid) if qid is not None else None; decision = None
        if not fetched and not new_review and qid_int is not None:
            erow = self.conn.execute("SELECT decision_json FROM evaluations WHERE video_id=? AND question_id=?", (video_id, qid_int)).fetchone()
            if erow and erow["decision_json"]:
                try:
                    parsed = json.loads(erow["decision_json"]); decision = parsed if isinstance(parsed, dict) else None
                except (ValueError, TypeError): decision = None
        if decision is None: decision = evaluate_video(question, vrec, media, transcript, review); self._store_eval(video_id, question, decision)
        return {"video_id": video_id, "question_id": qid, "status": decision.get("status") if isinstance(decision, dict) else None, "total_score": decision.get("total_score") if isinstance(decision, dict) else None, "media_status": media_status, "transcript_status": transcript_status, "review_status": review_status, "decision": decision}

    def analyze_mapping(self, question_id, **kwargs):
        question, mapping = self._get_question(question_id), self._get_mapping(question_id)
        if not question or not mapping or not mapping.get("video_id"): raise ValueError(f"mapping/question not found for question {question_id}")
        return self.analyze_video(mapping["video_id"], question, **kwargs)

    def _api_key_value(self):
        if self.api_key: return self.api_key
        if os.environ.get("YOUTUBE_API_KEY"): return os.environ["YOUTUBE_API_KEY"]
        try: return dotenv_values(ROOT / ".env").get("YOUTUBE_API_KEY") or ""
        except Exception: return ""

    def _query_keywords(self, question, limit=7):
        text = question.get("question_text") or ""
        words, seen = [], set()
        for token in re.findall(r"[a-z0-9+#-]{2,}", text.lower()):
            if token in STOPWORDS or token in GENERIC_QUERY_WORDS or token in seen:
                continue
            seen.add(token); words.append(token)
            if len(words) >= limit:
                break
        return words

    def _select_queries(self, question, max_queries):
        try:
            n = max(2, int(max_queries))
        except (TypeError, ValueError):
            n = 2
        subject_code = (question.get("subject_code") or "").strip()
        subject_name = (question.get("subject_name") or "").strip()
        module_title = (question.get("module_title") or "").strip()
        keywords = self._query_keywords(question)
        concept = " ".join(keywords) or (question.get("topic") or question.get("question_text") or "lecture").strip()
        # Topic phrase from the existing engine is a strong clean query too.
        full = search_queries(question, subject_code, module_title)
        clean_topic = full[0] if full else concept
        en_candidates = [
            f"{concept} lecture",
            f"{concept} {subject_code} KTU lecture" if subject_code else f"{concept} KTU lecture",
            clean_topic,
        ]
        if subject_name and subject_name.lower() not in concept.lower():
            en_candidates.append(f"{concept} {subject_name} lecture")
        if "distributed" in keywords and any(t.startswith("balanc") for t in keywords):
            en_candidates.insert(1, "load balancing distributed systems lecture")
        en_candidates.extend(q for q in full if "malayalam" not in q.lower())
        ml_candidates = [
            f"{concept} Malayalam lecture",
            f"{concept} {subject_code} Malayalam class" if subject_code else f"{concept} KTU Malayalam class",
        ]
        ml_candidates.extend(q for q in full if "malayalam" in q.lower())
        en = list(dict.fromkeys(en_candidates))
        ml = list(dict.fromkeys(ml_candidates))
        if n == 2:
            return [en[0], ml[0]]
        result = en[: max(1, n - 1)] + ml[:1]
        for query in en[max(1, n - 1):] + ml[1:]:
            if len(result) >= n:
                break
            result.append(query)
        while len(result) < n:
            suffix = f"lecture {len(result) + 1}"
            result.append(f"{concept} {suffix}")
        return result[:n]

    def _local_cache_candidates(self):
        """Yield normalized metadata records from local caches (no API cost)."""
        seen = set()
        def emit(video_id, record):
            if not isinstance(video_id, str) or not video_id or video_id in seen:
                return None
            seen.add(video_id)
            item = dict(record or {}); item["video_id"] = video_id
            item.setdefault("url", f"https://www.youtube.com/watch?v={video_id}")
            item.setdefault("availability", "available")
            return item
        for vid, record in self.video_cache.items():
            if not isinstance(record, dict):
                continue
            item = emit(vid, record)
            if item:
                yield item
        try:
            rows = self.conn.execute(
                "SELECT video_id,url,title,channel,duration,language,availability,"
                "description_excerpt,metadata_json FROM videos"
            ).fetchall()
        except sqlite3.Error:
            rows = []
        for row in rows:
            record = {
                "url": row["url"], "title": row["title"], "channel": row["channel"],
                "duration": row["duration"], "language": row["language"],
                "availability": row["availability"],
                "description_excerpt": row["description_excerpt"],
            }
            if any(record.get(key) is None for key in ("title", "duration", "description_excerpt")):
                try:
                    parsed = json.loads(row["metadata_json"] or "{}")
                except (ValueError, TypeError):
                    parsed = {}
                if isinstance(parsed, dict):
                    for key in ("title", "channel", "duration", "language", "description_excerpt"):
                        if record.get(key) is None and parsed.get(key) is not None:
                            record[key] = parsed.get(key)
            item = emit(row["video_id"], record)
            if item:
                yield item
        for db_path in getattr(self, "extra_cache_dbs", []):
            try:
                if not Path(db_path).is_file():
                    continue
                uri = f"file:{Path(db_path)}?mode=ro"
                other = sqlite3.connect(uri, uri=True, timeout=5)
                try:
                    tables = {r[0] for r in other.execute("SELECT name FROM sqlite_master WHERE type='table'")}
                    if "youtube_metadata" not in tables:
                        continue
                    rows = other.execute("SELECT id,data FROM youtube_metadata").fetchall()
                finally:
                    other.close()
            except sqlite3.Error:
                continue
            for vid, raw in rows:
                try:
                    data = json.loads(raw) if isinstance(raw, str) else raw
                except (TypeError, ValueError):
                    continue
                if not isinstance(data, dict):
                    continue
                item = _normalize_candidate_record(data)
                item["video_id"] = item.get("video_id") or vid
                item.setdefault("availability", "available")
                normalized = emit(str(item.get("video_id")), item)
                if normalized:
                    yield normalized

    def _save_queue(self, item):
        now = utc_now()
        self.conn.execute("INSERT INTO review_queue(id,question_id,item_json,status,created_at,updated_at) VALUES(?,?,?,?,?,?) ON CONFLICT(id) DO UPDATE SET question_id=excluded.question_id,item_json=excluded.item_json,status=excluded.status,updated_at=excluded.updated_at", (item["id"], item.get("question_id"), json.dumps(item, ensure_ascii=False, default=str), item.get("status"), item.get("created_at") or now, now)); self._c()
        path, items = self.run_dir / "review_queue.json", {}
        try:
            if path.is_file():
                raw = json.loads(path.read_text(encoding="utf-8")); old = raw.get("items") if isinstance(raw, dict) else raw
                if isinstance(old, list):
                    for it in old:
                        if isinstance(it, dict) and it.get("id"): items[it["id"]] = it
        except (OSError, ValueError, TypeError): pass
        items[item["id"]] = item; ordered = list(items.values()); ordered.sort(key=lambda it: str(it.get("created_at") or ""), reverse=True); ordered.sort(key=lambda it: 0 if it.get("status") == "pending" else 1)
        path.write_text(json.dumps({"generated_at": utc_now(), "items": ordered}, indent=2, ensure_ascii=False, default=str) + "\n", encoding="utf-8")

    def _discovery_metadata_map(self):
        if getattr(self, "_discovery_metadata_cache", None) is not None:
            return self._discovery_metadata_cache
        result = {}
        db_path = self.run_dir / "discovery.sqlite"
        if db_path.is_file():
            try:
                with sqlite3.connect(f"file:{db_path}?mode=ro", uri=True, timeout=5) as db:
                    rows = db.execute("SELECT id,data FROM youtube_metadata").fetchall()
                for vid, raw in rows:
                    try:
                        data = json.loads(raw) if isinstance(raw, str) else raw
                    except (TypeError, ValueError):
                        continue
                    if isinstance(data, dict):
                        normalized = _normalize_candidate_record(data)
                        normalized["video_id"] = normalized.get("video_id") or vid
                        result[str(vid)] = normalized
            except sqlite3.Error:
                pass
        self._discovery_metadata_cache = result
        return result

    def _discovery_metadata(self, video_id):
        """Best-effort cached YouTube metadata lookup from the discovery DB."""
        return self._discovery_metadata_map().get(str(video_id))

    def _enrich_candidate(self, raw, current_vid):
        if not isinstance(raw, dict):
            return None, None
        vid = raw.get("video_id") or canonical_video_id(raw.get("url"))
        if not vid or canonical_video_id(f"https://www.youtube.com/watch?v={vid}") != vid:
            return None, None
        if vid == current_vid:
            return vid, None
        cand = _normalize_candidate_record(raw)
        cand["video_id"] = vid
        cache = self.video_cache.get(vid, {})
        cached_meta = None
        if any(cand.get(k) is None for k in ("title", "channel", "duration", "language", "description_excerpt")):
            cached_meta = self._discovery_metadata(vid) or {}
        for key in ("title", "channel", "language", "duration", "description_excerpt"):
            if cand.get(key) is None:
                cand[key] = cache.get(key) if cache.get(key) is not None else cached_meta.get(key)
        if not cand.get("description_excerpt") and isinstance(cand.get("description"), str):
            cand["description_excerpt"] = cand["description"][:400]
        if not cand.get("url"):
            cand["url"] = f"https://www.youtube.com/watch?v={vid}"
        if not cand.get("availability"):
            cand["availability"] = cache.get("availability") or cached_meta.get("availability") or "available"
        return vid, cand

    def _discover_candidates(self, question, queries, current_vid, max_candidates, use_api=True,
                             prefer_transcripts=False):
        errors, stats = [], {
            "queries": list(queries), "api_hits": 0, "local_hits": 0,
            "metadata_rejected": 0, "metadata_passed": 0, "metadata_reject_reasons": {},
            "api_errors": 0, "candidates_deferred_backoff": 0,
        }
        passed = {}
        seen = set()
        def consider(raw, source):
            vid, cand = self._enrich_candidate(raw, current_vid)
            if not vid or cand is None or vid in seen:
                return
            seen.add(vid)
            if source == "youtube_api":
                stats["api_hits"] += 1
            else:
                stats["local_hits"] += 1
            ok, details = _candidate_passes_metadata(question, cand, current_vid, self.trusted_channels)
            if not ok:
                stats["metadata_rejected"] += 1
                for reason in details.get("reject_reasons") or []:
                    stats["metadata_reject_reasons"][reason] = stats["metadata_reject_reasons"].get(reason, 0) + 1
                return
            cand["lexical_overlap"] = details.get("lexical_overlap", 0.0)
            cand["metadata_details"] = details
            cand["discovery_source"] = source
            passed[vid] = cand
            stats["metadata_passed"] += 1
        db_path = self.run_dir / "discovery.sqlite"
        db = sqlite3.connect(str(db_path))
        try:
            if use_api:
                api = YouTubeDataAPI(db, self._api_key_value(), self.daily_api_units)
                for query in queries:
                    lang = "ml" if "malayalam" in query.lower() else "en"
                    try:
                        hits = api.search(query, lang)
                    except ValueError as exc:
                        errors.append(str(exc)); stats["api_errors"] += 1; continue
                    except Exception as exc:
                        errors.append(f"{type(exc).__name__}: {exc}"); stats["api_errors"] += 1; continue
                    for raw in hits or []:
                        consider(raw, "youtube_api")
        finally:
            db.close()
        question_text = question.get("question_text") or ""
        for raw in self._local_cache_candidates():
            if isinstance(raw, dict):
                content = " ".join(str(part) for part in (
                    raw.get("title"), raw.get("description_excerpt") or raw.get("description")
                ) if part)
                if lexical_overlap(question_text, content) < 0.25:
                    continue
                try:
                    dur = float(raw.get("duration")) if raw.get("duration") is not None else None
                except (TypeError, ValueError):
                    dur = None
                if dur is not None and not (90.0 <= dur <= 3600.0):
                    continue
            consider(raw, "local_cache")
        ranked = rank_replacement_candidates(list(passed.values()), self.trusted_channels)
        stats["candidates_ranked"] = len(ranked)
        self._discovery_stats = stats
        if prefer_transcripts:
            available = {
                row[0] for row in self.conn.execute(
                    "SELECT video_id FROM transcripts WHERE status='available'"
                ) if row[0]
            }
            ranked = sorted(ranked, key=lambda c: 0 if c.get("video_id") in available else 1)
        return ranked[: max(0, int(max_candidates))], errors

    def _decision_evidence(self, media, decision, transcript=None):
        media = media if isinstance(media, dict) else {}
        decision = decision if isinstance(decision, dict) else {}
        dims = decision.get("dimensions") if isinstance(decision.get("dimensions"), dict) else {}
        visual = media.get("visual") if isinstance(media.get("visual"), dict) else {}
        visual_ev = {k: v for k, v in visual.items() if k != "evidence_frames"} if visual else {}
        audio_ev = dict(media.get("audio")) if isinstance(media.get("audio"), dict) else {}
        if isinstance(audio_ev.get("metrics"), dict):
            for key, value in audio_ev["metrics"].items():
                audio_ev.setdefault(key, value)
        for key in ("ocr_confidence_median", "sharpness_median", "unreadable"):
            if isinstance(visual_ev.get("metrics"), dict) and key in visual_ev["metrics"]:
                visual_ev.setdefault(key, visual_ev["metrics"][key])
        if "unreadable" not in visual_ev and "unreadable_teaching_material" in visual_ev:
            visual_ev["unreadable"] = visual_ev["unreadable_teaching_material"]
        failed_dims = [n for n, e in dims.items() if isinstance(e, dict) and e.get("status") == "failed"]
        return {
            "audio_evidence": audio_ev,
            "visual_evidence": visual_ev,
            "academic_relevance": dims.get("academic_accuracy"),
            "teaching_quality": {
                "total_score": decision.get("total_score"),
                "status": decision.get("status"),
                "confidence": decision.get("confidence"),
                "dimensions": dims,
                "checks": decision.get("checks") or {},
                "reasons": decision.get("reasons") or [],
            },
            "verification_confidence": decision.get("confidence"),
            "unresolved_checks": decision.get("unresolved_checks") or [],
            "rejection_reasons": list(decision.get("mandatory_rejections") or []) + failed_dims,
            "transcript_word_count": int((transcript or {}).get("word_count") or 0) if isinstance(transcript, dict) else 0,
        }

    def replace(self, question_id, max_queries=2, max_candidates=4, cached_only=False):
        question = self._get_question(question_id)
        if not question: raise ValueError(f"question {question_id} not found")
        skip_reason = self._skip_reason(question)
        if skip_reason:
            self._record_guard(question, skip_reason)
            raise ValueError(f"question {question_id} skipped: {skip_reason}")
        mapping = self._get_mapping(question_id) or {}; current_vid = mapping.get("video_id")
        if not current_vid: raise ValueError(f"no video mapping for question {question_id}")
        existing_summary = self.analyze_video(current_vid, question); existing_decision = existing_summary.get("decision") if isinstance(existing_summary, dict) else {}; existing_decision = existing_decision if isinstance(existing_decision, dict) else {}
        existing_media = self._load_media(current_vid) or {}; current_recommended = existing_decision.get("status") == "recommended"; analyzed, errors = [], []
        if not current_recommended:
            queries = self._select_queries(question, max_queries)
            caption_backoff = self._ytdlp_backoff_until() > time.time()
            ranked, errors = self._discover_candidates(
                question, queries, current_vid, max_candidates,
                use_api=not cached_only, prefer_transcripts=caption_backoff,
            )
            media_backoff = self._ytdlp_media_backoff_until() > time.time()
            for cand in ranked:
                vid = cand["video_id"]
                if caption_backoff:
                    tr_row = self.conn.execute(
                        "SELECT status FROM transcripts WHERE video_id=?", (vid,)
                    ).fetchone()
                    if not tr_row or tr_row["status"] != "available":
                        self._discovery_stats["candidates_deferred_backoff"] = int(
                            self._discovery_stats.get("candidates_deferred_backoff") or 0
                        ) + 1
                        continue
                if media_backoff:
                    md_row = self.conn.execute(
                        "SELECT status FROM media WHERE video_id=?", (vid,)
                    ).fetchone()
                    if (not md_row or md_row["status"] != "analyzed") and not self._load_media(vid):
                        self._discovery_stats["candidates_deferred_backoff"] = int(
                            self._discovery_stats.get("candidates_deferred_backoff") or 0
                        ) + 1
                        continue
                self._upsert_video_meta(vid, None, cand, utc_now()); self._c()
                try: summary = self.analyze_video(vid, question)
                except RateLimited as exc: errors.append(f"rate_limited: {exc}"); break
                except MediaUnavailable: continue
                except Exception as exc:
                    errors.append(f"{type(exc).__name__}: {exc}"); continue
                decision = summary.get("decision") if isinstance(summary, dict) else {}; decision = decision if isinstance(decision, dict) else {}
                transcript = self._load_transcript(vid)
                if transcript is None and isinstance(summary, dict):
                    if isinstance(summary.get("transcript"), dict): transcript = summary["transcript"]
                    elif summary.get("transcript_status") in ("available", "ok"): transcript = {"text": "transcript available", "word_count": 1}
                analyzed.append({"candidate": cand, "decision": decision, "transcript": transcript, "media": self._load_media(vid)})
                self.conn.execute("INSERT INTO candidate_runs(question_id,video_id,decision_status,total_score,details_json,created_at) VALUES(?,?,?,?,?,?)", (int(question_id), vid, decision.get("status"), decision.get("total_score"), json.dumps({"candidate": cand, "decision": decision}, ensure_ascii=False, default=str), utc_now())); self._c()
        else:
            self._discovery_stats = {}
        self._discovery_errors = errors
        if errors: self.conn.execute("INSERT OR REPLACE INTO kv(key,value,updated_at) VALUES(?,?,?)", (f"discovery_errors:{question_id}", json.dumps(errors, ensure_ascii=False), utc_now())); self._c()
        best = None
        for rec in analyzed:
            d = rec["decision"]
            if is_recommended_candidate(d, rec["transcript"]) and (best is None or float(d.get("total_score") or 0) > float(best["decision"].get("total_score") or 0)): best = rec
        vrec = self._video_record(current_vid, mapping); now = datetime.now(UTC); created_at = now.isoformat()
        existing_ev = self._decision_evidence(existing_media, existing_decision, self._load_transcript(current_vid))
        proposed = None; proposed_evidence = None
        if best:
            bd, bt, bc = best["decision"], best["transcript"] or {}, best["candidate"]
            proposed = {
                "video_id": bc.get("video_id"), "url": bc.get("url"), "title": bc.get("title"),
                "channel": bc.get("channel"), "decision": bd, "total_score": bd.get("total_score"),
                "status": bd.get("status"),
                "transcript_word_count": bt.get("word_count") if isinstance(bt, dict) else 0,
                "mandatory_rejections": bd.get("mandatory_rejections") or [],
                "unresolved_checks": bd.get("unresolved_checks") or [],
                "confidence": bd.get("confidence"),
            }
            proposed_evidence = self._decision_evidence(best.get("media"), bd, bt)
            confidence, unresolved = bd.get("confidence"), bd.get("unresolved_checks") if bd.get("unresolved_checks") is not None else (existing_decision.get("unresolved_checks") or []); decision_name, status_name = "replace", "pending"
        else:
            confidence, unresolved = existing_decision.get("confidence"), existing_decision.get("unresolved_checks") or []; decision_name, status_name = ("keep", "applied") if current_recommended else ("reject", "pending")
        summary_list = []
        for r in analyzed[: max(8, int(max_candidates))]:
            rd, rc, rm = r["decision"], r["candidate"], r.get("media") or {}
            rev = {
                "video_id": rc.get("video_id"), "url": rc.get("url"), "title": rc.get("title"),
                "channel": rc.get("channel"), "status": rd.get("status"),
                "total_score": rd.get("total_score"), "confidence": rd.get("confidence"),
                "mandatory_rejections": rd.get("mandatory_rejections") or [],
                "unresolved_checks": rd.get("unresolved_checks") or [],
                "academic_relevance": (rd.get("dimensions") or {}).get("academic_accuracy") if isinstance(rd.get("dimensions"), dict) else None,
                "audio_status": (rm.get("audio") or {}).get("status") if isinstance(rm.get("audio"), dict) else None,
                "visual_status": (rm.get("visual") or {}).get("status") if isinstance(rm.get("visual"), dict) else None,
                "transcript_word_count": int((r.get("transcript") or {}).get("word_count") or 0) if isinstance(r.get("transcript"), dict) else 0,
                "discovery_source": rc.get("discovery_source"), "lexical_overlap": rc.get("lexical_overlap"),
            }
            summary_list.append(rev)
        # For replacement proposals the top-level verification fields describe the
        # proposed candidate (so apply validation checks the proposal), while the
        # existing video's rejection evidence is preserved under existing_evidence.
        top_evidence = proposed_evidence if proposed_evidence is not None else existing_ev
        item = {
            "id": f"q{question_id}-{current_vid}-{now.strftime('%Y%m%dT%H%M%SZ')}",
            "question_id": question_id, "subject_code": question.get("subject_code"),
            "subject_name": question.get("subject_name"), "paper_id": question.get("paper_id"),
            "question_text": question.get("question_text"),
            "question_integrity": question.get("question_integrity"),
            "integrity_reason": question.get("integrity_reason"),
            "requires_admin_approval": bool(question.get("requires_admin_approval", False)),
            "existing_video": {k: vrec.get(k) for k in ("video_id", "url", "title", "channel")},
            "proposed_video": proposed,
            **top_evidence,
            "existing_evidence": existing_ev,
            "decision": decision_name, "status": status_name,
            "created_at": created_at, "reviewed_at": None, "review_note": None,
            "candidate_summary": summary_list,
            "discovery_stats": dict(self._discovery_stats or {}),
        }
        if proposed_evidence is not None:
            item["proposed_evidence"] = proposed_evidence
            item["transcript_available"] = bool(proposed_evidence.get("transcript_word_count"))
            item["transcript_word_count"] = proposed_evidence.get("transcript_word_count") or 0
        if errors: item["discovery_errors"] = errors
        self._save_queue(item); return item

    def batch(self, limit=10, priority="reported"):
        counts = {"processed": 0, "recommended": 0, "rejected": 0, "unverified": 0, "manual_review": 0, "errors": 0, "stop_reason": None}
        rows = self.conn.execute("SELECT m.video_id AS video_id, m.question_id AS question_id, m.topic AS mapping_topic, q.topic AS q_topic, q.question_text AS question_text, COALESCE(q.report_total,0) AS report_total FROM mappings m LEFT JOIN questions q ON q.id=m.question_id WHERE m.video_id IS NOT NULL").fetchall()
        videos = {}
        for row in rows: e = videos.setdefault(row["video_id"], {"video_id": row["video_id"], "rows": []}); e["rows"].append(dict(row))
        ordered = list(videos.values())
        for e in ordered: e["report_sum"] = sum(int(r.get("report_total") or 0) for r in e["rows"]); e["mapping_count"] = len(e["rows"])
        ordered.sort(key=lambda e: (-e["report_sum"], -e["mapping_count"], e["video_id"]))
        if priority == "reported":
            reported = [e for e in ordered if e["report_sum"] > 0]
            if reported: ordered = reported
            else: ordered.sort(key=lambda e: (-e["mapping_count"], -e["report_sum"], e["video_id"]))
        elif priority == "popular": ordered.sort(key=lambda e: (-e["mapping_count"], -e["report_sum"], e["video_id"]))
        eval_counts = {r[0]: r[1] for r in self.conn.execute("SELECT video_id, COUNT(*) FROM evaluations GROUP BY video_id")}; limit = int(limit)
        for e in ordered:
            if counts["processed"] >= limit: break
            vid = e["video_id"]
            if eval_counts.get(vid, 0) > 0: continue
            freq = {}
            for r in e["rows"]: key = (r.get("q_topic") or r.get("mapping_topic") or r.get("question_text") or "").strip().lower(); freq[key] = freq.get(key, 0) + 1
            best_row = max(e["rows"], key=lambda r: (freq.get((r.get("q_topic") or r.get("mapping_topic") or r.get("question_text") or "").strip().lower(), 0), int(r.get("report_total") or 0), -int(r["question_id"])))
            question = self._get_question(best_row["question_id"])
            if not question: counts["errors"] += 1; continue
            try: summary = self.analyze_video(vid, question)
            except RateLimited as exc: counts["stop_reason"] = f"rate_limited: {exc}"; break
            except MediaUnavailable: counts["errors"] += 1; self._c(); continue
            except Exception: counts["errors"] += 1; self._c(); continue
            self._c(); counts["processed"] += 1; status = summary.get("status") if isinstance(summary, dict) else None
            if not status and isinstance(summary, dict) and isinstance(summary.get("decision"), dict): status = summary["decision"].get("status")
            if status in ("recommended", "rejected", "unverified", "manual_review"): counts[status] += 1
        return counts

    def batch_mappings(self, limit=10, priority="reported"):
        """Evaluate mapping rows (per-question relevance), reusing media per video."""
        counts = {"processed": 0, "recommended": 0, "rejected": 0, "unverified": 0,
                  "manual_review": 0, "errors": 0, "skipped": 0, "deferred_backoff": 0,
                  "stop_reason": None, "videos_seen": 0}
        rows = self.conn.execute(
            "WITH counts AS (SELECT video_id, COUNT(*) AS cnt FROM mappings "
            "WHERE video_id IS NOT NULL GROUP BY video_id) "
            "SELECT m.video_id AS video_id, m.question_id AS question_id, m.topic AS mapping_topic, "
            "q.question_text AS question_text, q.subject_code AS subject_code, "
            "COALESCE(q.report_total,0) AS report_total, q.question_integrity AS question_integrity, "
            "q.state_status AS state_status, q.ok_for_evaluation AS ok_for_evaluation, "
            "COALESCE(c.cnt,0) AS mapping_count "
            "FROM mappings m LEFT JOIN questions q ON q.id=m.question_id "
            "LEFT JOIN counts c ON c.video_id=m.video_id "
            "WHERE m.video_id IS NOT NULL"
        ).fetchall()
        scored = []
        for row in rows:
            item = dict(row)
            video_freq = int(item.get("mapping_count") or 0)
            report_total = int(item.get("report_total") or 0)
            if priority == "reported":
                key = (-report_total, -video_freq, str(item["video_id"]), -report_total, int(item["question_id"]))
            else:
                key = (-video_freq, -report_total, str(item["video_id"]), -report_total, int(item["question_id"]))
            scored.append((key, item))
        scored.sort(key=lambda pair: pair[0])
        seen_videos = set(); limit = int(limit)
        skip_statuses = SKIP_EXTRACTION_STATUSES
        for _key, row in scored:
            if counts["processed"] >= limit:
                break
            vid, qid = row["video_id"], int(row["question_id"])
            if not vid or not qid:
                counts["errors"] += 1; continue
            if str(row.get("state_status") or "").lower() in skip_statuses or str(row.get("question_integrity") or "").lower() in {"corrupt", "corrupted"}:
                counts["skipped"] += 1
                self.conn.execute(
                    "INSERT INTO guard(question_id,video_id,paper_id,reason,question_integrity,created_at) "
                    "SELECT q.id, ?, q.paper_id, ?, q.question_integrity, ? FROM questions q WHERE q.id=?",
                    (vid, f"skipped: extraction state {row.get('state_status')}", utc_now(), qid),
                ); self._c(); continue
            existing = self.conn.execute(
                "SELECT status FROM evaluations WHERE video_id=? AND question_id=?", (vid, qid)
            ).fetchone()
            if existing:
                status = existing["status"]
                review_failed = self.conn.execute(
                    "SELECT review_status FROM videos WHERE video_id=?", (vid,)
                ).fetchone()
                retry_review = status == "unverified" and review_failed and review_failed["review_status"] == "failed"
                if not retry_review:
                    continue
            # While a persisted yt-dlp caption backoff is active, do not call it
            # for videos without a cached transcript; defer those rows and keep
            # making progress on rows whose transcript is already cached.
            if self._ytdlp_backoff_until() > time.time():
                tr_row = self.conn.execute(
                    "SELECT status FROM transcripts WHERE video_id=?", (vid,)
                ).fetchone()
                if not tr_row or tr_row["status"] != "available":
                    counts["deferred_backoff"] += 1
                    continue
            if self._ytdlp_media_backoff_until() > time.time():
                md_row = self.conn.execute(
                    "SELECT status FROM media WHERE video_id=?", (vid,)
                ).fetchone()
                if not md_row or md_row["status"] != "analyzed":
                    counts["deferred_backoff"] += 1
                    continue
            question = self._get_question(qid)
            if not question:
                counts["errors"] += 1; continue
            try:
                summary = self.analyze_video(vid, question, deterministic_gate=True)
            except RateLimited as exc:
                counts["stop_reason"] = f"rate_limited: {exc}"; break
            except MediaUnavailable:
                counts["errors"] += 1; self._c(); continue
            except Exception:
                counts["errors"] += 1; self._c(); continue
            self._c(); counts["processed"] += 1
            if vid not in seen_videos:
                seen_videos.add(vid); counts["videos_seen"] += 1
            status = summary.get("status") if isinstance(summary, dict) else None
            if not status and isinstance(summary, dict) and isinstance(summary.get("decision"), dict):
                status = summary["decision"].get("status")
            if status in ("recommended", "rejected", "unverified", "manual_review"):
                counts[status] += 1
        if counts["processed"] == 0 and counts["deferred_backoff"] > 0 and counts["stop_reason"] is None:
            counts["stop_reason"] = "caption_backoff_active: all candidate rows need fresh captions; deferred"
        return counts

    def status(self):
        scalar = lambda sql: (self.conn.execute(sql).fetchone() or [0])[0] or 0
        eval_counts = {r[0]: r[1] for r in self.conn.execute("SELECT status, COUNT(*) FROM evaluations GROUP BY status")}
        top = self.conn.execute("SELECT id,report_total,subject_code,question_text FROM questions WHERE report_total>0 ORDER BY report_total DESC, id ASC LIMIT 5").fetchall()
        remaining = self.conn.execute(
            "SELECT COUNT(*) FROM mappings m JOIN questions q ON q.id=m.question_id "
            "LEFT JOIN evaluations e ON e.video_id=m.video_id AND e.question_id=m.question_id "
            "WHERE m.video_id IS NOT NULL AND e.video_id IS NULL AND q.ok_for_evaluation=1 "
            "AND COALESCE(q.state_status,'') NOT IN ('processing','in_progress','failed','corrupt','corrupted')"
        ).fetchone()[0] or 0
        subjects = self.conn.execute(
            "SELECT COUNT(DISTINCT q.subject_code) FROM mappings m JOIN questions q ON q.id=m.question_id "
            "WHERE m.video_id IS NOT NULL"
        ).fetchone()[0] or 0
        return {
            "mappings": scalar("SELECT COUNT(*) FROM mappings"),
            "unique_videos": scalar("SELECT COUNT(DISTINCT video_id) FROM mappings WHERE video_id IS NOT NULL"),
            "subjects": subjects,
            "questions": scalar("SELECT COUNT(*) FROM questions"),
            "evaluated": scalar("SELECT COUNT(*) FROM evaluations"),
            "recommended": eval_counts.get("recommended", 0),
            "rejected": eval_counts.get("rejected", 0),
            "unverified": eval_counts.get("unverified", 0),
            "manual_review": eval_counts.get("manual_review", 0),
            "mappings_remaining": remaining,
            "guarded": scalar("SELECT COUNT(*) FROM guard"),
            "review_queue_pending": scalar("SELECT COUNT(*) FROM review_queue WHERE status='pending'"),
            "fetch_errors": scalar("SELECT COUNT(*) FROM fetch_state WHERE status IS NOT NULL AND status != 'ok'"),
            "ytdlp_backoff_until": self._ytdlp_backoff_until(),
            "ytdlp_media_backoff_until": self._ytdlp_media_backoff_until(),
            "top_reports": [{"question_id": r["id"], "report_total": r["report_total"], "subject_code": r["subject_code"], "question_text": r["question_text"]} for r in top],
        }
