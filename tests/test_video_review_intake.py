"""Focused tests for authorized evidence intake and dry-run replacement reporting."""

import json
from datetime import UTC, datetime
from pathlib import Path
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]
AUDIT_DIR = ROOT / "audit"
if str(AUDIT_DIR) not in sys.path:
    sys.path.insert(0, str(AUDIT_DIR))

from build_video_replacement_report import build_report, classify_row  # noqa: E402
from video_review_intake import (  # noqa: E402
    digest,
    main as intake_main,
    validate_evidence_record,
    validate_intake,
    validate_review_record,
)

VIDEO_ID = "abcdefghijk"
OTHER_VIDEO_ID = "zyxwvutsrqp"
QUESTION_TEXT = "Draw the waveform for the bit sequence 10001110 using Differential Manchester encoding."
QUESTION_HASH = digest({"question_text": QUESTION_TEXT, "verified_answer": ""})

SEGMENTS = [
    {"start_time": 0, "text": "In this KTU lecture we explain differential Manchester encoding with a worked example for the bit sequence 10001110 step by step."},
    {"start_time": 120, "text": "First note that every bit interval begins with a transition at the midpoint, while a zero has an additional transition at the start."},
    {"start_time": 300, "text": "Therefore the waveform for each bit is drawn from the given sequence, and we compare the result with Manchester encoding in the exam."},
]
DIMENSIONS = {"teaching": 90, "relevance": 88, "correctness": 85, "completeness": 80, "exam_usefulness": 85}


def write_jsonl(path: Path, rows: list[dict]) -> Path:
    path.write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows), encoding="utf-8")
    return path


def evidence_row(**overrides) -> dict:
    row = {
        "video_id": VIDEO_ID,
        "source": f"https://www.youtube.com/watch?v={VIDEO_ID}",
        "availability": "available",
        "last_checked": datetime.now(UTC).isoformat(),
        "transcript": SEGMENTS,
        "title": "Differential Manchester encoding worked example",
    }
    row.update(overrides)
    return row


def review_row(**overrides) -> dict:
    row = {
        "question_id": 101,
        "video_id": VIDEO_ID,
        "question_hash": QUESTION_HASH,
        "transcript_hash": digest(SEGMENTS),
        "dimensions": dict(DIMENSIONS),
        "reason": "Transcript demonstrates the bit transitions and solves the requested waveform.",
        "timestamp": 120,
        "confidence": "reviewed",
        "evidence": "TRANSCRIPT_VERIFIED",
        "evidence_notes": "Captions downloaded from the authorized official channel.",
    }
    row.update(overrides)
    return row


def report_row(**overrides) -> dict:
    row = {
        "question_id": 101,
        "question_hash": QUESTION_HASH,
        "subject": "CST303",
        "module": 1,
        "old_url": "https://www.youtube.com/watch?v=oldvideo123",
        "proposed_url": f"https://www.youtube.com/watch?v={VIDEO_ID}&t=120s",
        "status": "REPLACE",
        "recommendation": {
            "video_id": VIDEO_ID,
            "url": f"https://www.youtube.com/watch?v={VIDEO_ID}&t=120s",
            "score": 86,
            "dimensions": dict(DIMENSIONS),
            "evidence": "TRANSCRIPT_VERIFIED",
            "confidence": "reviewed",
            "timestamp": 120,
            "reason": "Transcript demonstrates the bit transitions and solves the requested waveform.",
        },
        "content_screen": {VIDEO_ID: {"evidence": "TRANSCRIPT_VERIFIED", "reason": "concept overlap"}},
        "confidence": "reviewed",
        "reason": "Transcript demonstrates the bit transitions and solves the requested waveform.",
    }
    row.update(overrides)
    return row


@pytest.fixture()
def intake_input(tmp_path):
    report = write_jsonl(tmp_path / "report.jsonl", [report_row()])
    evidence = write_jsonl(tmp_path / "evidence.jsonl", [evidence_row()])
    reviews = write_jsonl(tmp_path / "reviews.jsonl", [review_row()])
    return report, evidence, reviews, tmp_path / "out"


def test_valid_evidence_and_review_are_accepted(intake_input):
    report, evidence, reviews, out_dir = intake_input
    summary = validate_intake(evidence, reviews, report, out_dir)

    assert summary["evidence_valid"] == 1 and summary["evidence_rejected"] == 0
    assert summary["reviews_valid"] == 1 and summary["reviews_rejected"] == 0
    assert summary["rejections"] == []
    clean_evidence = [json.loads(line) for line in (out_dir / "validated_evidence.jsonl").read_text().splitlines()]
    clean_reviews = [json.loads(line) for line in (out_dir / "validated_reviews.jsonl").read_text().splitlines()]
    assert clean_evidence[0]["video_id"] == VIDEO_ID
    assert clean_reviews[0]["score"] == 86
    assert clean_reviews[0]["question_hash"] == digest({"question_text": QUESTION_TEXT, "verified_answer": ""})
    saved = json.loads((out_dir / "summary.json").read_text())
    assert saved["reviews_valid"] == 1


@pytest.mark.parametrize("overrides, expected_code", [
    ({"source": "unknown"}, "unauthorized_source"),
    ({"source": "https://www.youtube.com/watch?v=" + VIDEO_ID, "authorization": False}, "unauthorized_evidence"),
    ({"transcript": None, "transcript_text": None}, "missing_transcript"),
    ({"transcript": [{"start_time": 0, "text": "short"}]}, "insufficient_transcript"),
    ({"transcript": "This is a fake transcript generated by a language model. No transcript available for this video."}, "suspicious_fabricated_transcript"),
    ({"transcript": " ".join(["example"] * 30)}, "suspicious_fabricated_transcript"),
    ({"availability": "unavailable"}, "unavailable_video"),
    ({"last_checked": "2020-01-01T00:00:00+00:00"}, "stale_evidence"),
    ({"video_id": "short"}, "invalid_video_id"),
])
def test_invalid_evidence_is_rejected(overrides, expected_code):
    code, _ = validate_evidence_record(evidence_row(**overrides))
    assert code == expected_code


@pytest.mark.parametrize("overrides, expected_code", [
    ({"question_hash": "0" * 64}, "question_hash_mismatch"),
    ({"transcript_hash": "f" * 64}, "transcript_hash_mismatch"),
    ({"dimensions": {**DIMENSIONS, "teaching": True}}, "invalid_dimensions"),
    ({"dimensions": {**DIMENSIONS, "relevance": 101}}, "invalid_dimensions"),
    ({"dimensions": {k: 50 for k in DIMENSIONS}}, "below_publish_threshold"),
    ({"reason": ""}, "invalid_reason"),
    ({"reason": "Sample review fabricated by a language model.", "timestamp": None}, "invalid_reason"),
    ({"timestamp": 999}, "timestamp_unverified"),
    ({"timestamp": "120"}, "invalid_timestamp"),
    ({"confidence": "insufficient"}, "invalid_confidence"),
    ({"evidence": "METADATA_ONLY"}, "invalid_evidence_level"),
    ({"evidence_notes": "placeholder"}, "invalid_evidence_notes"),
    ({"question_id": 999}, "unbound_question"),
])
def test_invalid_reviews_are_rejected(overrides, expected_code):
    code, _ = validate_review_record(
        review_row(**overrides), {101: QUESTION_HASH}, {VIDEO_ID: evidence_row()},
        {VIDEO_ID: {0, 120, 300}},
    )
    assert code == expected_code


def test_intake_rejects_reviews_without_valid_evidence_and_duplicates(tmp_path):
    report = write_jsonl(tmp_path / "report.jsonl", [report_row()])
    evidence = write_jsonl(tmp_path / "evidence.jsonl", [evidence_row()])
    reviews = write_jsonl(tmp_path / "reviews.jsonl", [
        review_row(video_id=OTHER_VIDEO_ID, transcript_hash="a" * 64),
        review_row(),
        review_row(),
    ])
    summary = validate_intake(evidence, reviews, report, tmp_path / "out")

    assert summary["evidence_valid"] == 1
    assert summary["reviews_valid"] == 1
    assert {r["code"] for r in summary["rejections"]} == {"missing_evidence", "duplicate_review"}
    assert [json.loads(line) for line in (tmp_path / "out/validated_reviews.jsonl").read_text().splitlines()][0]["video_id"] == VIDEO_ID


def test_intake_cli_writes_clean_outputs(tmp_path, monkeypatch, capsys):
    report = write_jsonl(tmp_path / "report.jsonl", [report_row()])
    evidence = write_jsonl(tmp_path / "evidence.jsonl", [evidence_row()])
    reviews = write_jsonl(tmp_path / "reviews.jsonl", [review_row()])
    out = tmp_path / "clean"
    monkeypatch.setattr(sys, "argv", [
        "video_review_intake.py", "--evidence", str(evidence), "--reviews", str(reviews),
        "--report", str(report), "--out-dir", str(out),
    ])
    intake_main()
    payload = json.loads(capsys.readouterr().out)
    assert payload["evidence_valid"] == 1 and payload["reviews_valid"] == 1
    assert (out / "validated_evidence.jsonl").exists()
    assert (out / "validated_reviews.jsonl").exists()
    assert (out / "summary.json").exists()


def test_dry_run_report_covers_all_decisions_and_never_touches_overlay(tmp_path, intake_input):
    report, evidence, reviews, out_dir = intake_input
    intake = validate_intake(evidence, reviews, report, out_dir)
    assert intake["reviews_valid"] == 1

    report_rows = [
        report_row(question_id=101, status="REPLACE"),
        report_row(
            question_id=102, question_hash=digest({"id": 102}), status="KEEP",
            old_url=f"https://www.youtube.com/watch?v={VIDEO_ID}", proposed_url=f"https://www.youtube.com/watch?v={VIDEO_ID}&t=120s",
            recommendation={
                "video_id": VIDEO_ID, "url": f"https://www.youtube.com/watch?v={VIDEO_ID}&t=120s",
                "score": 86, "dimensions": dict(DIMENSIONS), "evidence": "TRANSCRIPT_VERIFIED",
                "confidence": "reviewed", "timestamp": 120, "reason": "Retained verified explanation.",
            },
        ),
        report_row(question_id=103, question_hash=digest({"id": 103}), status="REVIEW", recommendation=None, proposed_url=None, content_screen={}),
        report_row(question_id=104, question_hash=digest({"id": 104}), status="REVIEW", recommendation=None, proposed_url=None, content_screen={VIDEO_ID: {"evidence": "TRANSCRIPT_VERIFIED", "reason": "overlap"}}),
    ]
    report_path = write_jsonl(tmp_path / "audit_report.jsonl", report_rows)
    review_rows = [review_row()] + [json.loads(line) for line in (out_dir / "validated_reviews.jsonl").read_text().splitlines()]
    review_rows[1].update(question_id=102, question_hash=digest({"id": 102}))
    reviews_path = write_jsonl(tmp_path / "validated_reviews.jsonl", review_rows)

    overlay = ROOT / "data/verified-question-videos.json"
    before = overlay.read_bytes() if overlay.exists() else None
    out_md = tmp_path / "dry_run.md"
    summary = build_report(report_path, reviews_path, out_md, out_dir / "validated_evidence.jsonl")

    assert summary == {
        "total_rows": 4,
        "verified_replacements": 1,
        "retained": 1,
        "manual_review": 1,
        "evidence_gaps": 1,
        "validated_reviews": 2,
        "report_path": str(report_path),
        "reviews_path": str(reviews_path),
        "output_path": str(out_md),
        "dry_run_only": True,
    }
    text = out_md.read_text()
    for expected in ("VERIFIED_REPLACEMENT (1)", "RETAINED (1)", "MANUAL_REVIEW (1)", "EVIDENCE_GAP (1)"):
        assert expected in text
    for expected in ("question_id", "subject", "module", "old URL", "proposed URL", "score", "dimensions", "evidence", "confidence", "timestamp", "reason", "decision"):
        assert expected in text
    assert f"| 101 | CST303 | 1 | {report_rows[0]['old_url']} | {report_rows[0]['proposed_url']} | 86 |" in text
    assert json.loads((tmp_path / "dry_run.summary.json").read_text())["verified_replacements"] == 1
    assert (overlay.read_bytes() if overlay.exists() else None) == before


def test_report_builder_refuses_production_output(tmp_path):
    with pytest.raises(ValueError, match="production"):
        build_report(
            tmp_path / "report.jsonl", tmp_path / "reviews.jsonl",
            ROOT / "data/verified-question-videos.json",
        )
