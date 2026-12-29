"""Offline tests for the bounded topic-grouped discovery shortlist."""
from __future__ import annotations

import json
from pathlib import Path
import sqlite3
import sys

import httpx
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "audit"))

import bounded_discovery_shortlist as broad  # noqa: E402
from youtube_data_api import YouTubeDataAPI  # noqa: E402

SECRET = "TEST_ONLY_KEY_SENTINEL_12345"


def sample_questions():
    return [
        {"id": 1, "module_number": 1, "topic": None, "semantic_cluster_id": None,
         "question_text": "Explain the law of diminishing marginal utility with an example.",
         "question_type": "theory", "marks": 7, "has_figure": False},
        {"id": 2, "module_number": 1, "topic": None, "semantic_cluster_id": None,
         "question_text": "Explain law of diminishing marginal utility using an example.",
         "question_type": "theory", "marks": 7, "has_figure": False},
        {"id": 3, "module_number": 1, "topic": None, "semantic_cluster_id": None,
         "question_text": "Differentiate between consumer surplus and producer surplus.",
         "question_type": "theory", "marks": 5, "has_figure": False},
        {"id": 4, "module_number": 1, "topic": None, "semantic_cluster_id": None,
         "question_text": "Distinguish consumer surplus from producer surplus.",
         "question_type": "theory", "marks": 5, "has_figure": False},
        {"id": 5, "module_number": 2, "topic": None, "semantic_cluster_id": None,
         "question_text": "What are tariff barriers in foreign trade?",
         "question_type": "theory", "marks": 3, "has_figure": False},
        {"id": 6, "module_number": 2, "topic": None, "semantic_cluster_id": None,
         "question_text": "Explain tariff barriers and quota restrictions in international trade.",
         "question_type": "theory", "marks": 7, "has_figure": False},
        {"id": 7, "module_number": 2, "topic": None, "semantic_cluster_id": None,
         "question_text": "Define cost plus pricing policy.",
         "question_type": "theory", "marks": 3, "has_figure": False},
    ]


class MockYouTube:
    """Stateful httpx.MockTransport exercising the real YouTubeDataAPI ledger offline."""

    def __init__(self, mode="ok"):
        self.mode = mode
        self.last_query = ""
        self.search_count = 0
        self.client = httpx.Client(transport=httpx.MockTransport(self.handle))

    def handle(self, request):
        assert request.url.params.get("key") == SECRET
        if self.mode == "backoff":
            return httpx.Response(429, headers={"Retry-After": "3600"})
        if request.url.path.endswith("/search"):
            self.search_count += 1
            self.last_query = request.url.params["q"]
            q_index = self.search_count
            ids = [f"q{q_index:010d}", "shared000001", "excluded0001"]
            return httpx.Response(200, json={"items": [{"id": {"videoId": vid}} for vid in ids]})
        term = " ".join(self.last_query.split()[:3])
        items = [
            {"id": f"q{self.search_count:010d}",
             "snippet": {"title": f"{term} KTU Lecture", "channelTitle": "Economics Classes",
                         "defaultAudioLanguage": "en-IN"},
             "status": {"privacyStatus": "public"}, "contentDetails": {}},
            {"id": "shared000001",
             "snippet": {"title": "Topic Explanation", "channelTitle": f"{term} Lectures",
                         "defaultAudioLanguage": "ml-IN"},
             "status": {"privacyStatus": "public"}, "contentDetails": {}},
            {"id": "excluded0001",
             "snippet": {"title": "Top 10 Music Songs", "channelTitle": "Songs",
                         "defaultAudioLanguage": "en"},
             "status": {"privacyStatus": "public"}, "contentDetails": {}},
        ]
        return httpx.Response(200, json={"items": items})

    def factory(self, db, key, budget):
        assert key == SECRET
        return YouTubeDataAPI(db, key, budget, self.client)


def test_build_groups_merges_similar_pyqs_within_module_and_splits_modules():
    groups = broad.build_groups(sample_questions(), "HUT300", {1: "Consumer Behaviour"})
    assert sum(len(group.question_ids) for group in groups) == 7
    assert {1, 2} in [set(group.question_ids) for group in groups]
    assert {3, 4} in [set(group.question_ids) for group in groups]
    assert {5, 6} in [set(group.question_ids) for group in groups]
    assert [7] in [group.question_ids for group in groups]
    # First query from search_queries() is concept+detail; later variants embed the subject code.
    assert all(group.query and "HUT300" not in group.query for group in groups)
    assert groups[0].module_number == 1 and groups[0].module_title == "Consumer Behaviour"


def test_eligible_metadata_filters_public_region_language_and_lexical_relevance():
    base = {"video_id": "abcdefghijk", "title": "Consumer Surplus Explained",
            "channel": "KTU Economics", "language": "ml", "availability": "available"}
    assert broad.eligible_metadata(base, "consumer surplus producer")
    assert not broad.eligible_metadata({**base, "availability": "private"}, "consumer surplus")
    assert not broad.eligible_metadata({**base, "status": {"privacyStatus": "unlisted"}}, "consumer surplus")
    assert not broad.eligible_metadata({**base, "language": "fr"}, "consumer surplus")
    assert not broad.eligible_metadata(
        {**base, "contentDetails": {"regionRestriction": {"blocked": ["IN"]}}}, "consumer surplus")
    assert not broad.eligible_metadata(
        {**base, "contentDetails": {"regionRestriction": {"allowed": ["US"]}}}, "consumer surplus")
    assert not broad.eligible_metadata({**base, "title": "Latest Music Song"}, "consumer surplus")
    assert not broad.eligible_metadata({**base, "title": "Unrelated Lecture"}, "consumer surplus")
    assert broad.eligible_metadata(
        {**base, "title": "Detailed Lecture", "channel": "Consumer Surplus Classes"},
        "consumer surplus")


def test_bounded_run_writes_unverified_shortlist_and_quota_summary(tmp_path, monkeypatch):
    monkeypatch.setenv("YOUTUBE_API_KEY", SECRET)
    mock = MockYouTube()
    checkpoint = ROOT / "audit/video-recommendation-run/checkpoint.sqlite"
    before = (checkpoint.stat().st_mtime_ns, checkpoint.stat().st_size) if checkpoint.exists() else None
    run_dir = tmp_path / "bounded-discovery-run"

    summary = broad.run("HUT300", max_queries=3, daily_api_units=3000, run_dir=run_dir,
                        questions=sample_questions(), module_titles={1: "Consumer Behaviour"},
                        api_factory=mock.factory)

    assert summary["executed_queries"] == 3
    assert summary["stop_reason"] == "max_queries"
    assert summary["api_calls"] == 6  # 3 search.list + 3 videos.list
    assert summary["quota_units_used"] == 303
    assert summary["quota_units_remaining"] == 2697
    assert summary["grouped_questions"] == 7
    assert summary["question_groups"] == 4
    assert summary["unique_candidates"] == 4  # one unique + one shared per query, deduped
    assert summary["elapsed_seconds"] >= 0
    assert json.loads((run_dir / "summary.json").read_text()) == summary

    rows = [json.loads(line) for line in (run_dir / "shortlist.jsonl").read_text().splitlines() if line.strip()]
    assert len(rows) == summary["unique_candidates"] == summary["unique_candidates"]
    assert len({row["video_id"] for row in rows}) == len(rows)
    required = {"group_id", "subject_code", "module_number", "module_title", "topic",
                "question_ids", "query", "video_id", "title", "channel", "language",
                "url", "availability", "status"}
    assert all(required <= set(row) for row in rows)
    assert all(row["status"] == "UNVERIFIED_NEEDS_REVIEW" for row in rows)
    assert all(row["url"] == f"https://www.youtube.com/watch?v={row['video_id']}" for row in rows)
    assert all(row["language"] in {"en", "ml", None} and row["availability"] == "available" for row in rows)
    markdown = (run_dir / "shortlist.md").read_text()
    assert "UNVERIFIED_NEEDS_REVIEW" in markdown and "no production video mapping is proposed" in markdown
    assert (run_dir / "discovery.sqlite").is_file()
    if before is not None:
        assert (checkpoint.stat().st_mtime_ns, checkpoint.stat().st_size) == before


def test_cached_queries_skip_api_on_second_run(tmp_path, monkeypatch):
    monkeypatch.setenv("YOUTUBE_API_KEY", SECRET)
    mock = MockYouTube()
    run_dir = tmp_path / "cached-run"
    first = broad.run("HUT300", max_queries=20, daily_api_units=3000, run_dir=run_dir,
                      questions=sample_questions(), api_factory=mock.factory)
    assert first["executed_queries"] == first["question_groups"] == 4
    first_rows = (run_dir / "shortlist.jsonl").read_text()

    second_mock = MockYouTube()
    second = broad.run("HUT300", max_queries=20, daily_api_units=3000, run_dir=run_dir,
                       questions=sample_questions(), api_factory=second_mock.factory)
    assert second["api_calls"] == 0 and second["executed_queries"] == 0
    assert second["cache_hits"] == 4
    assert second["stop_reason"] == "completed"
    assert second["unique_candidates"] == first["unique_candidates"]
    assert (run_dir / "shortlist.jsonl").read_text() == first_rows


def test_backoff_and_quota_budget_stop_without_crashing(tmp_path, monkeypatch):
    monkeypatch.setenv("YOUTUBE_API_KEY", SECRET)
    run_dir = tmp_path / "backoff-run"
    mock = MockYouTube(mode="backoff")
    first = broad.run("HUT300", max_queries=5, daily_api_units=3000, run_dir=run_dir,
                      questions=sample_questions(), api_factory=mock.factory)
    assert "HTTP 429" in first["stop_reason"]
    assert first["unique_candidates"] == 0
    assert (run_dir / "shortlist.jsonl").read_text() == ""
    assert json.loads((run_dir / "summary.json").read_text())["stop_reason"] == first["stop_reason"]
    second = broad.run("HUT300", max_queries=5, daily_api_units=3000, run_dir=run_dir,
                       questions=sample_questions(), api_factory=MockYouTube().factory)
    assert second["api_calls"] == 0 and "retry window" in second["stop_reason"]

    quota_dir = tmp_path / "quota-run"
    quota = broad.run("HUT300", max_queries=5, daily_api_units=50, run_dir=quota_dir,
                      questions=sample_questions(), api_factory=MockYouTube().factory)
    assert quota["stop_reason"] == "quota_budget"
    assert quota["api_calls"] == 0 and quota["quota_units_used"] == 0
    assert quota["quota_units_remaining"] == 50


def test_cli_does_not_print_or_store_api_key(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("YOUTUBE_API_KEY", SECRET)
    run_dir = tmp_path / "cli-run"
    mock = MockYouTube()
    monkeypatch.setattr(broad, "make_api", mock.factory)
    monkeypatch.setattr(sys, "argv", ["bounded_discovery_shortlist.py", "--subject-code", "HUT300",
                                     "--max-queries", "1", "--daily-api-units", "3000",
                                     "--run-dir", str(run_dir)])
    broad.main()
    printed = capsys.readouterr().out
    assert SECRET not in printed
    assert json.loads(printed)["executed_queries"] == 1
    for path in run_dir.iterdir():
        if path.is_file() and path.suffix in {".json", ".jsonl", ".md"}:
            assert SECRET not in path.read_text()
    db = sqlite3.connect(run_dir / "discovery.sqlite")
    try:
        assert db.execute("SELECT count(*) FROM youtube_usage").fetchone()[0] == 1
    finally:
        db.close()
