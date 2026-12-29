"""API tests for video quality review queue and video error reporting."""

from __future__ import annotations

import json
import sys
from types import SimpleNamespace

from app.models import AdminAuditLog, ErrorReport, Question
from app.routers import video_quality

VIDEO_CATEGORIES = (
    "video_poor_audio",
    "video_unclear_explanation",
    "video_unreadable_writing",
    "video_wrong_topic",
    "video_incorrect_teaching",
    "video_broken_link",
)


def _write_queue(path, items, *, wrap=True):
    path.write_text(
        json.dumps({"generated_at": "2026-01-01T00:00:00+00:00", "items": items}
                   if wrap else items),
        encoding="utf-8",
    )


def _item(item_id, *, status="pending", decision="replace", created_at="2026-01-01T00:00:00+00:00"):
    return {
        "id": item_id,
        "question_id": 644,
        "subject_code": "CST402",
        "subject_name": "Distributed Computing",
        "question_text": "Explain distributed consensus.",
        "decision": decision,
        "status": status,
        "created_at": created_at,
        "proposed_video": {
            "video_id": "abc123",
            "url": "https://www.youtube.com/watch?v=abc123",
            "title": "Consensus lecture",
            "channel": "CS Channel",
        },
        "existing_video": {
            "video_id": "old123",
            "url": "https://www.youtube.com/watch?v=old123",
            "title": "Old lecture",
            "channel": "Old Channel",
        },
    }


# ---------------------------------------------------------------------------
# Student video error reports
# ---------------------------------------------------------------------------


def test_video_report_categories_accept_video_url(
    user_cookie, admin_cookie, db_session, seed
):
    url = "https://www.youtube.com/watch?v=dHmpNRZ2Flo"
    question_id = db_session.query(Question).first().id
    for category in VIDEO_CATEGORIES:
        response = user_cookie.post(
            "/api/error-reports",
            json={
                "question_id": question_id,
                "category": category,
                "description": "Reported from video player: issue",
                "video_url": url,
            },
        )
        assert response.status_code == 200, response.text
        assert response.json()["category"] == category
        assert response.json()["status"] == "open"

    assert db_session.query(ErrorReport).count() == len(VIDEO_CATEGORIES)
    stored = db_session.query(ErrorReport).filter_by(category="video_poor_audio").one()
    assert stored.description == (
        f"Video: {url} | Reported from video player: issue"
    )
    assert stored.status == "open"

    rows = admin_cookie.get("/api/admin/error-reports?category=video_poor_audio").json()
    assert len(rows) == 1
    assert rows[0]["video_url"] == url
    assert rows[0]["description"].startswith(f"Video: {url} | ")
    assert rows[0]["status"] == "open"


def test_video_report_accepts_youtu_be_url(user_cookie, admin_cookie):
    url = "https://youtu.be/abc123"
    response = user_cookie.post(
        "/api/error-reports",
        json={
            "category": "video_broken_link",
            "description": "Reported from video player: Broken link",
            "video_url": url,
        },
    )
    assert response.status_code == 200, response.text
    rows = admin_cookie.get("/api/admin/error-reports").json()
    assert rows[0]["video_url"] == url
    assert rows[0]["description"] == (
        f"Video: {url} | Reported from video player: Broken link"
    )


def test_video_report_rejects_unknown_category_and_bad_url(user_cookie):
    unknown = user_cookie.post(
        "/api/error-reports",
        json={
            "category": "video_unknown_problem",
            "description": "Not valid",
            "video_url": "https://www.youtube.com/watch?v=abc",
        },
    )
    assert unknown.status_code == 422

    bad_url = user_cookie.post(
        "/api/error-reports",
        json={
            "category": "video_poor_audio",
            "description": "Bad URL",
            "video_url": "https://example.com/watch?v=abc",
        },
    )
    assert bad_url.status_code == 422

    too_long = user_cookie.post(
        "/api/error-reports",
        json={
            "category": "video_poor_audio",
            "description": "Too long",
            "video_url": "https://youtu.be/" + "a" * 300,
        },
    )
    assert too_long.status_code == 422


def test_video_report_requires_authentication(client):
    response = client.post(
        "/api/error-reports",
        json={
            "category": "video_poor_audio",
            "description": "Reported from video player: Poor audio",
            "video_url": "https://www.youtube.com/watch?v=abc",
        },
    )
    assert response.status_code == 401


# ---------------------------------------------------------------------------
# Admin video review queue
# ---------------------------------------------------------------------------


def test_admin_video_review_queue_reads_and_filters(
    admin_cookie, tmp_path, monkeypatch
):
    queue_file = tmp_path / "review_queue.json"
    pending = _item("item-pending", status="pending", created_at="2026-01-01T00:00:00+00:00")
    applied = _item("item-applied", status="applied", created_at="2026-01-02T00:00:00+00:00")
    _write_queue(queue_file, [applied, pending])
    monkeypatch.setattr(video_quality, "QUEUE_PATH", queue_file)

    response = admin_cookie.get("/api/admin/video-review-queue")
    assert response.status_code == 200
    items = response.json()
    assert [item["id"] for item in items] == ["item-pending", "item-applied"]

    filtered = admin_cookie.get("/api/admin/video-review-queue?status=applied")
    assert filtered.status_code == 200
    assert [item["id"] for item in filtered.json()] == ["item-applied"]

    pending_only = admin_cookie.get("/api/admin/video-review-queue?status=pending")
    assert [item["id"] for item in pending_only.json()] == ["item-pending"]

    limited = admin_cookie.get("/api/admin/video-review-queue?limit=1")
    assert [item["id"] for item in limited.json()] == ["item-pending"]


def test_admin_video_review_queue_missing_file_and_bare_list(
    admin_cookie, tmp_path, monkeypatch
):
    queue_file = tmp_path / "missing-review_queue.json"
    monkeypatch.setattr(video_quality, "QUEUE_PATH", queue_file)
    assert admin_cookie.get("/api/admin/video-review-queue").json() == []

    _write_queue(queue_file, [_item("bare-1", status="pending")], wrap=False)
    items = admin_cookie.get("/api/admin/video-review-queue").json()
    assert [item["id"] for item in items] == ["bare-1"]


def test_admin_video_review_queue_forbidden_for_non_admin(
    user_cookie, tmp_path, monkeypatch
):
    queue_file = tmp_path / "review_queue.json"
    _write_queue(queue_file, [_item("item-1")])
    monkeypatch.setattr(video_quality, "QUEUE_PATH", queue_file)

    assert user_cookie.get("/api/admin/video-review-queue").status_code == 403
    assert user_cookie.patch(
        "/api/admin/video-review-queue/item-1", json={"action": "reject"}
    ).status_code == 403


def test_patch_reject_updates_queue_and_audit(admin_cookie, tmp_path, monkeypatch, db_session):
    queue_file = tmp_path / "review_queue.json"
    _write_queue(queue_file, [_item("item-1")])
    monkeypatch.setattr(video_quality, "QUEUE_PATH", queue_file)

    response = admin_cookie.patch(
        "/api/admin/video-review-queue/item-1",
        json={"action": "reject", "note": "Audio still unintelligible"},
    )
    assert response.status_code == 200, response.text
    assert response.json() == {"ok": True, "id": "item-1", "status": "rejected"}

    saved = json.loads(queue_file.read_text(encoding="utf-8"))
    item = saved["items"][0]
    assert item["status"] == "rejected"
    assert item["review_note"] == "Audio still unintelligible"
    assert item["reviewed_at"]

    audit = db_session.query(AdminAuditLog).filter_by(action="video_review.reject").one()
    assert audit.entity_type == "video_review"
    assert audit.details == {"note": "Audio still unintelligible"}

    # Already reviewed items cannot be changed again.
    again = admin_cookie.patch(
        "/api/admin/video-review-queue/item-1", json={"action": "reject"}
    )
    assert again.status_code == 409


def test_patch_approve_runs_apply_script_and_returns_applied(
    admin_cookie, tmp_path, monkeypatch, db_session
):
    queue_file = tmp_path / "review_queue.json"
    _write_queue(queue_file, [_item("item-ok", status="pending", decision="replace")])
    monkeypatch.setattr(video_quality, "QUEUE_PATH", queue_file)

    calls = []

    def fake_run(args, **kwargs):
        calls.append((args, kwargs))
        return SimpleNamespace(returncode=0, stdout="applied replacement for item-ok\n", stderr="")

    monkeypatch.setattr(video_quality.subprocess, "run", fake_run)

    response = admin_cookie.patch(
        "/api/admin/video-review-queue/item-ok",
        json={"action": "approve", "note": "Verified replacement"},
    )
    assert response.status_code == 200, response.text
    body = response.json()
    assert body["ok"] is True
    assert body["id"] == "item-ok"
    assert body["status"] == "applied"
    assert "applied replacement" in body["detail"]

    assert len(calls) == 1
    args, kwargs = calls[0]
    assert args == [
        sys.executable,
        str(video_quality.APPLY_SCRIPT),
        "--queue",
        str(queue_file),
        "--approve",
        "item-ok",
    ]
    assert kwargs["cwd"] == video_quality.PROJECT_ROOT
    assert kwargs["capture_output"] is True
    assert kwargs["text"] is True
    assert kwargs["timeout"] == 120

    audit = db_session.query(AdminAuditLog).filter_by(action="video_review.approve").one()
    assert audit.entity_type == "video_review"
    assert audit.details == {"note": "Verified replacement"}


def test_patch_approve_failure_returns_409(admin_cookie, tmp_path, monkeypatch):
    queue_file = tmp_path / "review_queue.json"
    _write_queue(queue_file, [_item("item-fail", status="pending", decision="replace")])
    monkeypatch.setattr(video_quality, "QUEUE_PATH", queue_file)
    monkeypatch.setattr(
        video_quality.subprocess,
        "run",
        lambda *args, **kwargs: SimpleNamespace(
            returncode=1, stdout="", stderr="apply failed: missing backup"
        ),
    )

    response = admin_cookie.patch(
        "/api/admin/video-review-queue/item-fail", json={"action": "approve"}
    )
    assert response.status_code == 409
    assert "Approval failed:" in response.json()["detail"]
    assert "apply failed" in response.json()["detail"]


def test_patch_approve_requires_proposed_replacement(
    admin_cookie, tmp_path, monkeypatch
):
    queue_file = tmp_path / "review_queue.json"
    item = _item("item-no-proposal", status="pending", decision="reject")
    item["proposed_video"] = None
    _write_queue(queue_file, [item])
    monkeypatch.setattr(video_quality, "QUEUE_PATH", queue_file)

    called = []
    monkeypatch.setattr(
        video_quality.subprocess,
        "run",
        lambda *args, **kwargs: called.append(True) or SimpleNamespace(
            returncode=0, stdout="", stderr=""
        ),
    )
    response = admin_cookie.patch(
        "/api/admin/video-review-queue/item-no-proposal", json={"action": "approve"}
    )
    assert response.status_code == 409
    assert called == []


def test_patch_approve_manual_review_requires_integrity_confirmation(
    admin_cookie, tmp_path, monkeypatch
):
    queue_file = tmp_path / "review_queue.json"
    item = _item("item-manual", status="pending", decision="replace")
    item["question_integrity"] = "manual_review"
    item["requires_admin_approval"] = True
    _write_queue(queue_file, [item])
    monkeypatch.setattr(video_quality, "QUEUE_PATH", queue_file)
    calls = []

    def fake_run(args, **kwargs):
        calls.append(args)
        return SimpleNamespace(returncode=0, stdout="applied\n", stderr="")

    monkeypatch.setattr(video_quality.subprocess, "run", fake_run)
    blocked = admin_cookie.patch(
        "/api/admin/video-review-queue/item-manual",
        json={"action": "approve"},
    )
    assert blocked.status_code == 409
    assert "integrity confirmation" in blocked.json()["detail"].lower()
    assert calls == []

    allowed = admin_cookie.patch(
        "/api/admin/video-review-queue/item-manual",
        json={"action": "approve", "confirm_integrity": True, "note": "Verified source text"},
    )
    assert allowed.status_code == 200, allowed.text
    assert len(calls) == 1 and "--override-integrity" in calls[0]
    saved = json.loads(queue_file.read_text(encoding="utf-8"))["items"][0]
    assert saved["integrity_approved_by"]
    assert saved["integrity_confirmation_note"] == "Verified source text"


def test_patch_approve_unverified_question_is_blocked(
    admin_cookie, tmp_path, monkeypatch
):
    queue_file = tmp_path / "review_queue.json"
    item = _item("item-unverified", status="pending", decision="replace")
    item["question_integrity"] = "unverified"
    item["requires_admin_approval"] = True
    _write_queue(queue_file, [item])
    monkeypatch.setattr(video_quality, "QUEUE_PATH", queue_file)
    called = []
    monkeypatch.setattr(
        video_quality.subprocess, "run",
        lambda *a, **k: called.append(True) or SimpleNamespace(returncode=0, stdout="", stderr=""),
    )
    response = admin_cookie.patch(
        "/api/admin/video-review-queue/item-unverified",
        json={"action": "approve", "confirm_integrity": True},
    )
    assert response.status_code == 409
    assert "integrity" in response.json()["detail"].lower()
    assert called == []


def test_admin_video_review_queue_exposes_required_fields(
    admin_cookie, tmp_path, monkeypatch
):
    queue_file = tmp_path / "review_queue.json"
    item = _item("item-fields", status="pending", decision="replace")
    item.update({
        "question_integrity": "manual_review",
        "requires_admin_approval": True,
        "audio_evidence": {"status": "failed", "integrated_lufs": -20.0, "snr_db": 15.5},
        "visual_evidence": {"status": "failed", "unreadable_teaching_material": True},
        "academic_relevance": {"status": "failed", "score": 7.0, "reason": "wrong context"},
        "teaching_quality": {"status": "rejected", "total_score": 41.86, "dimensions": {}},
        "verification_confidence": "high",
        "unresolved_checks": ["transcript"],
        "rejection_reasons": ["wrong_subject_context"],
        "proposed_evidence": {"audio_evidence": {"status": "passed"}, "transcript_word_count": 420},
        "candidate_summary": [{"video_id": "new12345678", "status": "rejected", "total_score": 55}],
    })
    _write_queue(queue_file, [item])
    monkeypatch.setattr(video_quality, "QUEUE_PATH", queue_file)
    rows = admin_cookie.get("/api/admin/video-review-queue").json()
    assert len(rows) == 1
    row = rows[0]
    for key in ("existing_video", "proposed_video", "audio_evidence", "visual_evidence",
                "academic_relevance", "teaching_quality", "verification_confidence",
                "unresolved_checks", "rejection_reasons", "candidate_summary",
                "proposed_evidence", "question_integrity", "requires_admin_approval"):
        assert key in row
    assert row["proposed_evidence"]["transcript_word_count"] == 420
    assert row["candidate_summary"][0]["status"] == "rejected"
