"""Regression tests for video quality discovery, scoring and queue behavior."""

from __future__ import annotations

import json
import sqlite3
import sys
from pathlib import Path

import pytest

import audit.quality_pipeline as qp
from audit.quality_pipeline import QualityPipeline
from audit.video_quality import DIMENSION_WEIGHTS, MANDATORY_REJECTIONS, MODEL_DIMENSIONS, evaluate_video
from audit.video_quality_worker import RateLimited, is_recommended_candidate

AUDIT_DIR = Path(__file__).resolve().parents[1] / "audit"
if str(AUDIT_DIR) not in sys.path:
    sys.path.insert(0, str(AUDIT_DIR))
import apply_quality_replacements as aqr  # noqa: E402

KNOWN_QID = 644
KNOWN_VIDEO = "dHmpNRZ2Flo"
KNOWN_TEXT = "What do you mean by load balancing in a distributed environment."


def _question(qid=KNOWN_QID, paper=44, total=0, text=KNOWN_TEXT, code="CST402", name="Distributed Computing"):
    return {
        "id": qid, "question_text": text, "paper_id": paper, "module_number": 5,
        "topic": None, "marks": 3, "subject_code": code, "subject_name": name,
        "module_title": None, "report_counts": {}, "report_total": total,
    }


def _make(tmp_path, mapping, questions, states=None, cache_records=None, overlay=None):
    run = tmp_path / "run"
    maps = tmp_path / "maps.json"
    maps.write_text(json.dumps(mapping), encoding="utf-8")
    cache = tmp_path / "cache.jsonl"
    cache.write_text("\n".join(json.dumps(r) for r in (cache_records or [])), encoding="utf-8")
    trusted = tmp_path / "trusted.json"
    trusted.write_text(json.dumps({"channels": ["Trusted Channel"]}), encoding="utf-8")
    state = tmp_path / "state"
    state.mkdir(exist_ok=True)
    for paper, status in (states or {}).items():
        (state / f"{paper}.json").write_text(json.dumps({"status": status}), encoding="utf-8")
    overlay_path = None
    if overlay is not None:
        overlay_path = tmp_path / "overlay.json"
        overlay_path.write_text(json.dumps(overlay), encoding="utf-8")
    pipe = QualityPipeline(
        run, mappings_path=maps, state_dir=state, video_cache_path=cache,
        trusted_path=trusted, temp_base=tmp_path / "temp", api_key="test",
        overlay_path=overlay_path, extra_cache_dbs=[],
    )
    pipe.sync(questions=questions)
    return pipe, run


def _rows(run, table):
    conn = sqlite3.connect(run / "quality.sqlite")
    conn.row_factory = sqlite3.Row
    try:
        return [dict(r) for r in conn.execute(f"SELECT * FROM {table}").fetchall()]
    finally:
        conn.close()


def _decision(status, score, *, confidence="high", mandatory=None, unresolved=None,
              dims_failed=None, audio_evidence=None, visual_evidence=None):
    dims_failed = set(dims_failed or [])
    dims = {}
    for dim in MODEL_DIMENSIONS:
        dims[dim] = {
            "score": 10.0,
            "max": DIMENSION_WEIGHTS[dim],
            "status": "failed" if dim in dims_failed else "passed",
            "reason": "test",
        }
    audio_failed = isinstance(audio_evidence, dict) and audio_evidence.get("status") == "failed"
    visual_failed = isinstance(visual_evidence, dict) and visual_evidence.get("status") == "failed"
    dims["audio_clarity"] = {
        "score": 5.0 if audio_failed else 15.0, "max": 15.0,
        "status": "failed" if audio_failed else "passed", "reason": "test audio",
    }
    dims["visual_readability"] = {
        "score": 5.0 if visual_failed else 15.0, "max": 15.0,
        "status": "failed" if visual_failed else "passed", "reason": "test visual",
    }
    checks = {flag: {"status": "failed" if flag in (mandatory or []) else "passed", "evidence": "x"}
              for flag in MANDATORY_REJECTIONS}
    return {
        "status": status, "total_score": score, "confidence": confidence,
        "dimensions": dims, "checks": checks,
        "mandatory_rejections": list(mandatory or []),
        "unresolved_checks": list(unresolved or []),
        "reasons": ["test reason"],
    }


def _media(*, audio_status="passed", visual_status="passed", unintelligible=False, unreadable=False):
    return {
        "probe": {"width": 1280, "height": 720, "duration_seconds": 300},
        "audio": {
            "status": audio_status, "unintelligible": unintelligible,
            "metrics": {"integrated_lufs": -20.0, "snr_db": 15.5, "true_peak_dbfs": -3.0},
            "checks": {
                "integrated_loudness": {"status": "failed", "value": -20.0, "detail": "quiet"},
                "snr": {"status": "passed", "value": 15.5, "detail": "ok"},
            },
            "reasons": ["quiet"],
        },
        "visual": {
            "status": visual_status, "unreadable_teaching_material": unreadable,
            "metrics": {"sharpness_median": 40.0, "ocr_confidence_median": 0.3},
            "checks": {"sharpness": {"status": visual_status}},
            "reasons": ["faded board"] if unreadable else [],
            "evidence_frames": [],
        },
        "evidence_status": {"audio": audio_status, "visual": visual_status},
    }


def _review(*, confidence="high", flags=None, scores=None):
    scores = scores or {}
    dimensions = {}
    for dim in MODEL_DIMENSIONS:
        dimensions[dim] = {
            "score": scores.get(dim, DIMENSION_WEIGHTS[dim]),
            "reason": "evidence", "evidence": "frames",
        }
    return {
        "dimensions": dimensions,
        "flags": {flag: bool((flags or {}).get(flag, False)) for flag in MANDATORY_REJECTIONS},
        "confidence": confidence,
        "reasons": ["review"],
        "evidence": {"frames": ["frame_00.jpg"]},
    }


# ---------------------------------------------------------------------------
# Scoring regressions: pass / fail / unverified and mandatory conditions
# ---------------------------------------------------------------------------


def test_known_negative_example_rejected_for_wrong_subject_and_poor_evidence():
    question = {"question_text": KNOWN_TEXT, "subject_code": "CST402"}
    video = {"video_id": KNOWN_VIDEO, "title": "Load balancing methods | BML |SNS INSTITUTIONS"}
    transcript = {
        "text": "queue consumers leader election big data analytics consumers",
        "word_count": 8, "source": "captions", "language": "en",
    }
    review = _review(
        confidence="high",
        flags={
            "wrong_subject_context": True,
            "insufficient_relevant_content": True,
        },
        scores={"academic_accuracy": 7, "question_relevance": 6, "explanation_quality": 5},
    )
    result = evaluate_video(
        question, video, _media(audio_status="failed", visual_status="failed", unreadable=True),
        transcript, review,
    )
    assert result["status"] == "rejected"
    assert "wrong_subject_context" in result["mandatory_rejections"]
    assert "insufficient_relevant_content" in result["mandatory_rejections"]
    assert "unreadable_essential_visual" in result["mandatory_rejections"]
    assert result["dimensions"]["audio_clarity"]["status"] == "failed"
    assert result["total_score"] < 80
    assert result["evidence"]["teaching_review"]["reasons"] == ["review"]


def test_audio_only_failure_rejects_even_when_review_is_perfect():
    question = {"question_text": KNOWN_TEXT, "subject_code": "CST402"}
    transcript = {"text": "load balancing in distributed systems explained", "word_count": 6}
    result = evaluate_video(
        question, {"video_id": KNOWN_VIDEO}, _media(audio_status="failed"), transcript, _review(),
    )
    assert result["status"] == "rejected"
    assert result["dimensions"]["audio_clarity"]["status"] == "failed"
    assert result["dimensions"]["audio_clarity"]["score"] < 15
    assert "unintelligible_audio" not in result["mandatory_rejections"]

    unintelligible = evaluate_video(
        question, {"video_id": KNOWN_VIDEO},
        _media(audio_status="failed", unintelligible=True), transcript, _review(),
    )
    assert unintelligible["status"] == "rejected"
    assert "unintelligible_audio" in unintelligible["mandatory_rejections"]


def test_unreadable_board_deterministic_failure_rejects_perfect_review():
    question = {"question_text": KNOWN_TEXT, "subject_code": "CST402"}
    transcript = {"text": "load balancing in distributed systems explained", "word_count": 6}
    result = evaluate_video(
        question, {"video_id": KNOWN_VIDEO},
        _media(visual_status="failed", unreadable=True), transcript, _review(),
    )
    assert result["status"] == "rejected"
    assert "unreadable_essential_visual" in result["mandatory_rejections"]
    assert result["dimensions"]["visual_readability"]["status"] == "failed"


def test_pass_fail_unverified_scoring_matrix():
    question = {"question_text": KNOWN_TEXT, "subject_code": "CST402"}
    transcript = {"text": "load balancing in distributed systems explained", "word_count": 6}
    passed = evaluate_video(
        question, {"video_id": KNOWN_VIDEO}, _media(), transcript, _review(),
    )
    assert passed["status"] == "recommended" and passed["total_score"] >= 80

    failed_dimension = evaluate_video(
        question, {"video_id": KNOWN_VIDEO}, _media(), transcript,
        _review(scores={"explanation_quality": 5}),
    )
    assert failed_dimension["status"] == "rejected"
    assert failed_dimension["dimensions"]["explanation_quality"]["status"] == "failed"

    no_transcript = evaluate_video(
        question, {"video_id": KNOWN_VIDEO}, _media(), None, _review(),
    )
    assert no_transcript["status"] == "unverified"
    assert no_transcript["confidence"] == "low"

    no_media = evaluate_video(
        question, {"video_id": KNOWN_VIDEO}, None, transcript, _review(),
    )
    assert no_media["status"] == "unverified"
    assert no_media["dimensions"]["audio_clarity"]["status"] == "unverified"

    low_confidence = evaluate_video(
        question, {"video_id": KNOWN_VIDEO}, _media(), transcript, _review(confidence="low"),
    )
    assert low_confidence["status"] == "manual_review"

    wrong_subject = evaluate_video(
        question, {"video_id": KNOWN_VIDEO}, _media(), transcript,
        _review(flags={"wrong_subject_context": True}),
    )
    assert wrong_subject["status"] == "rejected"
    assert "wrong_subject_context" in wrong_subject["mandatory_rejections"]


def test_is_recommended_candidate_requires_all_checks_transcript_and_confidence():
    good = _decision("recommended", 92, confidence="high")
    assert is_recommended_candidate(good, {"text": "transcript text", "word_count": 2})
    assert not is_recommended_candidate(good, {"text": "", "word_count": 0})
    assert not is_recommended_candidate(_decision("recommended", 92, confidence="low"),
                                        {"text": "x", "word_count": 1})
    assert not is_recommended_candidate(
        _decision("recommended", 92, mandatory=["wrong_subject_context"]),
        {"text": "x", "word_count": 1},
    )
    assert not is_recommended_candidate(
        _decision("recommended", 92, unresolved=["question_relevance"]),
        {"text": "x", "word_count": 1},
    )
    assert not is_recommended_candidate(
        _decision("manual_review", 92), {"text": "x", "word_count": 1},
    )


# ---------------------------------------------------------------------------
# Discovery / pipeline regressions
# ---------------------------------------------------------------------------


def _candidate(vid, title="Load balancing in distributed systems lecture", *, duration=500,
               channel="Channel", language="en", description="load balancing distributed environment"):
    return {
        "video_id": vid, "url": f"https://www.youtube.com/watch?v={vid}", "title": title,
        "channel": channel, "language": language, "duration": duration,
        "availability": "available", "description_excerpt": description,
    }


def test_replace_known_negative_example_end_to_end_evidence(tmp_path, monkeypatch):
    mapping = {
        str(KNOWN_QID): {"url": f"https://www.youtube.com/watch?v={KNOWN_VIDEO}",
                          "title": "Load balancing methods | BML |SNS INSTITUTIONS", "channel": "GOWTHAM",
                          "topic": KNOWN_TEXT},
    }
    pipe, run = _make(tmp_path, mapping, [_question()], states={44: "manual_review"})
    # Seed the existing media/transcript evidence directly in the run DB.
    conn = sqlite3.connect(run / "quality.sqlite")
    conn.execute(
        "INSERT OR REPLACE INTO media(video_id,status,media_json,frames_json,error,analyzed_at) VALUES(?,?,?,?,?,?)",
        (KNOWN_VIDEO, "analyzed", json.dumps(_media(audio_status="failed", visual_status="failed", unreadable=True)),
         "[]", None, "2026-12-28T00:00:00Z"),
    )
    conn.execute(
        "INSERT OR REPLACE INTO transcripts(video_id,status,language,source,text,sha256,word_count,error,fetched_at) "
        "VALUES(?,?,?,?,?,?,?,?,?)",
        (KNOWN_VIDEO, "available", "en", "captions", "queue consumers analytics", "h", 3, None, "2026-12-28T00:00:00Z"),
    )
    conn.commit(); conn.close()
    alternatives = [_candidate("bbbbbbbbbbb"), _candidate("ccccccccccc"), _candidate("ddddddddddd")]
    calls = []
    class FakeAPI:
        def __init__(self, db, key, budget): pass
        def search(self, query, language):
            calls.append((query, language))
            return [dict(c) for c in alternatives]
    monkeypatch.setattr(qp, "YouTubeDataAPI", FakeAPI)
    decisions = {
        KNOWN_VIDEO: _decision("rejected", 41.86, mandatory=["wrong_subject_context"], dims_failed=["academic_accuracy"]),
        "bbbbbbbbbbb": _decision("rejected", 55, mandatory=["unintelligible_audio"]),
        "ccccccccccc": _decision("rejected", 60, mandatory=["academically_incorrect"]),
        "ddddddddddd": _decision("recommended", 89, confidence="high"),
    }
    def fake_analyze(vid, question, **kwargs):
        d = decisions[vid]
        conn2 = sqlite3.connect(run / "quality.sqlite")
        if vid != KNOWN_VIDEO:
            conn2.execute(
                "INSERT OR REPLACE INTO transcripts(video_id,status,language,source,text,sha256,word_count,error,fetched_at) "
                "VALUES(?,?,?,?,?,?,?,?,?)",
                (vid, "available", "en", "captions", "load balancing lecture text", str(vid), 5, None, "2026-12-28T00:00:00Z"),
            )
            conn2.commit()
        conn2.close()
        return {"video_id": vid, "question_id": question["id"], "status": d["status"],
                "total_score": d["total_score"], "decision": d}
    monkeypatch.setattr(pipe, "analyze_video", fake_analyze)
    monkeypatch.setattr(qp, "is_recommended_candidate",
                        lambda d, t: d.get("status") == "recommended" and float(d.get("total_score") or 0) >= 80)
    item = pipe.replace(KNOWN_QID, max_queries=3, max_candidates=5)
    assert item["question_id"] == KNOWN_QID
    assert item["question_integrity"] == "manual_review"
    assert item["requires_admin_approval"] is True
    assert item["existing_video"]["video_id"] == KNOWN_VIDEO
    assert item["decision"] == "replace" and item["status"] == "pending"
    assert item["proposed_video"]["video_id"] == "ddddddddddd"
    assert item["proposed_video"]["total_score"] == 89
    assert item["proposed_evidence"]["transcript_word_count"] == 5
    assert len(item["candidate_summary"]) == 3
    assert {c["video_id"] for c in item["candidate_summary"]} == {"bbbbbbbbbbb", "ccccccccccc", "ddddddddddd"}
    assert any(c["status"] == "recommended" and c["total_score"] == 89 for c in item["candidate_summary"])
    assert len([c for c in item["candidate_summary"] if c["status"] == "rejected"]) == 2
    # Top-level verification fields describe the proposed replacement.
    assert item["teaching_quality"]["status"] == "recommended"
    assert item["rejection_reasons"] == []
    assert item["unresolved_checks"] == []
    # Existing rejected video evidence is retained separately.
    existing_ev = item["existing_evidence"]
    assert "wrong_subject_context" in existing_ev["rejection_reasons"]
    assert existing_ev["audio_evidence"]["integrated_lufs"] == -20.0
    assert existing_ev["visual_evidence"]["unreadable_teaching_material"] is True
    assert existing_ev["academic_relevance"]["status"] == "failed"
    assert len([lang for _, lang in calls if lang == "ml"]) >= 1
    assert len([lang for _, lang in calls if lang == "en"]) >= 1
    assert len(_rows(run, "candidate_runs")) == 3
    # Manual-review question cannot be applied without integrity override; with
    # override the apply path writes a backup, history and verified overlay.
    legacy = tmp_path / "legacy.json"
    legacy.write_text(json.dumps({"videos": {str(KNOWN_QID): {
        "url": f"https://www.youtube.com/watch?v={KNOWN_VIDEO}",
        "title": "Old", "channel": "GOWTHAM",
    }}}), encoding="utf-8")
    overlay = tmp_path / "overlay.json"
    overlay.write_text(json.dumps({"videos": {}}), encoding="utf-8")
    overlay_original = overlay.read_bytes()
    legacy_doc = json.loads(legacy.read_text(encoding="utf-8"))
    overlay_doc = json.loads(overlay.read_text(encoding="utf-8"))
    errors = aqr.validate_item(item, legacy_doc, overlay_doc)
    assert any("question_integrity" in error for error in errors)
    assert aqr.validate_item(item, legacy_doc, overlay_doc, override_integrity=True) == []
    applied = aqr.apply_item(
        run / "review_queue.json", item["id"], overlay_path=overlay, legacy_path=legacy,
        history_paths=[tmp_path / "history.jsonl"], backup_dir=tmp_path / "backups",
        override_integrity=True,
    )
    assert applied["applied"] is True and Path(applied["backup"]).read_bytes() == overlay_original
    saved_overlay = json.loads(overlay.read_text(encoding="utf-8"))
    assert saved_overlay["videos"][str(KNOWN_QID)]["video"]["url"].endswith("ddddddddddd")
    history_rows = [json.loads(line) for line in (tmp_path / "history.jsonl").read_text().splitlines()]
    assert history_rows[0]["old_video_id"] == KNOWN_VIDEO
    assert history_rows[0]["new_video_id"] == "ddddddddddd"
    rolled = aqr.rollback(applied["backup"], overlay, [tmp_path / "history.jsonl"])
    assert rolled["rolled_back"] is True
    assert overlay.read_bytes() == overlay_original
    pipe.close()


def test_replace_no_candidates_queues_reject_without_proposal(tmp_path, monkeypatch):
    mapping = {str(KNOWN_QID): {"url": f"https://www.youtube.com/watch?v={KNOWN_VIDEO}",
                                "title": "Old", "channel": "Ch", "topic": KNOWN_TEXT}}
    pipe, run = _make(tmp_path, mapping, [_question()], states={44: "verified"})
    class EmptyAPI:
        def __init__(self, db, key, budget): pass
        def search(self, query, language): return []
    monkeypatch.setattr(qp, "YouTubeDataAPI", EmptyAPI)
    decisions = {KNOWN_VIDEO: _decision("rejected", 41.86, mandatory=["wrong_subject_context"])}
    def fake_analyze(vid, question, **kwargs):
        d = decisions[vid]
        return {"video_id": vid, "question_id": question["id"], "status": d["status"],
                "total_score": d["total_score"], "decision": d}
    monkeypatch.setattr(pipe, "analyze_video", fake_analyze)
    item = pipe.replace(KNOWN_QID, max_queries=2, max_candidates=4)
    assert item["proposed_video"] is None
    assert item["candidate_summary"] == []
    assert item["decision"] == "reject" and item["status"] == "pending"
    assert "wrong_subject_context" in item["rejection_reasons"]
    assert _rows(run, "candidate_runs") == []
    assert _rows(run, "review_queue")[0]["status"] == "pending"
    pipe.close()


def test_replace_api_error_falls_back_to_local_cache(tmp_path, monkeypatch):
    mapping = {str(KNOWN_QID): {"url": f"https://www.youtube.com/watch?v={KNOWN_VIDEO}",
                                "title": "Old", "channel": "Ch", "topic": KNOWN_TEXT}}
    cached = [{"video_id": "eeeeeeeeeee", "title": "Load balancing in distributed systems",
               "channel": "Trusted Channel", "duration": 620, "language": "en",
               "availability": "available", "description_excerpt": "load balancing distributed environment"}]
    pipe, run = _make(tmp_path, mapping, [_question()], states={44: "verified"}, cache_records=cached)
    class RateLimitedAPI:
        def __init__(self, db, key, budget): pass
        def search(self, query, language): raise ValueError("YouTube API is waiting for its persisted rate-limit retry window")
    monkeypatch.setattr(qp, "YouTubeDataAPI", RateLimitedAPI)
    decisions = {
        KNOWN_VIDEO: _decision("rejected", 30, mandatory=["wrong_subject_context"]),
        "eeeeeeeeeee": _decision("recommended", 88, confidence="high"),
    }
    def fake_analyze(vid, question, **kwargs):
        d = decisions[vid]
        return {"video_id": vid, "question_id": question["id"], "status": d["status"],
                "total_score": d["total_score"], "decision": d}
    monkeypatch.setattr(pipe, "analyze_video", fake_analyze)
    monkeypatch.setattr(qp, "is_recommended_candidate",
                        lambda d, t: d.get("status") == "recommended" and float(d.get("total_score") or 0) >= 80)
    item = pipe.replace(KNOWN_QID, max_queries=2, max_candidates=4)
    assert item["proposed_video"]["video_id"] == "eeeeeeeeeee"
    assert item["discovery_errors"]
    assert item["candidate_summary"][0]["discovery_source"] == "local_cache"
    pipe.close()


def test_replace_skips_processing_corrupted_paper(tmp_path):
    mapping = {str(KNOWN_QID): {"url": f"https://www.youtube.com/watch?v={KNOWN_VIDEO}",
                                "title": "Old", "channel": "Ch", "topic": KNOWN_TEXT}}
    pipe, run = _make(tmp_path, mapping, [_question()], states={44: "processing"})
    with pytest.raises(ValueError, match="skipped"):
        pipe.replace(KNOWN_QID)
    guards = _rows(run, "guard")
    assert len(guards) == 1 and "processing" in guards[0]["reason"]
    pipe.close()


def test_batch_mappings_assesses_per_question_and_prioritizes_reports(tmp_path, monkeypatch):
    mapping = {
        "1": {"url": "https://www.youtube.com/watch?v=aaaaaaaaaaa", "topic": "t1"},
        "2": {"url": "https://www.youtube.com/watch?v=aaaaaaaaaaa", "topic": "t1"},
        "3": {"url": "https://www.youtube.com/watch?v=bbbbbbbbbbb", "topic": "t2"},
        "4": {"url": "https://www.youtube.com/watch?v=ccccccccccc", "topic": "t3"},
    }
    questions = [
        _question(1, paper=1, total=0, text="Explain deadlock detection"),
        _question(2, paper=1, total=3, text="Explain leader election"),
        _question(3, paper=2, total=0, text="Explain load balancing"),
        _question(4, paper=3, total=0, text="Explain concurrency control"),
    ]
    pipe, run = _make(tmp_path, mapping, questions, states={1: "verified", 2: "verified", 3: "processing"})
    calls = []
    def fake_analyze(vid, question, **kwargs):
        calls.append((vid, question["id"]))
        conn = sqlite3.connect(run / "quality.sqlite")
        conn.execute(
            "INSERT OR REPLACE INTO evaluations(video_id,question_id,question_hash,decision_json,status,total_score,confidence,updated_at) "
            "VALUES(?,?,?,?,?,?,?,?)",
            (vid, int(question["id"]), "h", json.dumps({"status": "rejected"}), "rejected", 20, "high", "2026-12-28T00:00:00Z"),
        )
        conn.commit(); conn.close()
        return {"video_id": vid, "question_id": question["id"], "status": "rejected", "total_score": 20,
                "decision": _decision("rejected", 20, mandatory=["wrong_subject_context"])}
    monkeypatch.setattr(pipe, "analyze_video", fake_analyze)
    counts = pipe.batch_mappings(limit=5, priority="reported")
    # Reported mapping first (video a / q2), then other mapping on same video (q1),
    # then next highest-priority unguarded mapping. Processing paper is skipped.
    assert calls[0] == ("aaaaaaaaaaa", 2)
    assert ("aaaaaaaaaaa", 1) in calls
    assert ("bbbbbbbbbbb", 3) in calls
    assert not any(qid == 4 for _, qid in calls)
    assert counts["processed"] == 3 and counts["rejected"] == 3
    assert counts["skipped"] >= 1
    again = pipe.batch_mappings(limit=5, priority="reported")
    assert again["processed"] == 0
    pipe.close()


def test_sync_merges_verified_overlay_replacement_without_touching_legacy(tmp_path):
    mapping = {str(KNOWN_QID): {"url": f"https://www.youtube.com/watch?v={KNOWN_VIDEO}",
                                "title": "Old", "channel": "Ch", "topic": KNOWN_TEXT}}
    overlay = {"videos": {str(KNOWN_QID): {
        "status": "verified",
        "video": {"url": "https://www.youtube.com/watch?v=fffffffffff", "title": "New", "channel": "NewCh"},
    }}}
    pipe, run = _make(tmp_path, mapping, [_question()], states={44: "verified"}, overlay=overlay)
    row = _rows(run, "mappings")[0]
    assert row["video_id"] == "fffffffffff" and row["title"] == "New"
    assert row["topic"] == KNOWN_TEXT  # topic preserved from legacy record
    legacy = json.loads((tmp_path / "maps.json").read_text(encoding="utf-8"))
    assert legacy[str(KNOWN_QID)]["url"].endswith(KNOWN_VIDEO)
    pipe.close()


def test_student_video_report_categories_are_persisted_and_prioritized(tmp_path, monkeypatch):
    mapping = {
        "1": {"url": "https://www.youtube.com/watch?v=aaaaaaaaaaa", "topic": "t1"},
        "2": {"url": "https://www.youtube.com/watch?v=bbbbbbbbbbb", "topic": "t2"},
    }
    q_reported = _question(1, paper=1, total=3, text="Explain load balancing")
    q_reported["report_counts"] = {"video_wrong_topic": 2, "video_poor_audio": 1}
    q_plain = _question(2, paper=1, total=0, text="Explain deadlock")
    pipe, run = _make(tmp_path, mapping, [q_reported, q_plain], states={1: "verified"})
    stored = {r["id"]: r for r in _rows(run, "questions")}
    assert stored[1]["report_total"] == 3
    assert json.loads(stored[1]["report_counts_json"])["video_wrong_topic"] == 2
    order = []
    def fake_analyze(vid, question, **kwargs):
        order.append(question["id"])
        return {"video_id": vid, "question_id": question["id"], "status": "rejected",
                "total_score": 10, "decision": _decision("rejected", 10)}
    monkeypatch.setattr(pipe, "analyze_video", fake_analyze)
    pipe.batch_mappings(limit=1, priority="reported")
    assert order == [1]
    pipe.close()


def test_persisted_ytdlp_backoff_stops_before_calling_ytdlp(tmp_path, monkeypatch):
    mapping = {str(KNOWN_QID): {"url": f"https://www.youtube.com/watch?v={KNOWN_VIDEO}",
                                "title": "Old", "channel": "Ch", "topic": KNOWN_TEXT}}
    pipe, run = _make(tmp_path, mapping, [_question()], states={44: "verified"})
    question = pipe._get_question(KNOWN_QID)
    pipe._mark_ytdlp_rate_limited("ERROR: Unable to download video subtitles ... HTTP Error 429")
    called = []
    monkeypatch.setattr(qp, "fetch_captions", lambda *a, **k: called.append("captions"))
    monkeypatch.setattr(qp, "fetch_media", lambda *a, **k: called.append("media"))
    with pytest.raises(RateLimited, match="persisted backoff"):
        pipe.analyze_video("bbbbbbbbbbb", question)
    assert called == []
    pipe.close()


def test_cached_transcript_reused_during_caption_backoff(tmp_path, monkeypatch):
    mapping = {"2": {"url": "https://www.youtube.com/watch?v=bbbbbbbbbbb",
                     "title": "Manchester encoding", "channel": "Ch", "topic": "Manchester"}}
    pipe, run = _make(tmp_path, mapping, [_question(2, paper=1, text="Draw differential Manchester encoding")],
                      states={1: "verified"})
    conn = sqlite3.connect(run / "quality.sqlite")
    conn.execute(
        "INSERT OR REPLACE INTO transcripts(video_id,status,language,source,text,sha256,word_count,error,fetched_at) "
        "VALUES(?,?,?,?,?,?,?,?,?)",
        ("bbbbbbbbbbb", "available", "en", "captions", "Manchester encoding lecture text", "h", 4, None, "2026-12-28T00:00:00Z"),
    )
    conn.commit(); conn.close()
    pipe._mark_ytdlp_rate_limited("HTTP Error 429", scope="caption")  # only captions are backed off
    calls = {"captions": 0, "media": 0, "review": 0}
    monkeypatch.setattr(qp, "fetch_captions", lambda *a, **k: calls.__setitem__("captions", calls["captions"] + 1))
    def fake_media(video_id, dest_dir, max_height=720, timeout=420):
        calls["media"] += 1
        p = Path(dest_dir) / "media.mp4"; p.write_bytes(b"x"); return p
    monkeypatch.setattr(qp, "fetch_media", fake_media)
    monkeypatch.setattr(qp, "analyze_media", lambda path, **k: _media())
    def fake_review(*args, **kwargs):
        calls["review"] += 1
        return {"review": {"confidence": "high", "flags": {}}, "usage": {}, "attempts": 1}
    monkeypatch.setattr(qp, "review_teaching", fake_review)
    monkeypatch.setattr(qp, "evaluate_video", lambda *a, **k: _decision("recommended", 90))
    question = pipe._get_question(2)
    summary = pipe.analyze_video("bbbbbbbbbbb", question)
    assert calls == {"captions": 0, "media": 1, "review": 1}
    assert summary["transcript_status"] == "available"
    assert summary["status"] == "recommended"
    pipe.close()


def test_batch_mappings_rate_limit_checkpoints_and_stops(tmp_path, monkeypatch):
    mapping = {str(i): {"url": f"https://www.youtube.com/watch?v={i:011d}", "topic": "t"}
               for i in range(1, 4)}
    questions = [_question(i, paper=1, total=4 - i, text=f"Explain topic {i}") for i in range(1, 4)]
    pipe, run = _make(tmp_path, mapping, questions, states={1: "verified"})
    def fake_analyze(vid, question, **kwargs):
        raise RateLimited("yt-dlp rate limit")
    monkeypatch.setattr(pipe, "analyze_video", fake_analyze)
    counts = pipe.batch_mappings(limit=3)
    assert counts["processed"] == 0 and counts["stop_reason"].startswith("rate_limited")
    pipe.close()
