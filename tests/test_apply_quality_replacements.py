import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
AUDIT_DIR = ROOT / "audit"
if str(AUDIT_DIR) not in sys.path:
    sys.path.insert(0, str(AUDIT_DIR))

import apply_quality_replacements as aqr  # noqa: E402

OLD_ID = "oldvideo123"
NEW_ID = "newvideo456"
STALE_ID = "stale999999"
QID = 42
OLD_URL = f"https://www.youtube.com/watch?v={OLD_ID}"
NEW_URL = f"https://www.youtube.com/watch?v={NEW_ID}"


def make_item(item_id="item-1", qid=QID, **overrides):
    item = {
        "id": item_id,
        "question_id": qid,
        "status": "pending",
        "decision": "replace",
        "question_integrity": "verified",
        "existing_video": {
            "video_id": OLD_ID,
            "url": OLD_URL,
            "title": "Old lecture",
            "channel": "Old Channel",
        },
        "proposed_video": {
            "video_id": NEW_ID,
            "url": NEW_URL,
            "title": "New lecture",
            "channel": "New Channel",
        },
        "verification_confidence": "high",
        "teaching_quality": {"status": "recommended", "total_score": 90, "reason": "good"},
        "mandatory_rejections": [],
        "rejection_reasons": [],
        "unresolved_checks": [],
        "audio_evidence": {"status": "passed"},
        "visual_evidence": {"status": "passed"},
        "transcript_available": True,
        "transcript_word_count": 420,
    }
    item.update(overrides)
    return item


def write_json(path, payload):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return path


def make_env(base, item=None, *, queue_as_list=False, overlay_bytes=None):
    base.mkdir(parents=True, exist_ok=True)
    legacy = base / "legacy.json"
    write_json(legacy, {"videos": {str(QID): {"url": OLD_URL, "title": "Old", "channel": "Old Channel"}}})
    overlay = base / "overlay.json"
    if overlay_bytes is None:
        overlay_bytes = b'{"videos": {"7": {"status": "verified", "video": {"url": "https://www.youtube.com/watch?v=keepme12345"}}}}\n'
    if overlay_bytes is not False:
        overlay.write_bytes(overlay_bytes)
    items = [item or make_item(), make_item("item-2", qid=99)]
    queue = base / "review_queue.json"
    write_json(queue, items if queue_as_list else {"generated_at": "2026-01-01T00:00:00+00:00", "items": items})
    return {
        "queue": queue,
        "legacy": legacy,
        "overlay": overlay,
        "history1": base / "history1.jsonl",
        "history2": base / "history2.jsonl",
        "backup_dir": base / "backups",
        "legacy_bytes": legacy.read_bytes(),
        "overlay_bytes": overlay.read_bytes() if overlay.exists() else None,
        "queue_bytes": queue.read_bytes(),
    }


def apply_args(env, **kwargs):
    return dict(
        overlay_path=env["overlay"],
        legacy_path=env["legacy"],
        history_paths=[env["history1"], env["history2"]],
        backup_dir=env["backup_dir"],
        **kwargs,
    )


def test_valid_item_applies_with_backup_history_and_queue_update(tmp_path):
    env = make_env(tmp_path)
    original_overlay = env["overlay"].read_bytes()
    expected_backup = tmp_path / "backups" / "verified-question-videos.20260102T030405.123456Z.json"

    result = aqr.apply_item(
        env["queue"], "item-1", now="2026-01-02T03:04:05.123456+00:00", **apply_args(env)
    )

    assert result == {
        "applied": True,
        "question_id": QID,
        "backup": str(expected_backup),
        "overlay": str(env["overlay"]),
    }
    overlay = json.loads(env["overlay"].read_text(encoding="utf-8"))
    assert overlay["videos"]["7"]["video"]["url"].endswith("keepme12345")
    entry = overlay["videos"][str(QID)]
    assert entry["status"] == "verified"
    assert entry["video"]["url"] == NEW_URL
    assert entry["video"]["title"] == "New lecture"
    assert entry["video"]["channel"] == "New Channel"
    assert entry["video"]["kind"] == "video explanation"
    assert f"Quality-reviewed replacement: {NEW_ID}" in entry["video"]["reason"]
    assert "score 90" in entry["video"]["reason"]
    assert entry["video"]["reason"].endswith("confidence high")

    assert expected_backup.read_bytes() == original_overlay
    assert expected_backup.read_bytes() == env["overlay_bytes"]

    for history_path in (env["history1"], env["history2"]):
        lines = history_path.read_text(encoding="utf-8").splitlines()
        assert len(lines) == 1
        row = json.loads(lines[0])
        assert row["question_id"] == QID
        assert row["old_url"] == OLD_URL
        assert row["old_video_id"] == OLD_ID
        assert row["new_video_id"] == NEW_ID
        assert row["new_url"] == NEW_URL
        assert row["score"] == 90
        assert row["confidence"] == "high"
        assert row["backup"] == str(expected_backup)
        assert row["item_id"] == "item-1"
        assert row["reason"] == "quality_replacement"
        assert row["timestamp"]

    queue = json.loads(env["queue"].read_text(encoding="utf-8"))
    assert queue["items"][0]["status"] == "applied"
    assert queue["items"][0]["reviewed_at"]
    assert queue["items"][1] == make_item("item-2", qid=99)
    assert env["legacy"].read_bytes() == env["legacy_bytes"]


@pytest.mark.parametrize(
    "mutate",
    [
        lambda item: item["teaching_quality"].update(total_score=79),
        lambda item: item.update(rejection_reasons=["copyright"]),
        lambda item: item.update(mandatory_rejections=["wrong_language"]),
        lambda item: item.update(proposed_video=None),
        lambda item: item["existing_video"].update(url=f"https://www.youtube.com/watch?v={STALE_ID}"),
        lambda item: item.update(question_integrity="manual_review"),
        lambda item: item["audio_evidence"].update(status="failed"),
        lambda item: item.update(unresolved_checks=["transcript"]),
    ],
)
def test_validation_failures_raise_without_touching_files(tmp_path, mutate):
    item = make_item()
    mutate(item)
    env = make_env(tmp_path, item)
    before_overlay = env["overlay"].read_bytes()
    before_queue = env["queue"].read_bytes()
    errors = aqr.validate_item(item, json.loads(env["legacy"].read_text()), json.loads(before_overlay))
    assert errors

    with pytest.raises(ValueError, match="validation failed:"):
        aqr.apply_item(env["queue"], "item-1", **apply_args(env))

    assert env["overlay"].read_bytes() == before_overlay
    assert env["queue"].read_bytes() == before_queue
    assert not env["backup_dir"].exists()
    assert not env["history1"].exists()
    assert not env["history2"].exists()


def test_override_integrity_allows_only_manual_review_with_flag(tmp_path):
    item = make_item(status="manual_review", question_integrity="manual_review")
    env = make_env(tmp_path / "manual", item)
    legacy = json.loads(env["legacy"].read_text())
    overlay = json.loads(env["overlay"].read_text())
    assert any("question_integrity" in err for err in aqr.validate_item(item, legacy, overlay))
    assert aqr.validate_item(item, legacy, overlay, override_integrity=True) == []

    unverified = make_item(status="manual_review", question_integrity="unverified")
    assert any("question_integrity" in err for err in aqr.validate_item(unverified, legacy, overlay, True))

    result = aqr.apply_item(
        env["queue"], "item-1", override_integrity=True, **apply_args(env)
    )
    assert result["applied"] is True
    queue = json.loads(env["queue"].read_text())
    assert queue["items"][0]["status"] == "applied"


def test_rollback_restores_exact_previous_bytes_and_appends_history(tmp_path):
    original_overlay = b'{"videos": {  "existing": true }}\n'
    env = make_env(tmp_path, overlay_bytes=original_overlay)
    result = aqr.apply_item(env["queue"], "item-1", **apply_args(env))
    backup = Path(result["backup"])
    assert env["overlay"].read_bytes() != original_overlay

    summary = aqr.rollback(backup, env["overlay"], [env["history1"], env["history2"]])
    assert summary["rolled_back"] is True
    assert env["overlay"].read_bytes() == original_overlay
    for history_path in (env["history1"], env["history2"]):
        rows = [json.loads(line) for line in history_path.read_text().splitlines()]
        assert len(rows) == 2
        assert rows[1]["reason"] == "rollback"
        assert rows[1]["action"] == "rollback"
        assert rows[1]["backup"] == str(backup)
    with pytest.raises(FileNotFoundError):
        aqr.rollback(tmp_path / "missing.json", env["overlay"])


def test_load_queue_list_and_validate_only_cli_never_write(tmp_path, capsys):
    env = make_env(tmp_path, queue_as_list=True)
    assert len(aqr.load_queue(env["queue"])["items"]) == 2
    item = aqr.find_item(aqr.load_queue(env["queue"]), "item-1")
    assert aqr.validate_item(
        item, json.loads(env["legacy"].read_text()), json.loads(env["overlay"].read_text())
    ) == []

    before_overlay = env["overlay"].read_bytes()
    before_queue = env["queue"].read_bytes()
    before_legacy = env["legacy"].read_bytes()
    code = aqr.main([
        "--queue", str(env["queue"]), "--validate", "item-1", "--overlay", str(env["overlay"]),
        "--legacy", str(env["legacy"]), "--history", str(env["history1"]),
        "--history2", str(env["history2"]), "--backup-dir", str(env["backup_dir"]),
    ])
    captured = capsys.readouterr()
    assert code == 0
    assert json.loads(captured.out)["valid"] is True
    assert env["overlay"].read_bytes() == before_overlay
    assert env["queue"].read_bytes() == before_queue
    assert env["legacy"].read_bytes() == before_legacy
    assert not env["backup_dir"].exists()
    assert not env["history1"].exists()
    assert not env["history2"].exists()

    bad = make_item()
    bad["teaching_quality"]["total_score"] = 10
    bad_env = make_env(tmp_path / "invalid", bad)
    code = aqr.main([
        "--queue", str(bad_env["queue"]), "--validate", "item-1", "--overlay", str(bad_env["overlay"]),
        "--legacy", str(bad_env["legacy"]), "--history", str(bad_env["history1"]),
        "--history2", str(bad_env["history2"]), "--backup-dir", str(bad_env["backup_dir"]),
    ])
    captured = capsys.readouterr()
    assert code != 0
    assert "validation failed" in captured.err
    assert bad_env["overlay"].read_bytes() == bad_env["overlay_bytes"]
    assert bad_env["queue"].read_bytes() == bad_env["queue_bytes"]
    assert not bad_env["backup_dir"].exists()
