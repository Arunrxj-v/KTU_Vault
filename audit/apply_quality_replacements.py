#!/usr/bin/env python3
"""Safely apply or roll back approved quality-review video replacements."""
from __future__ import annotations
import argparse, json, os, sys, tempfile
from datetime import UTC, datetime
from pathlib import Path
AUDIT_DIR = Path(__file__).resolve().parent
ROOT = AUDIT_DIR.parent
if str(AUDIT_DIR) not in sys.path: sys.path.insert(0, str(AUDIT_DIR))
from recommendation_engine import canonical_video_id as cv  # noqa: E402
ALLOWED_STATUSES = {"pending", "manual_review", "approved"}
def _read_json(path, default):
    p = Path(path); return json.loads(p.read_text(encoding="utf-8")) if p.exists() else default
def _normalize_queue(payload):
    if isinstance(payload, list): return {"items": list(payload)}
    if not isinstance(payload, dict): return {"items": []}
    payload["items"] = list(payload["items"]) if isinstance(payload.get("items"), list) else []
    return payload
def load_queue(path) -> dict:
    return _normalize_queue(json.loads(Path(path).read_text(encoding="utf-8")))
def find_item(queue, item_id):
    items = queue.get("items", []) if isinstance(queue, dict) else queue
    items = items if isinstance(items, list) else []
    return next((x for x in items if isinstance(x, dict) and str(x.get("id")) == str(item_id)), None)
def _videos(doc):
    return (doc["videos"] if isinstance(doc.get("videos"), dict) else doc) if isinstance(doc, dict) else {}
def _current_video(overlay, legacy, qid):
    for doc in (overlay, legacy):
        videos = _videos(doc); entry = videos.get(str(qid)) if str(qid) in videos else videos.get(qid)
        if isinstance(entry, dict): return entry["video"] if isinstance(entry.get("video"), dict) else entry
    return {}
def _nested(obj, key):
    if not isinstance(obj, dict): return None
    if key in obj: return obj[key]
    return next((v for child in obj.values() if (v := _nested(child, key)) is not None), None)
def _nonempty(value):
    return bool(value.strip()) if isinstance(value, str) else bool(value)
def _teaching(item):
    tq = item.get("teaching_quality")
    if not isinstance(tq, dict): return None, item.get("total_score")
    total = _nested(tq, "total_score")
    return _nested(tq, "status"), item.get("total_score") if total is None else total
def _number(value):
    if isinstance(value, bool) or value is None: return None
    try: return float(value)
    except (TypeError, ValueError): return None
def validate_item(item, legacy, overlay, override_integrity=False) -> list[str]:
    if not isinstance(item, dict): return ["item must be an object"]
    e, proposed = [], item.get("proposed_video"); pv = proposed if isinstance(proposed, dict) else {}
    bad = lambda cond, msg: e.append(msg) if cond else None
    bad(item.get("status") not in ALLOWED_STATUSES, f"status must be one of {sorted(ALLOWED_STATUSES)}")
    bad(item.get("decision") != "replace", "decision must be replace")
    bad(item.get("question_id") is None, "question_id is required")
    bad(not isinstance(proposed, dict), "proposed_video must be an object")
    vid, url = pv.get("video_id"), pv.get("url")
    bad(not isinstance(vid, str) or cv(f"https://www.youtube.com/watch?v={vid}") != vid, "proposed_video.video_id must be a valid canonical 11-character YouTube ID")
    bad(not isinstance(url, str) or not url.strip(), "proposed_video.url is required")
    bad(isinstance(url, str) and url.strip() and vid and cv(url) != vid, "proposed_video.url does not match video_id")
    bad(not isinstance(pv.get("title"), str) or not pv["title"].strip(), "proposed_video.title is required")
    bad(item.get("verification_confidence") not in {"high", "medium"}, "verification_confidence must be high or medium")
    existing = item.get("existing_video"); ev = existing if isinstance(existing, dict) else {}
    bad(not isinstance(existing, dict), "existing_video must be an object")
    old_url = ev.get("url")
    bad(not isinstance(old_url, str) or not old_url or old_url != _current_video(overlay, legacy, item.get("question_id")).get("url"), "existing_video.url does not match current mapping")
    old_id = ev.get("video_id") or cv(old_url)
    bad(bool(vid and old_id and vid == old_id), "proposed_video.video_id must differ from existing video id")
    tq_status, total_raw = _teaching(item); total = _number(total_raw)
    bad(tq_status != "recommended", "teaching_quality.status must be recommended")
    bad(total is None or total < 80, "teaching quality total_score must be >= 80")
    e += [f"{k} must be empty" for k in ("mandatory_rejections", "rejection_reasons", "unresolved_checks") if any(isinstance(s, dict) and _nonempty(s.get(k)) for s in (item, item.get("teaching_quality")))]
    e += [f"{k}.status must not be failed" for k in ("audio_evidence", "visual_evidence") if isinstance(item.get(k), dict) and str(item[k].get("status") or "").lower() == "failed"]
    integrity = item.get("question_integrity")
    bad(integrity != "verified" and not (override_integrity and integrity == "manual_review"), "question_integrity must be verified (manual_review requires override_integrity)")
    bad(item.get("transcript_verified") is False, "transcript_verified must not be false")
    bad(item.get("transcript_available") is False, "transcript_available must not be false")
    for label, value in (("transcript_word_count", item.get("transcript_word_count")), ("proposed_video.transcript_word_count", pv.get("transcript_word_count"))):
        bad(value is not None and (_number(value) is None or _number(value) <= 0), f"{label} must be > 0")
    transcript = pv.get("transcript")
    if isinstance(transcript, dict):
        wc = transcript.get("word_count")
        bad(wc is not None and (_number(wc) is None or _number(wc) <= 0), "proposed_video.transcript.word_count must be > 0")
        bad(not _nonempty(transcript.get("text")) and not _nonempty(transcript.get("segments")), "proposed_video.transcript must not be empty")
    elif transcript is not None:
        bad(not _nonempty(transcript), "proposed_video.transcript must not be empty")
    return e
def _atomic_write(path, data: bytes):
    path = Path(path); path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=f".{path.name}.", suffix=".tmp", dir=str(path.parent))
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(data); handle.flush(); os.fsync(handle.fileno())
        os.chmod(tmp, 0o644); os.replace(tmp, path)
    except Exception:
        try: os.unlink(tmp)
        except OSError: pass
        raise
def _write_json(path, obj):
    _atomic_write(path, (json.dumps(obj, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
def _append_jsonl(path, record):
    path = Path(path); path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(record, ensure_ascii=False, default=str) + "\n"); handle.flush(); os.fsync(handle.fileno())
def _paths(value):
    if value is None: return []
    return [Path(value)] if isinstance(value, (str, os.PathLike)) else [Path(p) for p in value if p]
def _now(now):
    if now is None: return datetime.now(UTC)
    if isinstance(now, datetime): return now if now.tzinfo else now.replace(tzinfo=UTC)
    try:
        parsed = datetime.fromisoformat(str(now).replace("Z", "+00:00"))
        return parsed if parsed.tzinfo else parsed.replace(tzinfo=UTC)
    except ValueError: return datetime.now(UTC)
def apply_item(queue, item_id, *, overlay_path, legacy_path, history_paths, backup_dir,
               override_integrity=False, now=None) -> dict:
    queue_is_path = isinstance(queue, (str, os.PathLike)); queue_path = Path(queue) if queue_is_path else None
    queue_doc = load_queue(queue_path) if queue_is_path else _normalize_queue(queue)
    item = find_item(queue_doc, item_id)
    if item is None: raise ValueError(f"item not found: {item_id}")
    legacy_doc = _read_json(legacy_path, {"videos": {}}); overlay_path = Path(overlay_path)
    overlay_doc = _read_json(overlay_path, {"videos": {}})
    errors = validate_item(item, legacy_doc, overlay_doc, override_integrity=override_integrity)
    if errors: raise ValueError("validation failed: " + "; ".join(errors))
    qid = item["question_id"]; current = _current_video(overlay_doc, legacy_doc, qid)
    if item.get("existing_video", {}).get("url") != current.get("url"):
        raise ValueError("validation failed: existing_video.url does not match current mapping")
    was_list = queue_path is not None and queue_path.exists() and isinstance(json.loads(queue_path.read_text(encoding="utf-8")), list)
    stamp_dt = _now(now); previous = overlay_path.read_bytes() if overlay_path.exists() else b'{"videos":{}}\n'
    backup_dir = Path(backup_dir); backup_dir.mkdir(parents=True, exist_ok=True); stamp = stamp_dt.strftime("%Y%m%dT%H%M%S.%fZ")
    for counter in range(1000):
        backup = backup_dir / f"verified-question-videos.{stamp}{f'.{counter}' if counter else ''}.json"
        try:
            with backup.open("xb") as handle: handle.write(previous); handle.flush(); os.fsync(handle.fileno())
            os.chmod(backup, 0o644); break
        except FileExistsError: continue
    else: raise RuntimeError("unable to allocate unique backup filename")
    proposed = item["proposed_video"]; total_raw = _teaching(item)[1]
    total = total_raw if isinstance(total_raw, (int, float)) and not isinstance(total_raw, bool) else _number(total_raw)
    confidence = item["verification_confidence"]
    video = {"url": proposed["url"], "title": proposed.get("title", ""), "channel": proposed.get("channel"),
             "kind": proposed.get("kind", "video explanation"),
             "reason": f"Quality-reviewed replacement: {proposed.get('video_id')}; score {total}; confidence {confidence}"}
    video = json.loads(json.dumps(video, ensure_ascii=False, default=str))
    if not isinstance(overlay_doc, dict): raise ValueError("overlay root must be an object")
    if not isinstance(overlay_doc.get("videos"), dict): overlay_doc["videos"] = {}
    overlay_doc["videos"][str(qid)] = {"status": "verified", "video": video}; _write_json(overlay_path, overlay_doc)
    timestamp = stamp_dt.isoformat(); existing = item.get("existing_video", {}); old_url = existing.get("url") or current.get("url")
    record = {"timestamp": timestamp, "question_id": qid, "old_url": old_url,
              "new_video_id": proposed.get("video_id"), "new_url": proposed["url"],
              "old_video_id": existing.get("video_id") or cv(old_url), "score": total,
              "confidence": confidence, "backup": str(backup),
              "item_id": item.get("id", item_id), "reason": "quality_replacement"}
    for path in _paths(history_paths): _append_jsonl(path, record)
    item["status"] = "applied"; item["reviewed_at"] = timestamp
    if queue_path is not None: _write_json(queue_path, list(queue_doc["items"]) if was_list else queue_doc)
    return {"applied": True, "question_id": qid, "backup": str(backup), "overlay": str(overlay_path)}
def rollback(backup_path, overlay_path, history_paths=None):
    backup_path = Path(backup_path)
    if not backup_path.exists(): raise FileNotFoundError(str(backup_path))
    overlay_path = Path(overlay_path); _atomic_write(overlay_path, backup_path.read_bytes())
    record = {"timestamp": datetime.now(UTC).isoformat(), "reason": "rollback", "action": "rollback",
              "backup": str(backup_path), "overlay": str(overlay_path)}
    for path in _paths(history_paths): _append_jsonl(path, record)
    return {"rolled_back": True, "restored": True, "backup": str(backup_path), "overlay": str(overlay_path)}
def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--queue", default=str(ROOT / "audit/video-quality-run/review_queue.json"))
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--approve", metavar="ITEM_ID"); g.add_argument("--validate", metavar="ITEM_ID"); g.add_argument("--rollback", metavar="BACKUP_PATH")
    for flag, val in {"--overlay": ROOT / "data/verified-question-videos.json", "--legacy": ROOT / "data/question-topic-videos.json",
                      "--history": ROOT / "data/video-mapping-history.jsonl", "--history2": ROOT / "audit/video-quality-run/history.jsonl",
                      "--backup-dir": ROOT / "audit/video-quality-run/backups"}.items(): p.add_argument(flag, default=str(val))
    p.add_argument("--override-integrity", action="store_true"); a = p.parse_args(argv)
    try:
        if a.validate:
            item = find_item(load_queue(a.queue), a.validate)
            if item is None: raise ValueError(f"item not found: {a.validate}")
            errors = validate_item(item, _read_json(a.legacy, {"videos": {}}), _read_json(a.overlay, {"videos": {}}), a.override_integrity)
            summary = {"valid": not errors, "item_id": a.validate, "errors": errors}
            if errors:
                print("validation failed: " + "; ".join(errors), file=sys.stderr); print(json.dumps(summary, ensure_ascii=False)); return 1
            print(json.dumps(summary, ensure_ascii=False)); return 0
        summary = rollback(a.rollback, a.overlay, [a.history, a.history2]) if a.rollback else apply_item(a.queue, a.approve, overlay_path=a.overlay, legacy_path=a.legacy, history_paths=[a.history, a.history2], backup_dir=a.backup_dir, override_integrity=a.override_integrity)
        print(json.dumps(summary, ensure_ascii=False)); return 0
    except Exception as exc:
        print(str(exc), file=sys.stderr); return 1
if __name__ == "__main__":
    raise SystemExit(main())
