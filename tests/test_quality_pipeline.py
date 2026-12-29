import json
import sqlite3
from pathlib import Path
import audit.quality_pipeline as qp
from audit.deepseek_quality_review import ReviewUnavailable
from audit.quality_pipeline import QualityPipeline
from audit.video_quality_worker import RateLimited

VID = "aaaaaaaaaaa"

def _question(qid, paper=1, total=0, counts=None, topic="Load balancing", text="Explain load balancing in distributed systems"):
    return {"id": qid, "question_text": text, "paper_id": paper, "module_number": 2, "topic": topic,
            "marks": 7, "subject_code": "CST402", "subject_name": "Distributed Computing",
            "module_title": "Distributed Systems", "report_counts": counts or {}, "report_total": total}

def _make(tmp_path, mapping, questions, states=None, cache_records=None):
    run = tmp_path / "run"
    maps = tmp_path / "maps.json"; maps.write_text(json.dumps(mapping), encoding="utf-8")
    cache = tmp_path / "cache.jsonl"; cache.write_text("\n".join(json.dumps(r) for r in (cache_records or [])), encoding="utf-8")
    trusted = tmp_path / "trusted.json"; trusted.write_text(json.dumps({"channels": ["Trusted Channel"]}), encoding="utf-8")
    state = tmp_path / "state"; state.mkdir(exist_ok=True)
    for paper, status in (states or {}).items():
        (state / f"{paper}.json").write_text(json.dumps({"status": status}), encoding="utf-8")
    pipe = QualityPipeline(run, mappings_path=maps, state_dir=state, video_cache_path=cache,
                           trusted_path=trusted, temp_base=tmp_path / "temp", api_key="test")
    pipe.sync(questions=questions)
    return pipe, run

def _rows(run, table):
    conn = sqlite3.connect(run / "quality.sqlite"); conn.row_factory = sqlite3.Row
    try:
        return [dict(r) for r in conn.execute(f"SELECT * FROM {table}").fetchall()]
    finally:
        conn.close()

def test_sync_questions_integrity_and_idempotent(tmp_path):
    mapping = {
        "101": {"url": "https://www.youtube.com/watch?v=aaaaaaaaaaa", "title": "Map title", "channel": "Map Channel", "topic": "Load balancing"},
        "102": {"url": "https://youtu.be/bbbbbbbbbbb", "title": "Second", "channel": "Ch2", "topic": "Scheduling"},
    }
    cache = [{"video_id": VID, "title": "Cache title", "channel": "Cache Channel", "duration": 500,
              "availability": "available", "description_excerpt": "desc", "subtitle_tracks_detected": ["en"]}]
    questions = [_question(101, paper=10, total=2, counts={"video_poor_audio": 2}),
                 _question(102, paper=11, total=1, counts={"video_broken_link": 1}),
                 _question(103, paper=12)]
    pipe, run = _make(tmp_path, mapping, [], states={10: "verified", 11: "manual_review", 12: "failed"}, cache_records=cache)
    res = pipe.sync(questions=questions)
    assert res == {"mappings": 2, "questions": 3}
    assert len(_rows(run, "mappings")) == 2
    qrows = {r["id"]: r for r in _rows(run, "questions")}
    assert qrows[101]["question_integrity"] == "verified"
    assert qrows[101]["ok_for_evaluation"] == 1 and qrows[101]["requires_admin_approval"] == 0
    assert qrows[102]["question_integrity"] == "manual_review"
    assert qrows[102]["requires_admin_approval"] == 1 and qrows[102]["ok_for_evaluation"] == 1
    assert qrows[103]["question_integrity"] == "unverified" and qrows[103]["ok_for_evaluation"] == 0
    assert qrows[101]["question_hash"] and qrows[101]["report_total"] == 2
    assert json.loads(qrows[101]["report_counts_json"])["video_poor_audio"] == 2
    reports = {r["question_id"]: r for r in _rows(run, "question_reports")}
    assert reports[102]["total"] == 1 and len(reports) == 3
    videos = {r["video_id"]: r for r in _rows(run, "videos")}
    assert videos[VID]["title"] == "Map title" and videos[VID]["duration"] == 500
    assert "subtitle_tracks_detected" in videos[VID]["metadata_json"]
    assert pipe.sync(questions=questions) == {"mappings": 2, "questions": 3}
    assert len(_rows(run, "mappings")) == 2 and len(_rows(run, "questions")) == 3
    assert len(_rows(run, "question_reports")) == 3
    pipe.close()

def test_analyze_video_persists_reuses_and_cleans_temp(tmp_path, monkeypatch):
    pipe, run = _make(tmp_path, {"201": {"url": f"https://www.youtube.com/watch?v={VID}", "title": "Lecture",
                                        "channel": "Ch", "topic": "Load balancing"}},
                      [_question(201)], states={1: "verified"})
    question = pipe._get_question(201)
    frames = []
    for i in range(5):
        p = tmp_path / f"src_{i}.jpg"; p.write_bytes(b"jpg"); frames.append(str(p))
    media = {"probe": {"width": 1280, "height": 720}, "audio": {"status": "passed"},
             "visual": {"status": "passed", "evidence_frames": list(frames)}}
    seen = {"fetch_media": 0, "captions": 0, "analyze": 0, "review": 0, "evaluate": 0}; temp_media = []
    def fake_captions(video_id, dest_dir, timeout=120):
        seen["captions"] += 1
        return {"text": "load balancing lecture text", "language": "en", "source": "captions",
                "caption_kind": "auto", "word_count": 4, "sha256": "abc"}
    def fake_media(video_id, dest_dir, max_height=720, timeout=420):
        seen["fetch_media"] += 1; p = Path(dest_dir) / "media.mp4"; p.write_bytes(b"video"); temp_media.append(p); return p
    def fake_analyze(path, sample_count=12, max_height=720):
        seen["analyze"] += 1; return json.loads(json.dumps(media))
    def fake_review(question, video, media, transcript_text, frame_files, **kwargs):
        seen["review"] += 1
        return {"review": {"confidence": "high", "summary": "good"}, "usage": {"tokens_in": 5}, "attempts": 1}
    decision = {"status": "recommended", "total_score": 88, "confidence": "high",
                "dimensions": {"academic_accuracy": {"status": "passed", "score": 18}},
                "mandatory_rejections": [], "unresolved_checks": []}
    def fake_eval(question, video, media, transcript, review):
        seen["evaluate"] += 1; return dict(decision)
    monkeypatch.setattr(qp, "fetch_captions", fake_captions)
    monkeypatch.setattr(qp, "fetch_media", fake_media)
    monkeypatch.setattr(qp, "analyze_media", fake_analyze)
    monkeypatch.setattr(qp, "review_teaching", fake_review)
    monkeypatch.setattr(qp, "evaluate_video", fake_eval)
    summary = pipe.analyze_video(VID, question)
    assert summary["status"] == "recommended" and summary["total_score"] == 88
    assert seen == {"fetch_media": 1, "captions": 1, "analyze": 1, "review": 1, "evaluate": 1}
    assert not temp_media[0].exists() and not (tmp_path / "temp" / VID).exists()
    assert _rows(run, "media")[0]["status"] == "analyzed"
    assert _rows(run, "transcripts")[0]["status"] == "available"
    assert json.loads(_rows(run, "reviews")[0]["review_json"])["summary"] == "good"
    assert _rows(run, "evaluations")[0]["status"] == "recommended"
    stored_media = json.loads(_rows(run, "media")[0]["media_json"])
    stored_frames = stored_media["visual"]["evidence_frames"]
    assert len(stored_frames) == 4 and len(stored_media["visual"]["source_evidence_frames"]) == 5
    assert all((run / p).is_file() for p in stored_frames)
    assert len(list((run / "evidence" / VID).glob("frame_*.jpg"))) == 4
    again = pipe.analyze_video(VID, question)
    assert again["status"] == "recommended"
    assert seen["review"] == 1 and seen["fetch_media"] == 1 and seen["evaluate"] == 1
    pipe.close()

def test_analyze_video_review_unavailable_stores_failure(tmp_path, monkeypatch):
    pipe, run = _make(tmp_path, {"301": {"url": f"https://www.youtube.com/watch?v={VID}", "title": "Lecture",
                                        "channel": "Ch", "topic": "Load balancing"}}, [_question(301)])
    question = pipe._get_question(301)
    monkeypatch.setattr(qp, "fetch_captions", lambda *a, **k: {"text": "some text", "language": "en",
                        "source": "captions", "caption_kind": "auto", "word_count": 2, "sha256": "x"})
    def fake_media(video_id, dest_dir, max_height=720, timeout=420):
        p = Path(dest_dir) / "m.mp4"; p.write_bytes(b"x"); return p
    monkeypatch.setattr(qp, "fetch_media", fake_media)
    monkeypatch.setattr(qp, "analyze_media", lambda path, **k: {"probe": {}, "audio": {}, "visual": {"evidence_frames": []}})
    calls = {"review": 0}
    def fail_review(*a, **k):
        calls["review"] += 1; raise ReviewUnavailable("model down")
    monkeypatch.setattr(qp, "review_teaching", fail_review)
    monkeypatch.setattr(qp, "evaluate_video", lambda *a, **k: {
        "status": "unverified", "total_score": 41, "dimensions": {}, "confidence": "low",
        "mandatory_rejections": [], "unresolved_checks": ["academic_accuracy"]})
    summary = pipe.analyze_video(VID, question)
    assert calls["review"] == 1 and summary["review_status"] == "failed" and summary["status"] == "unverified"
    assert _rows(run, "evaluations")[0]["status"] == "unverified"
    assert _rows(run, "videos")[0]["review_status"] == "failed"
    pipe.close()

def test_analyze_video_deterministic_gate_skips_model_call_only_without_evidence(tmp_path, monkeypatch):
    pipe, run = _make(tmp_path, {"311": {"url": f"https://www.youtube.com/watch?v={VID}",
                                         "title": "Lecture", "channel": "Ch", "topic": "Load balancing"}},
                      [_question(311)], states={1: "verified"})
    question = pipe._get_question(311)
    monkeypatch.setattr(qp, "fetch_captions", lambda *a, **k: None)
    def fake_media(video_id, dest_dir, max_height=720, timeout=420):
        p = Path(dest_dir) / "m.mp4"; p.write_bytes(b"x"); return p
    monkeypatch.setattr(qp, "fetch_media", fake_media)
    monkeypatch.setattr(qp, "analyze_media", lambda path, **k: {
        "probe": {"width": 1280, "height": 720},
        "audio": {"status": "failed", "unintelligible": False, "metrics": {}},
        "visual": {"status": "passed", "evidence_frames": []},
    })
    calls = {"review": 0}
    def must_not_call(*a, **k):
        calls["review"] += 1
        raise AssertionError("model review must not run without transcript evidence")
    monkeypatch.setattr(qp, "review_teaching", must_not_call)
    monkeypatch.setattr(qp, "evaluate_video", lambda *a, **k: {
        "status": "unverified", "total_score": 0, "dimensions": {}, "confidence": "low",
        "mandatory_rejections": [], "unresolved_checks": ["academic_accuracy"]})
    summary = pipe.analyze_video(VID, question, deterministic_gate=True)
    assert calls["review"] == 0
    assert summary["review_status"] == "skipped_transcript_unavailable"
    assert summary["status"] == "unverified"
    assert _rows(run, "evaluations")[0]["status"] == "unverified"
    pipe.close()


def test_replace_selects_best_and_writes_queue(tmp_path, monkeypatch):
    mapping = {
        "401": {"url": "https://www.youtube.com/watch?v=ccccccccccc", "title": "Current", "channel": "Ch", "topic": "Load balancing"},
        "402": {"url": "https://www.youtube.com/watch?v=hhhhhhhhhhh", "title": "Current2", "channel": "Ch", "topic": "Load balancing"},
    }
    pipe, run = _make(tmp_path, mapping, [_question(401), _question(402)], states={1: "verified"})
    cands = [
        {"video_id": "ddddddddddd", "title": "Load balancing lecture", "channel": "Trusted Channel", "language": "en",
         "availability": "available", "duration": 400, "description_excerpt": "load balancing distributed systems lecture"},
        {"video_id": "eeeeeeeeeee", "title": "Load balancing lecture", "channel": "Other", "language": "en",
         "availability": "available", "duration": 410, "description_excerpt": "load balancing distributed systems lecture"},
        {"video_id": "fffffffffff", "title": "Load balancing lecture", "channel": "Other", "language": "en",
         "availability": "available", "duration": 420, "description_excerpt": "load balancing distributed systems lecture"},
        {"video_id": "ggggggggggg", "title": "Load balancing lecture", "channel": "Other", "language": "en",
         "availability": "available", "duration": 430, "description_excerpt": "load balancing distributed systems lecture"},
    ]
    api_calls = []
    class FakeAPI:
        def __init__(self, db, key, budget): self.db, self.key, self.budget = db, key, budget
        def search(self, query, language):
            api_calls.append((query, language)); return [dict(c) for c in cands]
    monkeypatch.setattr(qp, "YouTubeDataAPI", FakeAPI)
    def dec(status, score, mandatory=None, unresolved=None, confidence="medium"):
        return {"status": status, "total_score": score, "confidence": confidence,
                "dimensions": {"academic_accuracy": {"status": "failed" if mandatory else "passed", "score": 10},
                               "explanation_quality": {"status": "failed" if status == "rejected" else "passed", "score": 5}},
                "mandatory_rejections": mandatory or [], "unresolved_checks": unresolved or []}
    decisions = {"ccccccccccc": dec("rejected", 35, ["unintelligible_audio"]),
                 "hhhhhhhhhhh": dec("rejected", 30, ["academically_incorrect"]),
                 "ddddddddddd": dec("recommended", 88, confidence="high"),
                 "eeeeeeeeeee": dec("rejected", 50, ["academically_incorrect"], confidence="high"),
                 "fffffffffff": dec("unverified", 60, unresolved=["academic_accuracy"]),
                 "ggggggggggg": dec("rejected", 40, ["wrong_subject_context"])}
    state = {"no_best": False}
    def fake_analyze(vid, question, **kwargs):
        if state["no_best"] and vid not in ("ccccccccccc", "hhhhhhhhhhh"):
            d = dec("rejected", 45, ["academically_incorrect"])
        else: d = decisions[vid]
        return {"video_id": vid, "question_id": question["id"], "status": d["status"], "total_score": d["total_score"],
                "media_status": "analyzed", "transcript_status": "available", "review_status": "available", "decision": d}
    monkeypatch.setattr(pipe, "analyze_video", fake_analyze)
    monkeypatch.setattr(qp, "is_recommended_candidate", lambda d, t: d.get("status") == "recommended" and float(d.get("total_score") or 0) >= 80)
    item = pipe.replace(401, max_queries=2, max_candidates=4)
    assert item["decision"] == "replace" and item["status"] == "pending"
    assert item["proposed_video"]["video_id"] == "ddddddddddd" and item["proposed_video"]["total_score"] == 88
    assert len(item["candidate_summary"]) == 4
    assert len([c for c in item["candidate_summary"] if c["status"] == "recommended"]) == 1
    assert [lang for _, lang in api_calls] == ["en", "ml"] and len(api_calls) == 2
    queue_path = run / "review_queue.json"
    queue_data = json.loads(queue_path.read_text(encoding="utf-8"))
    assert queue_data["items"][0]["id"] == item["id"] and queue_data["items"][0]["status"] == "pending"
    assert len(_rows(run, "candidate_runs")) == 4
    state["no_best"] = True
    item2 = pipe.replace(402, max_queries=2, max_candidates=4)
    assert item2["decision"] == "reject" and item2["status"] == "pending" and item2["proposed_video"] is None
    assert len(json.loads(queue_path.read_text(encoding="utf-8"))["items"]) == 2
    pipe.close()

def test_batch_order_dedupe_limit_and_rate_limit_stop(tmp_path, monkeypatch):
    mapping = {
        "1": {"url": "https://www.youtube.com/watch?v=aaaaaaaaaaa", "topic": "Load balancing"},
        "2": {"url": "https://www.youtube.com/watch?v=bbbbbbbbbbb", "topic": "Load balancing"},
        "3": {"url": "https://www.youtube.com/watch?v=ccccccccccc", "topic": "Load balancing"},
        "4": {"url": "https://www.youtube.com/watch?v=bbbbbbbbbbb", "topic": "Load balancing"},
    }
    qs = [_question(1, total=5), _question(2, total=4), _question(3, total=8), _question(4, total=3)]
    pipe, run = _make(tmp_path, mapping, qs)
    calls = []; mode = {"rate": False}
    statuses = {"ccccccccccc": "recommended", "bbbbbbbbbbb": "rejected", "aaaaaaaaaaa": "unverified"}
    def fake_analyze(vid, question, **kwargs):
        calls.append((vid, question["id"]))
        if mode["rate"]: raise RateLimited("yt-dlp rate limit")
        st = statuses[vid]
        return {"video_id": vid, "question_id": question["id"], "status": st, "total_score": 50,
                "media_status": "analyzed", "transcript_status": "available", "review_status": "available", "decision": {"status": st}}
    monkeypatch.setattr(pipe, "analyze_video", fake_analyze)
    counts = pipe.batch(limit=2, priority="reported")
    assert calls == [("ccccccccccc", 3), ("bbbbbbbbbbb", 2)]
    assert counts == {"processed": 2, "recommended": 1, "rejected": 1, "unverified": 0, "manual_review": 0, "errors": 0, "stop_reason": None}
    mode["rate"] = True
    stopped = pipe.batch(limit=5, priority="reported")
    assert stopped["processed"] == 0 and stopped["stop_reason"].startswith("rate_limited")
    pipe.close()
