"""Unit tests for deterministic Stage B/C/D helpers (no DB, network or AI calls)."""

import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
for p in (PROJECT_ROOT / "audit", PROJECT_ROOT / "backend"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

import pytest  # noqa: E402

from run_full_audit import (  # noqa: E402
    ANSWER_STATUSES,
    VIDEO_STATUSES,
    build_prompt,
    parse_reply,
)
from stage_b_verify_questions import (  # noqa: E402
    compact_text,
    distinctive_tokens,
    similarity_to_compact,
)
from video_metadata_cache import summarize_metadata  # noqa: E402


def test_stage_b_distinctive_similarity_separates_aligned_from_mismatched():
    q = "Describe the working of a BCE compiler with a neat diagram"
    qc = compact_text(q)
    qt = set(qc.split())
    qd = distinctive_tokens(qc)
    qs = [" ".join(qc.split()[i : i + 5]) for i in range(max(1, len(qc.split()) - 4))]
    aligned = "Part A " + q + " marks 10"
    ac = compact_text(aligned)
    at, ad = set(ac.split()), distinctive_tokens(ac)
    exact_a, dc_a, cov_a, sh_a, score_a = similarity_to_compact(qc, qt, qd, qs, ac, at, ad)
    wrong = "Explain coastal erosion and soil conservation strategies in detail"
    wc = compact_text(wrong)
    wt, wd = set(wc.split()), distinctive_tokens(wc)
    exact_w, dc_w, cov_w, sh_w, score_w = similarity_to_compact(qc, qt, qd, qs, wc, wt, wd)
    assert exact_a and score_a >= 0.65 and dc_a >= 0.35
    assert not exact_w and score_w < 0.40 and dc_w < 0.35


def test_stage_c_prompt_and_reply_parsing():
    batch = [{
        "question_id": 42, "subject_code": "CST301", "subject_name": "Automata",
        "question_text": "Define DFA", "marks": 3,
        "answer_text": "A deterministic finite automaton is a quintuple.",
        "stage_b_flags": [], "stage_b_status": "VERIFIED_MATCH",
    }]
    prompt, wire = build_prompt("C", batch, 0)
    assert wire[0]["question_id"] == 42
    assert '"results"' in prompt and "answer_status" in prompt
    parsed = parse_reply(
        '{"results":[{"question_id":42,"answer_status":"CORRECT"}]}', batch, "C", 0
    )
    assert parsed[42]["answer_status"] in ANSWER_STATUSES
    with pytest.raises(ValueError):
        parse_reply('{"results":[{"question_id":42,"answer_status":"BOGUS"}]}', batch, "C", 0)


def test_stage_d_reply_enforces_metadata_only():
    batch = [{
        "question_id": 7, "subject_code": "EE301", "subject_name": "Circuits",
        "question_text": "Explain Kirchhoff laws", "marks": 5,
        "answer_status": "CORRECT", "canonical_video_id": "dQw4w9WgXcQ",
        "video_title": "Kirchhoff laws explained", "video_channel": "KTU Lectures",
        "video_description": "Basic circuit laws", "video_duration": 600,
        "chapters_available": False, "cache_availability": "available",
        "prescreen_relevance": "LOW", "prescreen_matches": 1, "prescreen_coverage": 0.1,
    }]
    prompt, _ = build_prompt("D", batch, 1)
    assert "metadata_only" in prompt
    parsed = parse_reply(
        '{"results":[{"question_id":7,"video_status":"RELEVANT",'
        '"video_evidence_level":"metadata_only"}]}',
        batch, "D", 1,
    )
    assert parsed[7]["video_status"] in VIDEO_STATUSES
    assert parsed[7]["video_evidence_level"] == "metadata_only"


def test_video_metadata_summary_never_claims_transcript():
    meta = {
        "id": "dQw4w9WgXcQ", "title": "Lecture 1", "channel": "KTU",
        "description": "Intro  \n to circuits", "duration": 1234,
        "chapters": [{"title": "Intro", "start_time": 0}],
        "subtitles": {"en": [{"ext": "vtt"}]},
    }
    out = summarize_metadata("dQw4w9WgXcQ", meta, "")
    assert out["availability"] == "available"
    assert out["chapters_available"] is True
    assert out["subtitle_tracks_detected"] is True
    assert out["transcript_available"] is False
    assert out["transcript_inspected"] is False
    assert out["description_excerpt"] == "Intro to circuits"
