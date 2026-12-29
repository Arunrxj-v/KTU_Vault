import copy

import pytest

from audit.video_quality import (
    DIMENSION_WEIGHTS,
    MANDATORY_REJECTIONS,
    MAX_SCORE,
    MODEL_DIMENSIONS,
    evaluate_media,
    evaluate_video,
)


def make_media(
    *,
    audio_status="passed",
    visual_status="passed",
    audio_checks=None,
    unintelligible=False,
    unreadable=False,
):
    if audio_checks is None:
        audio_checks = {
            name: {"status": "passed", "value": 1, "threshold": "x", "detail": "ok"}
            for name in (
                "integrated_loudness",
                "true_peak",
                "clipping",
                "snr",
                "silence",
                "speech_band",
                "consistency",
            )
        }
    return {
        "schema_version": 1,
        "file": "sample.mp4",
        "analyzed_at": "2026-01-01T00:00:00Z",
        "probe": {
            "duration_seconds": 120.0,
            "width": 1280,
            "height": 720,
            "fps": 30.0,
            "video_codec": "h264",
            "audio_codec": "aac",
            "bitrate": 500000,
        },
        "audio": {
            "metrics": {"integrated_lufs": -16.0, "snr_db": 25.0},
            "checks": audio_checks,
            "status": audio_status,
            "unintelligible": unintelligible,
            "reasons": [],
        },
        "visual": {
            "metrics": {"sample_count": 12, "resolution": "1280x720"},
            "checks": {"sharpness": {"status": "passed"}},
            "status": visual_status,
            "unreadable_teaching_material": unreadable,
            "evidence_frames": ["frame_000.jpg"],
            "reasons": [],
        },
        "evidence_status": {"audio": audio_status, "visual": visual_status},
    }


def make_review(*, confidence="high", scores=None, flags=None, reasons=None, evidence=None):
    scores = scores or {}
    flags = flags or {}
    dimensions = {}
    for dim in MODEL_DIMENSIONS:
        dimensions[dim] = {
            "score": scores.get(dim, DIMENSION_WEIGHTS[dim]),
            "reason": f"{dim} looks strong",
            "evidence": "board frames and transcript",
        }
    mandatory = {flag: flags.get(flag, False) for flag in MANDATORY_REJECTIONS}
    return {
        "dimensions": dimensions,
        "mandatory_rejection_flags": mandatory,
        "confidence": confidence,
        "reasons": reasons if reasons is not None else ["clear lesson"],
        "evidence": evidence if evidence is not None else {"frames": ["frame_000.jpg"]},
    }


QUESTION = {
    "question_text": "Explain the OSI reference model layers.",
    "subject_code": "CST303",
    "subject_name": "Computer Networks",
    "module": 1,
    "topic": "OSI model",
}
VIDEO = {"video_id": "abcdefghijk", "url": "https://youtu.be/abcdefghijk", "title": "OSI layers"}
TRANSCRIPT = {
    "source": "captions",
    "language": "en",
    "text": "The OSI reference model has seven layers. The application layer is at the top. "
    "Each layer provides services to the layer above it.",
    "word_count": 24,
}


def test_all_pass_review_is_recommended():
    result = evaluate_video(QUESTION, VIDEO, make_media(), TRANSCRIPT, make_review())
    assert result["status"] == "recommended"
    assert result["total_score"] == MAX_SCORE == 100
    assert result["max_score"] == 100
    assert result["minimum_score"] == 80
    assert result["mandatory_rejections"] == []
    assert result["unresolved_checks"] == []
    assert result["confidence"] == "high"
    assert set(result["dimensions"]) == set(DIMENSION_WEIGHTS)
    assert all(entry["status"] == "passed" for entry in result["dimensions"].values())
    assert all(entry["status"] == "passed" for entry in result["checks"].values())
    assert result["evidence"]["transcript"]["source"] == "captions"
    assert "DETERMINISTIC MEDIA EVIDENCE" in result["evidence"]["media_summary"]


def test_mandatory_flag_rejects_high_score():
    review = make_review(flags={"academically_incorrect": True})
    result = evaluate_video(QUESTION, VIDEO, make_media(), TRANSCRIPT, review)
    assert result["status"] == "rejected"
    assert result["total_score"] == 100
    assert result["mandatory_rejections"] == ["academically_incorrect"]
    assert result["checks"]["academically_incorrect"]["status"] == "failed"
    assert any("academically_incorrect" in reason for reason in result["reasons"])


def test_audio_clarity_scaling_and_unintelligible_rejection():
    checks = {
        name: {"status": "passed" if name != "snr" else "failed", "detail": "x"}
        for name in (
            "integrated_loudness", "true_peak", "clipping", "snr",
            "silence", "speech_band", "consistency",
        )
    }
    quiet_media = make_media(audio_status="failed", audio_checks=checks)
    quiet = evaluate_video(QUESTION, VIDEO, quiet_media, TRANSCRIPT, make_review())
    assert quiet["dimensions"]["audio_clarity"]["status"] == "failed"
    assert quiet["dimensions"]["audio_clarity"]["score"] == round(6 / 7 * 15, 2)
    assert quiet["status"] == "rejected"
    assert "unintelligible_audio" not in quiet["mandatory_rejections"]
    assert quiet["checks"]["unintelligible_audio"]["status"] == "passed"

    unintelligible_media = make_media(
        audio_status="failed", audio_checks=checks, unintelligible=True
    )
    unintelligible = evaluate_video(
        QUESTION, VIDEO, unintelligible_media, TRANSCRIPT, make_review()
    )
    assert unintelligible["dimensions"]["audio_clarity"]["status"] == "failed"
    assert unintelligible["dimensions"]["audio_clarity"]["score"] == 0.0
    assert unintelligible["status"] == "rejected"
    assert "unintelligible_audio" in unintelligible["mandatory_rejections"]
    assert unintelligible["checks"]["unintelligible_audio"]["status"] == "failed"


def test_missing_transcript_makes_evaluation_unverified():
    result = evaluate_video(QUESTION, VIDEO, make_media(), None, make_review())
    assert result["status"] == "unverified"
    assert result["dimensions"]["academic_accuracy"]["status"] == "unverified"
    assert result["dimensions"]["academic_accuracy"]["score"] == 0.0
    assert "academic_accuracy" in result["unresolved_checks"]
    assert result["confidence"] == "low"
    assert result["status"] != "recommended"


def test_missing_media_leaves_audio_unverified():
    result = evaluate_video(QUESTION, VIDEO, None, TRANSCRIPT, make_review())
    assert result["status"] == "unverified"
    assert result["dimensions"]["audio_clarity"]["status"] == "unverified"
    assert result["dimensions"]["audio_clarity"]["score"] == 0.0
    assert "audio_clarity" in result["unresolved_checks"]
    assert "unintelligible_audio" in result["unresolved_checks"]
    assert result["checks"]["unintelligible_audio"]["status"] == "unverified"
    assert result["confidence"] == "low"


def test_deterministic_visual_failure_overrides_model_score():
    media = make_media(visual_status="failed", unreadable=True)
    result = evaluate_video(QUESTION, VIDEO, media, TRANSCRIPT, make_review())
    assert result["dimensions"]["visual_readability"]["status"] == "failed"
    assert result["status"] == "rejected"
    assert "unreadable_essential_visual" in result["mandatory_rejections"]
    assert "deterministic visual analysis failed" in result["dimensions"]["visual_readability"]["reason"]

    # Even without the unreadable flag, deterministic visual status failed forces failure.
    media_failed = make_media(visual_status="failed", unreadable=False)
    result2 = evaluate_video(QUESTION, VIDEO, media_failed, TRANSCRIPT, make_review())
    assert result2["dimensions"]["visual_readability"]["status"] == "failed"
    assert result2["status"] == "rejected"


def test_low_confidence_and_below_threshold_need_manual_review():
    low_conf = evaluate_video(
        QUESTION, VIDEO, make_media(), TRANSCRIPT, make_review(confidence="low")
    )
    assert low_conf["status"] == "manual_review"
    assert low_conf["total_score"] == 100
    assert low_conf["confidence"] == "low"

    threshold_scores = {
        "academic_accuracy": 14,
        "question_relevance": 14,
        "explanation_quality": 14,
        "visual_readability": 10.5,
        "language_accessibility": 3.5,
        "exam_usefulness": 3.5,
    }
    below = evaluate_video(
        QUESTION,
        VIDEO,
        make_media(),
        TRANSCRIPT,
        make_review(scores=threshold_scores),
    )
    assert below["total_score"] == 74.5
    assert all(entry["status"] == "passed" for entry in below["dimensions"].values())
    assert below["status"] == "manual_review"


def test_invalid_model_reviews_raise_value_error():
    valid = make_review()

    bad_cases = []
    bad_cases.append([])

    missing_dim = copy.deepcopy(valid)
    del missing_dim["dimensions"]["question_relevance"]
    bad_cases.append(missing_dim)

    too_high = copy.deepcopy(valid)
    too_high["dimensions"]["academic_accuracy"]["score"] = 21
    bad_cases.append(too_high)

    negative = copy.deepcopy(valid)
    negative["dimensions"]["exam_usefulness"]["score"] = -1
    bad_cases.append(negative)

    bool_score = copy.deepcopy(valid)
    bool_score["dimensions"]["exam_usefulness"]["score"] = True
    bad_cases.append(bool_score)

    string_score = copy.deepcopy(valid)
    string_score["dimensions"]["exam_usefulness"]["score"] = "4"
    bad_cases.append(string_score)

    missing_flag = copy.deepcopy(valid)
    del missing_flag["mandatory_rejection_flags"]["wrong_subject_context"]
    bad_cases.append(missing_flag)

    bad_flag_type = copy.deepcopy(valid)
    bad_flag_type["mandatory_rejection_flags"]["wrong_subject_context"] = "false"
    bad_cases.append(bad_flag_type)

    missing_reasons = copy.deepcopy(valid)
    del missing_reasons["reasons"]
    bad_cases.append(missing_reasons)

    missing_evidence = copy.deepcopy(valid)
    del missing_evidence["evidence"]
    bad_cases.append(missing_evidence)

    bad_confidence = copy.deepcopy(valid)
    bad_confidence["confidence"] = "certain"
    bad_cases.append(bad_confidence)

    heard_audio_bool = copy.deepcopy(valid)
    heard_audio_bool["heard_audio"] = True
    bad_cases.append(heard_audio_bool)

    heard_audio_text = copy.deepcopy(valid)
    heard_audio_text["reasons"] = ["I listened to the audio and it was clear."]
    bad_cases.append(heard_audio_text)

    heard_audio_dimension = copy.deepcopy(valid)
    heard_audio_dimension["dimensions"]["explanation_quality"]["reason"] = (
        "The narrator's voice was clear throughout."
    )
    # This wording does not explicitly claim hearing; ensure it still raises only
    # when it claims audio perception, so keep explicit claim below instead.
    explicit_audio_claim = copy.deepcopy(valid)
    explicit_audio_claim["dimensions"]["explanation_quality"]["reason"] = (
        "I heard the audio explanation clearly."
    )
    bad_cases.append(explicit_audio_claim)

    for case in bad_cases:
        with pytest.raises(ValueError):
            evaluate_video(QUESTION, VIDEO, make_media(), TRANSCRIPT, case)

    # A review that merely mentions audio quality as a constraint is not claiming
    # to have heard it, so it remains valid.
    benign = evaluate_video(
        QUESTION,
        VIDEO,
        make_media(),
        TRANSCRIPT,
        heard_audio_dimension,
    )
    assert benign["status"] == "recommended"


def test_evaluate_media_summary_is_deterministic():
    media = make_media()
    first = evaluate_media(media)
    second = evaluate_media(media)
    assert first == second
    assert "status=passed" in first
    assert "unintelligible=false" in first
    assert "unreadable_teaching_material=false" in first
    assert "Audio check integrated_loudness" in first
    assert "unavailable" in evaluate_media(None)
