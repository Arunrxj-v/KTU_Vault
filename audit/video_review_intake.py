"""Deterministic intake validator for authorized video evidence and HY4.1 Flash reviews.

Validates JSONL inputs against the exact contract expected by
``audit/audit_video_recommendations.py`` (``--evidence`` and ``--reviews``):

Evidence records (keyed by ``video_id``):
    video_id, transcript_text or transcript, source, availability="available",
    last_checked (timezone-aware ISO within cache window), optional chapters/title.

Review records (keyed by ``question_id`` + ``video_id``):
    question_id, video_id, question_hash, transcript_hash, dimensions (five
    int 0-100), reason, optional timestamp, confidence, evidence/evidence_notes.

``question_hash`` is bound to the dry-run ``report.jsonl`` row for that
question; ``transcript_hash`` is ``digest(transcript_text or transcript)``
from the validated evidence record, matching ``reviewed_candidate``.

No network calls, no SQLite writes, no production overlay writes.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
for _path in (ROOT, ROOT / "audit"):
    if str(_path) not in sys.path:
        sys.path.insert(0, str(_path))

from recommendation_engine import WEIGHTS, cache_is_valid, canonical_video_id  # noqa: E402

DEFAULT_REPORT = ROOT / "audit/video-recommendation-run/report.jsonl"
DEFAULT_OUT_DIR = ROOT / "audit/video_review_intake"
HEX64_RE = re.compile(r"^[0-9a-f]{64}$")
WORD_RE = re.compile(r"[^\W_]+", re.UNICODE)
MIN_TRANSCRIPT_CHARS = 80
MIN_TRANSCRIPT_WORDS = 12
MIN_REASON_CHARS = 10
MAX_TEXT_CHARS = 20000
MIN_UNIQUE_WORD_RATIO = 0.18
ALLOWED_CONFIDENCE = {"reviewed", "high", "medium", "low"}
ALLOWED_EVIDENCE_LEVEL = "TRANSCRIPT_VERIFIED"

FABRICATED_MARKERS = (
    "as an ai", "language model", "i cannot access", "i can't access",
    "i do not have access", "no transcript available", "transcript not available",
    "captions are not available", "transcript unavailable", "not a real transcript",
    "fabricated", "synthetic transcript", "fake transcript", "generated transcript",
    "hallucinated", "mock transcript", "sample transcript", "sample review",
    "simulated transcript", "invented transcript", "placeholder", "lorem ipsum",
    "todo", "tbd", "auto-generated summary", "unverified transcript",
)
PLACEHOLDER_MARKERS = ("unknown", "n/a", "none", "placeholder", "todo", "tbd", "fake", "mock", "sample")
AUTHORIZED_SOURCE_MARKERS = ("authorized", "official", "caption", "transcript", "youtube", "yt-dlp")


def digest(value) -> str:
    """Exact digest used by ``audit_video_recommendations.digest``."""
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()


def _clean_text(value: str) -> str:
    return " ".join(str(value).split())


def _is_hex64(value) -> bool:
    return isinstance(value, str) and bool(HEX64_RE.fullmatch(value))


def _has_fabricated_markers(text: str) -> bool:
    lower = text.lower()
    return any(marker in lower for marker in FABRICATED_MARKERS)


def _is_repetitive(text: str) -> bool:
    words = WORD_RE.findall(text.lower())
    if len(words) < 20:
        return False
    return len(set(words)) / len(words) < MIN_UNIQUE_WORD_RATIO


def _source_is_authorized(source) -> bool:
    if not isinstance(source, str):
        return False
    value = source.strip()
    if len(value) < 8 or len(value) > 500 or _has_fabricated_markers(value):
        return False
    lower = value.lower()
    if any(re.search(rf"\b{re.escape(marker)}\b", lower) for marker in PLACEHOLDER_MARKERS):
        return False
    if lower.startswith(("http://", "https://")):
        try:
            host = (urlparse(value).hostname or "").lower()
        except ValueError:
            return False
        return "." in host and not host.startswith(".")
    return any(marker in lower for marker in AUTHORIZED_SOURCE_MARKERS)


def transcript_segments(record: dict) -> list[dict]:
    """Timing-bearing evidence used by ``reviewed_candidate`` for timestamps."""
    timings = [*record.get("chapters", []), *(record.get("transcript") if isinstance(record.get("transcript"), list) else [])]
    return [segment for segment in timings if isinstance(segment, dict)]


def transcript_value(record: dict):
    """Transcript payload whose digest is checked by ``reviewed_candidate``."""
    return record.get("transcript_text") or record.get("transcript")


def transcript_text(value) -> str:
    if isinstance(value, str):
        return _clean_text(value)
    if isinstance(value, list):
        parts = []
        for segment in value:
            if isinstance(segment, dict):
                parts.append(str(segment.get("text") or ""))
            elif isinstance(segment, str):
                parts.append(segment)
            else:
                return ""
        return _clean_text(" ".join(parts))
    return ""


def _check_transcript_content(value) -> tuple[str | None, str]:
    if value is None:
        return "missing_transcript", "No transcript_text or transcript content."
    if isinstance(value, str):
        text = _clean_text(value)
    elif isinstance(value, list) and value and all(isinstance(seg, (dict, str)) for seg in value):
        text = transcript_text(value)
        for segment in value:
            if isinstance(segment, dict):
                start = segment.get("start_time")
                if type(start) is not int or start < 0:
                    return "invalid_transcript_timing", "Segment start_time must be a non-negative integer."
                if not str(segment.get("text") or "").strip():
                    return "empty_transcript_segment", "Transcript segment has no text."
    else:
        return "invalid_transcript", "Transcript must be text or a list of segments."
    if len(text) < MIN_TRANSCRIPT_CHARS or len(WORD_RE.findall(text)) < MIN_TRANSCRIPT_WORDS:
        return "insufficient_transcript", "Transcript is too short to be real authorized content evidence."
    if _has_fabricated_markers(text) or _is_repetitive(text):
        return "suspicious_fabricated_transcript", "Transcript contains fabricated or boilerplate text markers."
    return None, ""


def validate_evidence_record(record: dict) -> tuple[str | None, str]:
    """Return ``(rejection_code, detail)`` or ``(None, "")`` when valid."""
    if not isinstance(record, dict):
        return "invalid_record", "Line is not a JSON object."
    video_id = record.get("video_id")
    if video_id is None:
        video_id = canonical_video_id(record.get("url") or record.get("source"))
    if not isinstance(video_id, str) or canonical_video_id(f"https://www.youtube.com/watch?v={video_id}") != video_id:
        return "invalid_video_id", "Missing or invalid 11-character YouTube video_id."
    authorization = record.get("authorization")
    if authorization is False or (isinstance(authorization, str) and authorization.strip().lower() in {"false", "no", "unauthorized"}):
        return "unauthorized_evidence", "Evidence explicitly marked unauthorized."
    if not _source_is_authorized(record.get("source")):
        return "unauthorized_source", "Missing or unrecognized authorized content source."
    if record.get("availability") != "available":
        return "unavailable_video", "Evidence requires availability='available'."
    if not cache_is_valid(record):
        return "stale_evidence", "Missing or expired timezone-aware last_checked."
    chapters = record.get("chapters") or []
    if not isinstance(chapters, list) or any(
        not isinstance(chapter, dict)
        or type(chapter.get("start_time")) is not int
        or chapter["start_time"] < 0
        or not str(chapter.get("title") or "").strip()
        for chapter in chapters
    ):
        return "invalid_chapters", "Chapters must have non-negative integer start_time and a title."
    value = transcript_value(record)
    error, detail = _check_transcript_content(value)
    if error:
        return error, detail
    if record.get("transcript_text") is not None and not isinstance(record["transcript_text"], str):
        return "invalid_transcript", "transcript_text must be a string."
    return None, ""


def load_report_hashes(report_path: Path) -> dict[int, str]:
    """Map question_id -> question_hash from the dry-run audit report."""
    hashes: dict[int, str] = {}
    with report_path.open(encoding="utf-8") as source:
        for line_number, line in enumerate(source, 1):
            if not line.strip():
                continue
            row = json.loads(line)
            qid = row.get("question_id")
            qhash = row.get("question_hash")
            if type(qid) is int and _is_hex64(qhash):
                hashes[qid] = qhash
    return hashes


def validate_review_record(
    record: dict,
    report_hashes: dict[int, str],
    evidence_by_id: dict[str, dict],
    timestamp_timings: dict[str, set[int]],
) -> tuple[str | None, str]:
    """Return ``(rejection_code, detail)`` or ``(None, "")`` when valid."""
    if not isinstance(record, dict):
        return "invalid_record", "Line is not a JSON object."
    qid = record.get("question_id")
    if type(qid) is not int or qid <= 0:
        return "invalid_question_id", "question_id must be a positive integer."
    video_id = record.get("video_id")
    if not isinstance(video_id, str) or canonical_video_id(f"https://www.youtube.com/watch?v={video_id}") != video_id:
        return "invalid_video_id", "Missing or invalid 11-character YouTube video_id."
    question_hash = record.get("question_hash")
    if not _is_hex64(question_hash):
        return "invalid_question_hash", "question_hash must be a lowercase SHA-256 hex digest."
    expected_hash = report_hashes.get(qid)
    if expected_hash is None:
        return "unbound_question", "question_id has no question_hash in the dry-run report."
    if question_hash != expected_hash:
        return "question_hash_mismatch", "question_hash does not match the dry-run report."
    if video_id not in evidence_by_id:
        return "missing_evidence", "No validated authorized evidence record for this video_id."
    expected_transcript_hash = digest(transcript_value(evidence_by_id[video_id]))
    if record.get("transcript_hash") != expected_transcript_hash:
        return "transcript_hash_mismatch", "transcript_hash does not match validated evidence transcript."
    dimensions = record.get("dimensions")
    if not isinstance(dimensions, dict) or set(dimensions) != set(WEIGHTS):
        return "invalid_dimensions", f"dimensions must contain exactly {sorted(WEIGHTS)}."
    if any(type(dimensions[key]) is not int or not 0 <= dimensions[key] <= 100 for key in WEIGHTS):
        return "invalid_dimensions", "Every dimension must be an integer between 0 and 100."
    score = round(sum(dimensions[key] * weight for key, weight in WEIGHTS.items()))
    if score < 75 or min(dimensions.values()) < 60:
        return "below_publish_threshold", "Weighted score must be >= 75 with every dimension >= 60."
    reason = record.get("reason")
    if not isinstance(reason, str):
        return "invalid_reason", "reason must be a string."
    reason = _clean_text(reason)
    if len(reason) < MIN_REASON_CHARS or len(reason) > 2000 or _has_fabricated_markers(reason) or _is_repetitive(reason):
        return "invalid_reason", "reason is missing, too short, or contains suspicious fabricated text."
    if "timestamp" in record and record["timestamp"] is not None:
        start = record["timestamp"]
        if type(start) is not int or start < 0:
            return "invalid_timestamp", "timestamp must be a non-negative integer."
        if start not in timestamp_timings.get(video_id, set()):
            return "timestamp_unverified", "timestamp does not match a chapter or transcript start_time."
    if "confidence" in record and record["confidence"] is not None:
        confidence = record["confidence"]
        if not isinstance(confidence, str) or confidence.strip().lower() not in ALLOWED_CONFIDENCE:
            return "invalid_confidence", f"confidence must be one of {sorted(ALLOWED_CONFIDENCE)}."
    if "evidence" in record and record["evidence"] is not None:
        if record["evidence"] != ALLOWED_EVIDENCE_LEVEL:
            return "invalid_evidence_level", "evidence must be TRANSCRIPT_VERIFIED."
    for field in ("evidence_notes", "notes"):
        if field in record and record[field] is not None:
            notes = record[field]
            if not isinstance(notes, str) or not notes.strip() or len(notes) > 2000 or _has_fabricated_markers(notes):
                return "invalid_evidence_notes", f"{field} must be concise, real authorized notes."
    return None, ""


def _read_jsonl(path: Path):
    with path.open(encoding="utf-8") as source:
        for line_number, line in enumerate(source, 1):
            if not line.strip():
                continue
            try:
                yield line_number, json.loads(line), None
            except json.JSONDecodeError as exc:
                yield line_number, None, f"invalid_json: {exc.msg}"


def _write_jsonl(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as output:
        for row in rows:
            output.write(json.dumps(row, ensure_ascii=False) + "\n")


def validate_intake(
    evidence_path: Path,
    reviews_path: Path,
    report_path: Path,
    out_dir: Path,
) -> dict:
    """Validate evidence and reviews; write clean JSONL and summary JSON."""
    report_hashes = load_report_hashes(report_path)
    rejections: list[dict] = []
    valid_evidence: list[dict] = []
    evidence_by_id: dict[str, dict] = {}
    evidence_total = 0

    for line_number, record, json_error in _read_jsonl(evidence_path):
        evidence_total += 1
        if json_error:
            rejections.append({"stream": "evidence", "line": line_number, "code": "invalid_json", "detail": json_error})
            continue
        code, detail = validate_evidence_record(record)
        if code:
            rejections.append({
                "stream": "evidence", "line": line_number,
                "video_id": record.get("video_id") if isinstance(record, dict) else None,
                "code": code, "detail": detail,
            })
            continue
        video_id = record["video_id"]
        clean = dict(record, video_id=video_id)
        # Explicitly neutralize any transcript_text from legacy metadata so the
        # merged candidate digest always matches this evidence transcript.
        clean.setdefault("transcript_text", None)
        valid_evidence.append(clean)
        evidence_by_id[video_id] = clean

    timestamp_timings = {
        vid: {segment["start_time"] for segment in transcript_segments(record)}
        for vid, record in evidence_by_id.items()
    }
    valid_reviews: list[dict] = []
    seen_reviews: set[tuple[int, str]] = set()
    reviews_total = 0

    for line_number, record, json_error in _read_jsonl(reviews_path):
        reviews_total += 1
        if json_error:
            rejections.append({"stream": "review", "line": line_number, "code": "invalid_json", "detail": json_error})
            continue
        code, detail = validate_review_record(record, report_hashes, evidence_by_id, timestamp_timings)
        key = (record.get("question_id"), record.get("video_id")) if isinstance(record, dict) else (None, None)
        if not code and key in seen_reviews:
            code, detail = "duplicate_review", "Duplicate (question_id, video_id) review."
        if code:
            rejections.append({
                "stream": "review", "line": line_number,
                "question_id": key[0], "video_id": key[1],
                "code": code, "detail": detail,
            })
            continue
        seen_reviews.add(key)
        clean = dict(record)
        clean["score"] = round(sum(clean["dimensions"][k] * w for k, w in WEIGHTS.items()))
        valid_reviews.append(clean)

    out_dir.mkdir(parents=True, exist_ok=True)
    evidence_out = out_dir / "validated_evidence.jsonl"
    reviews_out = out_dir / "validated_reviews.jsonl"
    summary_out = out_dir / "summary.json"
    _write_jsonl(evidence_out, valid_evidence)
    _write_jsonl(reviews_out, valid_reviews)

    counts: dict[str, int] = {}
    for rejection in rejections:
        counts[rejection["code"]] = counts.get(rejection["code"], 0) + 1
    summary = {
        "evidence_input": str(evidence_path),
        "reviews_input": str(reviews_path),
        "report": str(report_path),
        "evidence_total": evidence_total,
        "evidence_valid": len(valid_evidence),
        "evidence_rejected": evidence_total - len(valid_evidence),
        "reviews_total": reviews_total,
        "reviews_valid": len(valid_reviews),
        "reviews_rejected": reviews_total - len(valid_reviews),
        "rejection_counts": counts,
        "outputs": {
            "evidence": str(evidence_out),
            "reviews": str(reviews_out),
            "summary": str(summary_out),
        },
        "rejections": rejections,
    }
    summary_out.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return summary


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--evidence", type=Path, required=True, help="Input authorized evidence JSONL.")
    parser.add_argument("--reviews", type=Path, required=True, help="Input review JSONL.")
    parser.add_argument("--report", type=Path, default=DEFAULT_REPORT, help="Dry-run report for question_hash binding.")
    parser.add_argument("--out-dir", type=Path, default=DEFAULT_OUT_DIR, help="Directory for clean JSONL and summary.")
    args = parser.parse_args()
    if not args.report.exists():
        parser.error(f"Dry-run report not found: {args.report}")
    summary = validate_intake(args.evidence, args.reviews, args.report, args.out_dir)
    print(json.dumps({k: v for k, v in summary.items() if k != "rejections"}, indent=2))


if __name__ == "__main__":
    main()
