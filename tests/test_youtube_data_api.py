import sqlite3
import sys
from pathlib import Path

import httpx
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "audit"))
from youtube_data_api import YouTubeDataAPI
from app.routers.notes import _verified_video


def test_search_checks_availability_language_and_quota():
    def handler(request):
        if request.url.path.endswith("/search"):
            assert request.url.params["relevanceLanguage"] == "ml"
            return httpx.Response(200, json={"items": [
                {"id": {"videoId": "abcdefghijk"}}, {"id": {"videoId": "bcdefghijkl"}},
                {"id": {"videoId": "cdefghijklm"}},
            ]})
        assert request.url.params["id"] == "abcdefghijk,bcdefghijkl,cdefghijklm"
        return httpx.Response(200, json={"items": [
            {"id": "abcdefghijk", "snippet": {"title": "Lecture", "defaultAudioLanguage": "ml-IN"},
             "status": {"privacyStatus": "public"}},
            {"id": "bcdefghijkl", "snippet": {"title": "Lecture", "defaultAudioLanguage": "fr"},
             "status": {"privacyStatus": "public"}},
        ]})

    db = sqlite3.connect(":memory:")
    client = httpx.Client(transport=httpx.MockTransport(handler))
    api = YouTubeDataAPI(db, "test", 101, client)
    assert [video["video_id"] for video in api.search("beam stress Malayalam", "ml")] == ["abcdefghijk"]
    with pytest.raises(ValueError, match="quota budget"):
        YouTubeDataAPI(db, "test", 101, client).search("another topic", "en")
    assert api.calls == 2


def test_public_payload_requires_approved_entry():
    video = {"title": "Example", "url": "https://www.youtube.com/watch?v=abcdefghijk&t=20s", "score": 92}
    assert _verified_video({"status": "unverified", "video": video}) is None
    assert _verified_video({"status": "rejected", "video": video}) is None
    assert _verified_video({"status": "verified", "video": video}) == {
        "title": video["title"], "url": video["url"],
    }


def test_discovery_groups_reuse_queries_within_subject_and_module():
    from audit_video_recommendations import DiscoveryGroups

    groups = DiscoveryGroups()
    first = {"question_text": "Explain how a simply supported beam carries a uniformly distributed load"}
    next_question = {"question_text": first["question_text"] + " clearly"}
    key = groups.key((10, 2, "theory"), 1, first)
    assert groups.key((10, 2, "theory"), 2, next_question) == key
    assert groups.key((10, 3, "theory"), 3, next_question) != key


def test_caption_timestamp_comes_from_vtt_cue():
    from audit_video_recommendations import parse_captions

    assert parse_captions("WEBVTT\n\n00:01:02.000 --> 00:01:04.000\nStart here\n") == [
        {"start_time": 62, "text": "Start here"},
    ]


def test_search_returns_duration_description_and_reuses_cache():
    calls = []

    def handler(request):
        calls.append(request)
        if request.url.path.endswith("/search"):
            return httpx.Response(200, json={"items": [
                {"id": {"videoId": "abcdefghijk"}}, {"id": {"videoId": "bcdefghijkl"}},
            ]})
        return httpx.Response(200, json={"items": [
            {"id": "abcdefghijk", "snippet": {
                "title": "Load balancing in distributed systems", "channelTitle": "Ch",
                "defaultAudioLanguage": "en-IN", "description": "Distributed load balancing lecture",
             }, "contentDetails": {"duration": "PT12M34S"}, "status": {"privacyStatus": "public"}},
            {"id": "bcdefghijkl", "snippet": {
                "title": "Private video", "defaultAudioLanguage": "en",
             }, "contentDetails": {"duration": "PT5M"}, "status": {"privacyStatus": "private"}},
        ]})

    db = sqlite3.connect(":memory:")
    client = httpx.Client(transport=httpx.MockTransport(handler))
    api = YouTubeDataAPI(db, "test", 500, client)
    results = api.search("load balancing distributed systems", "en")
    assert [r["video_id"] for r in results] == ["abcdefghijk"]
    assert results[0]["duration"] == 754.0
    assert results[0]["title"] == "Load balancing in distributed systems"
    assert results[0]["channel"] == "Ch"
    assert results[0]["description_excerpt"].startswith("Distributed load balancing")
    assert results[0]["availability"] == "available"
    assert len(calls) == 2 and api.calls == 2
    usage_before = db.execute("SELECT units FROM youtube_usage").fetchone()[0]

    cached_client = httpx.Client(transport=httpx.MockTransport(handler))
    cached_api = YouTubeDataAPI(db, "test", 500, cached_client)
    again = cached_api.search("load balancing distributed systems", "en")
    assert again[0]["video_id"] == "abcdefghijk" and again[0]["duration"] == 754.0
    assert cached_api.calls == 0 and len(calls) == 2
    assert db.execute("SELECT units FROM youtube_usage").fetchone()[0] == usage_before


def test_rate_limit_backoff_survives_new_client():
    db = sqlite3.connect(":memory:")
    calls = []

    def handler(request):
        calls.append(request)
        return httpx.Response(429, headers={"Retry-After": "3600"})

    client = httpx.Client(transport=httpx.MockTransport(handler))
    with pytest.raises(ValueError, match="HTTP 429"):
        YouTubeDataAPI(db, "test", 500, client).search("beam stress", "en")
    with pytest.raises(ValueError, match="persisted rate-limit"):
        YouTubeDataAPI(db, "test", 500, client).search("beam stress", "en")
    assert len(calls) == 1
