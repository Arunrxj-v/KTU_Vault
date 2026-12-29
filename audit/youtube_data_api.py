"""Budgeted public YouTube discovery. Captions use a separate evidence source."""
from datetime import UTC, datetime, time as midnight, timedelta
import time
import json
import re
from zoneinfo import ZoneInfo

import httpx

SEARCH_CACHE_TTL_SECONDS = 7 * 86400
METADATA_CACHE_TTL_SECONDS = 7 * 86400
MAX_SEARCH_RESULTS = 10


def _parse_iso_duration(value):
    """Parse a YouTube ISO-8601 duration (PT1H2M3S) into seconds."""
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return float(value)
    if not isinstance(value, str):
        return None
    match = re.fullmatch(
        r"P(?:T(?:(?P<h>\d+(?:\.\d+)?)H)?(?:(?P<m>\d+(?:\.\d+)?)M)?"
        r"(?:(?P<s>\d+(?:\.\d+)?)S)?)?",
        value.strip(),
    )
    if not match:
        return None
    hours = float(match.group("h") or 0)
    minutes = float(match.group("m") or 0)
    seconds = float(match.group("s") or 0)
    total = hours * 3600 + minutes * 60 + seconds
    return total if total > 0 else None


class YouTubeDataAPI:
    def __init__(self, db, key, budget, client=None):
        self.db, self.key, self.budget = db, key, budget
        self.client = client or httpx.Client(timeout=10, trust_env=False)
        self.calls = 0
        db.execute("CREATE TABLE IF NOT EXISTS youtube_usage (day TEXT PRIMARY KEY, units INTEGER)")
        db.execute("CREATE TABLE IF NOT EXISTS youtube_metadata (id TEXT PRIMARY KEY, data TEXT, checked REAL)")
        db.execute("CREATE TABLE IF NOT EXISTS youtube_backoff (id INTEGER PRIMARY KEY, retry_at REAL)")
        db.execute(
            "CREATE TABLE IF NOT EXISTS youtube_search_cache "
            "(query TEXT NOT NULL, language TEXT NOT NULL, results TEXT, checked REAL, "
            "PRIMARY KEY(query, language))"
        )
        db.execute(
            "DELETE FROM youtube_metadata WHERE checked < ?",
            (time.time() - METADATA_CACHE_TTL_SECONDS,),
        )
        db.execute(
            "DELETE FROM youtube_search_cache WHERE checked < ?",
            (time.time() - SEARCH_CACHE_TTL_SECONDS,),
        )
        db.commit()

    def get(self, resource, cost, **params):
        if not self.key:
            raise ValueError("YOUTUBE_API_KEY is absent from the environment and .env")
        backoff = self.db.execute("SELECT retry_at FROM youtube_backoff WHERE id=1").fetchone()
        if backoff and backoff[0] > time.time():
            raise ValueError("YouTube API is waiting for its persisted rate-limit retry window")
        for attempt in range(2):
            day = datetime.now(ZoneInfo("America/Los_Angeles")).date().isoformat()
            self.db.execute("BEGIN IMMEDIATE")
            row = self.db.execute("SELECT units FROM youtube_usage WHERE day=?", (day,)).fetchone()
            units = row[0] if row else 0
            if units + cost > self.budget:
                self.db.rollback()
                raise ValueError("Configured daily YouTube quota budget exhausted")
            self.db.execute("INSERT OR REPLACE INTO youtube_usage VALUES (?,?)", (day, units + cost))
            self.db.commit()
            self.calls += 1
            try:
                response = self.client.get(
                    f"https://www.googleapis.com/youtube/v3/{resource}",
                    params={**params, "key": self.key},
                )
            except httpx.TransportError:
                if attempt == 0:
                    time.sleep(2)
                    continue
                raise ValueError("YouTube API transport failed after two attempts") from None
            if response.status_code == 200:
                return response.json().get("items", [])
            if response.status_code >= 500 and attempt == 0:
                time.sleep(2)
                continue
            error = (
                response.json().get("error", {})
                if "json" in response.headers.get("content-type", "")
                else {}
            )
            reasons = [item.get("reason") for item in error.get("errors", [])]
            if {"quotaExceeded", "dailyLimitExceeded"} & set(reasons):
                pacific = ZoneInfo("America/Los_Angeles")
                tomorrow = datetime.now(pacific).date() + timedelta(days=1)
                retry_at = datetime.combine(tomorrow, midnight.min, tzinfo=pacific).timestamp()
                self.db.execute("INSERT OR REPLACE INTO youtube_backoff VALUES (1,?)", (retry_at,))
                self.db.commit()
            if response.status_code == 429:
                from email.utils import parsedate_to_datetime

                header = response.headers.get("Retry-After", "")
                try:
                    retry_at = (
                        time.time() + int(header)
                        if header.isdigit()
                        else parsedate_to_datetime(header).timestamp()
                    )
                except (TypeError, ValueError, OverflowError):
                    retry_at = time.time() + 1800
                self.db.execute(
                    "INSERT OR REPLACE INTO youtube_backoff VALUES (1,?)",
                    (max(retry_at, time.time() + 1800),),
                )
                self.db.commit()
            raise ValueError(
                f"YouTube API HTTP {response.status_code} ({', '.join(filter(None, reasons))})"
            )
        return []

    def _public_video_record(self, video):
        """Filter one YouTube video resource and return discovery metadata."""
        if not isinstance(video, dict) or not video.get("id"):
            return None
        snippet = video.get("snippet") if isinstance(video.get("snippet"), dict) else {}
        details = video.get("contentDetails") if isinstance(video.get("contentDetails"), dict) else {}
        status = video.get("status") if isinstance(video.get("status"), dict) else {}
        language = str(
            snippet.get("defaultAudioLanguage") or snippet.get("defaultLanguage") or ""
        ).split("-")[0].lower()
        region = details.get("regionRestriction") if isinstance(details.get("regionRestriction"), dict) else {}
        if ("allowed" in region and "IN" not in region["allowed"]) or "IN" in region.get("blocked", []):
            return None
        if language and language not in {"en", "ml"}:
            return None
        if status.get("privacyStatus") != "public":
            return None
        description = snippet.get("description") or ""
        return {
            "video_id": video["id"],
            "title": snippet.get("title") or "",
            "channel": snippet.get("channelTitle"),
            "language": language or None,
            "duration": _parse_iso_duration(details.get("duration")),
            "description_excerpt": " ".join(str(description).split())[:400],
            "availability": "available",
            "privacy_status": status.get("privacyStatus"),
            "last_checked": datetime.now(UTC).isoformat(),
            "metadata_source": "youtube_data_api",
        }

    def search(self, query, language):
        cache_cutoff = time.time() - SEARCH_CACHE_TTL_SECONDS
        cached = self.db.execute(
            "SELECT results FROM youtube_search_cache WHERE query=? AND language=? AND checked>=?",
            (query, language, cache_cutoff),
        ).fetchone()
        if cached and cached[0]:
            try:
                payload = json.loads(cached[0])
                if isinstance(payload, list):
                    return payload
            except (TypeError, ValueError):
                pass
        hits = self.get(
            "search",
            100,
            part="snippet",
            type="video",
            maxResults=MAX_SEARCH_RESULTS,
            q=query,
            relevanceLanguage=language,
            regionCode="IN",
        )
        ids = list(dict.fromkeys(hit["id"]["videoId"] for hit in hits if isinstance(hit, dict)))
        if not ids:
            self.db.execute(
                "INSERT OR REPLACE INTO youtube_search_cache VALUES (?,?,?,?)",
                (query, language, json.dumps([]), time.time()),
            )
            self.db.commit()
            return []
        metadata = {}
        for video_id in ids:
            row = self.db.execute(
                "SELECT data FROM youtube_metadata WHERE id=?", (video_id,)
            ).fetchone()
            if row:
                try:
                    metadata[video_id] = json.loads(row[0])
                except (TypeError, ValueError):
                    metadata[video_id] = None
        missing = [video_id for video_id in ids if not metadata.get(video_id)]
        if missing:
            fetched = self.get(
                "videos", 1, part="snippet,status,contentDetails", id=",".join(missing)
            )
            fetched_by_id = {video["id"]: video for video in fetched if isinstance(video, dict)}
            for video_id in missing:
                metadata[video_id] = fetched_by_id.get(video_id)
                self.db.execute(
                    "INSERT OR REPLACE INTO youtube_metadata VALUES (?,?,?)",
                    (video_id, json.dumps(metadata[video_id]), time.time()),
                )
            self.db.commit()
        result = []
        for video_id in ids:
            record = self._public_video_record(metadata.get(video_id))
            if record:
                result.append(record)
        self.db.execute(
            "INSERT OR REPLACE INTO youtube_search_cache VALUES (?,?,?,?)",
            (query, language, json.dumps(result, ensure_ascii=False), time.time()),
        )
        self.db.commit()
        return result
