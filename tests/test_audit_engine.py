"""Stage A audit engine + deterministic heuristic unit tests (no DB writes)."""

import json
import sys
from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).resolve().parents[1]
for p in (PROJECT_ROOT / "audit", PROJECT_ROOT / "backend"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from audit_engine import AuditEngine, EngineConfig, content_hash, load_jsonl  # noqa: E402
from deterministic_checks import (  # noqa: E402
    math_issue_reasons,
    merged_subquestion_markers,
    ocr_text_artifact_reasons,
    prescreen_bucket,
    url_is_valid_youtube,
    yt_video_id,
)


def make_config(tmp_path: Path, **kwargs) -> EngineConfig:
    return EngineConfig(
        stage="TEST",
        batch_size=2,
        concurrency=1,
        max_retries=2,
        retry_backoff_seconds=0.0,
        checkpoint_every=1,
        progress_every=100,
        checkpoint_path=tmp_path / "CHECKPOINT.json",
        cache_path=tmp_path / "RESULT_CACHE.jsonl",
        errors_path=tmp_path / "ERRORS.jsonl",
        usage_path=tmp_path / "USAGE_LOG.jsonl",
        **kwargs,
    )


def test_content_hash_is_key_order_invariant():
    assert content_hash({"a": 1, "b": 2}) == content_hash({"b": 2, "a": 1})
    assert content_hash({"a": 1}) != content_hash({"a": 2})


def test_run_stream_resumes_and_uses_content_hash_cache(tmp_path):
    items = [{"id": f"q:{i}", "text": f"question {i}"} for i in range(1, 7)]
    out = tmp_path / "RESULTS.jsonl"
    processor = lambda item: {"id": item["id"], "status": "PASS", "flags": []}

    engine = AuditEngine(make_config(tmp_path))
    engine.run_stream(
        name="questions", items=items[:4], output_path=out,
        processor=processor, content_of=lambda i: i,
    )
    assert len(load_jsonl(out)) == 4

    # Simulate restart: same engine config, resume from checkpoint/output.
    resumed = AuditEngine(make_config(tmp_path))
    stream = resumed.run_stream(
        name="questions", items=items, output_path=out,
        processor=processor, content_of=lambda i: i,
    )
    lines = load_jsonl(out)
    assert [r["id"] for r in lines] == [f"q:{i}" for i in range(1, 7)]
    assert stream["resumed_completed"] == 4
    assert stream["processed_this_run"] == 2
    assert resumed.checkpoint["streams"]["questions"]["status"] == "COMPLETED"
    assert resumed.checkpoint["reconciliation"] == {}


def test_content_hash_dedup_reuses_cached_result(tmp_path):
    items = [
        {"id": "q:1", "text": "identical content", "subject_key": "2019:CS201"},
        {"id": "q:2", "text": "identical content", "subject_key": "2019:CS201"},
    ]
    calls = []

    def processor(item):
        calls.append(item["id"])
        return {"id": item["id"], "status": "PASS", "flags": []}

    engine = AuditEngine(make_config(tmp_path))
    out = tmp_path / "RESULTS.jsonl"
    engine.run_stream(
        name="questions", items=items, output_path=out,
        processor=processor, content_of=lambda i: {"text": i["text"]},
    )
    assert calls == ["q:1"]  # identical content hash computed once
    records = load_jsonl(out)
    assert [r["id"] for r in records] == ["q:1", "q:2"]
    assert records[1]["cache_hit"] is True
    assert engine.checkpoint["counters"]["cache_hits"] == 1


def test_bounded_retries_and_structured_error_logging(tmp_path):
    attempted = []

    def flaky(item):
        attempted.append(item["id"])
        raise ValueError("broken processor")

    engine = AuditEngine(make_config(tmp_path))
    out = tmp_path / "RESULTS.jsonl"
    engine.run_stream(
        name="answers", items=[{"id": "a:1", "text": "x"}],
        output_path=out, processor=flaky, content_of=lambda i: i,
    )
    assert len(attempted) == 2  # max_retries
    errors = load_jsonl(tmp_path / "ERRORS.jsonl")
    assert len(errors) == 1
    assert errors[0]["error_type"] == "ValueError"
    assert errors[0]["item_id"] == "a:1"
    assert load_jsonl(out)[0]["status"] == "ERROR"


def test_usage_skeleton_and_budget_guard(tmp_path):
    engine = AuditEngine(make_config(tmp_path))
    assert engine.can_call_llm(remaining_monthly_allowance=10.0, estimated_cost_usd=0.9)
    assert not engine.can_call_llm(remaining_monthly_allowance=10.0, estimated_cost_usd=1.5)
    engine.record_usage(llm_calls=1, input_tokens=100, output_tokens=50, estimated_cost_usd=0.1)
    assert engine.checkpoint["usage"]["total_tokens"] == 150
    assert engine.checkpoint["llm_calls"] == 1
    assert len(load_jsonl(tmp_path / "USAGE_LOG.jsonl")) == 1


@pytest.mark.parametrize(
    "url,expected",
    [
        ("https://www.youtube.com/watch?v=dQw4w9WgXcQ", True),
        ("https://youtu.be/dQw4w9WgXcQ", True),
        ("https://www.youtube.com/results?search_query=ktu", False),
        ("not a url", False),
    ],
)
def test_youtube_url_validation(url, expected):
    assert url_is_valid_youtube(url) is expected
    if expected:
        assert yt_video_id(url) == "dQw4w9WgXcQ"


def test_deterministic_text_heuristics():
    assert math_issue_reasons("Solve $x + 1 = ") == ["odd_dollar", "trailing_operator"]
    assert merged_subquestion_markers("a) Define X. b) Explain Y.") == ["a", "b"]
    assert "replacement_or_glyph" in ocr_text_artifact_reasons("binary tr€e")
    assert prescreen_bucket(0, 0.0) == "NONE"
    assert prescreen_bucket(1, 0.05) == "LOW"
    assert prescreen_bucket(4, 0.40) == "HIGH"
