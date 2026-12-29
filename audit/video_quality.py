"""Rubric scoring and evidence fusion for KTU Vault video recommendations.

No network calls and no model calls live here: this module only validates a
vision-capable teaching review and fuses it with deterministic media evidence
from :mod:`audit.media_quality`.

Expected ``teaching_review`` JSON contract
------------------------------------------
``evaluate_video`` accepts a strict review object with:

* dimension scores (0..max) for ``academic_accuracy``,
  ``question_relevance``, ``explanation_quality``, ``visual_readability``,
  ``language_accessibility`` and ``exam_usefulness`` (either under
  ``dimensions`` / ``scores`` or as top-level keys; each entry may be a number
  or ``{"score": number, "reason": str, "evidence": ...}``);
* boolean flags for every mandatory rejection condition (under
  ``mandatory_rejection_flags`` / ``flags`` or top-level keys);
* ``reasons`` (list of strings) and ``evidence`` (dict/list/string);
* optional ``confidence`` in ``high|medium|low`` (defaults to ``medium``).

Audio clarity is never taken from the model.  A review that claims to have
heard/listened to audio is rejected with ``ValueError``.  Invalid types,
missing required dimensions/flags, out-of-range scores and non-finite numbers
also raise ``ValueError``.
"""
from __future__ import annotations

import math
import re
from typing import Any

DIMENSION_WEIGHTS: dict[str, float] = {
    "academic_accuracy": 20.0,
    "question_relevance": 20.0,
    "explanation_quality": 20.0,
    "audio_clarity": 15.0,
    "visual_readability": 15.0,
    "language_accessibility": 5.0,
    "exam_usefulness": 5.0,
}
MODEL_DIMENSIONS = [
    "academic_accuracy",
    "question_relevance",
    "explanation_quality",
    "visual_readability",
    "language_accessibility",
    "exam_usefulness",
]
DIMENSION_ORDER = [
    "academic_accuracy",
    "question_relevance",
    "explanation_quality",
    "audio_clarity",
    "visual_readability",
    "language_accessibility",
    "exam_usefulness",
]
MANDATORY_REJECTIONS = [
    "unintelligible_audio",
    "unreadable_essential_visual",
    "academically_incorrect",
    "wrong_subject_context",
    "misleading_teaching",
    "insufficient_relevant_content",
]
MINIMUM_RECOMMENDED_SCORE = 80.0
MAX_SCORE = sum(DIMENSION_WEIGHTS.values())
PASS_FRACTION = 0.7
AUDIO_CHECK_COUNT = 7

_AUDIO_CLAIM_PATTERNS = [
    re.compile(r"\bi\s+(?:have\s+)?listened\b", re.I),
    re.compile(r"\bwe\s+(?:have\s+)?listened\b", re.I),
    re.compile(r"\blistened\s+to\s+(?:the\s+)?(?:audio|video|narration|sound|lecture)\b", re.I),
    re.compile(r"\b(?:i|we)\s+(?:have\s+)?heard\s+(?:the\s+)?(?:audio|sound|narration|voice|lecture|video)\b", re.I),
    re.compile(r"\b(?:i|we)\s+(?:can\s+)?hear\s+(?:the\s+)?(?:audio|sound|narration|voice|lecture|video|speaker|teacher)\b", re.I),
    re.compile(r"\bheard\s+(?:the\s+)?audio\b", re.I),
    re.compile(r"\blistening\s+to\s+(?:the\s+)?(?:audio|narration|sound)\b", re.I),
    re.compile(r"\baudio\s+(?:was|is)\s+(?:clear|audible|intelligible|inaudible|loud|quiet|good|bad|poor|excellent)\b", re.I),
    re.compile(r"\b(?:audio|sound|narration)\s+(?:clarity|quality)\s+(?:was|is)\s+(?:good|clear|poor|bad|excellent|acceptable)\b", re.I),
    re.compile(r"\bauditory\s+review\b", re.I),
]


def _is_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def _require_bool(value: Any, label: str) -> bool:
    if not isinstance(value, bool):
        raise ValueError(f"teaching_review flag {label!r} must be a boolean")
    return value


def _check_audio_claims(review: dict[str, Any]) -> None:
    claim_keys = {
        "heard_audio",
        "audio_heard",
        "audio_perceived",
        "claims_heard_audio",
        "claims_to_have_heard_audio",
        "listened_to_audio",
        "audio_reviewed",
        "audio_evaluated",
        "heard_sound",
        "can_hear_audio",
    }

    def walk(value: Any, parent_key: str = "") -> None:
        if isinstance(value, dict):
            for key, child in value.items():
                norm = re.sub(r"[^a-z0-9]+", "_", str(key).lower()).strip("_")
                if norm in claim_keys and child:
                    raise ValueError(
                        "teaching_review must not claim to have heard audio; "
                        "audio quality is measured deterministically"
                    )
                if (
                    isinstance(child, bool)
                    and child
                    and "audio" in norm
                    and any(part in norm for part in ("heard", "hear", "listen", "perceiv"))
                ):
                    raise ValueError(
                        "teaching_review must not claim to have heard audio; "
                        "audio quality is measured deterministically"
                    )
                walk(child, norm)
        elif isinstance(value, list):
            for item in value:
                walk(item, parent_key)
        elif isinstance(value, str):
            for pattern in _AUDIO_CLAIM_PATTERNS:
                if pattern.search(value):
                    raise ValueError(
                        "teaching_review must not claim to have heard audio; "
                        "audio quality is measured deterministically"
                    )

    walk(review)


def _extract_dimension_entry(value: Any, dimension: str, max_weight: float) -> dict[str, Any]:
    reason = ""
    evidence: Any = None
    if isinstance(value, dict):
        if "score" not in value:
            raise ValueError(f"teaching_review dimension {dimension!r} is missing 'score'")
        raw_score = value.get("score")
        raw_reason = value.get("reason", value.get("rationale", ""))
        if raw_reason is not None and not isinstance(raw_reason, str):
            raise ValueError(f"teaching_review dimension {dimension!r} reason must be a string")
        reason = raw_reason or ""
        evidence = value.get("evidence")
    elif _is_number(value):
        raw_score = value
    else:
        raise ValueError(
            f"teaching_review dimension {dimension!r} must be a number or an object with 'score'"
        )

    if not _is_number(raw_score):
        raise ValueError(f"teaching_review dimension {dimension!r} score must be numeric")
    score = float(raw_score)
    if not math.isfinite(score):
        raise ValueError(f"teaching_review dimension {dimension!r} score must be finite")
    if score < 0.0 or score > max_weight:
        raise ValueError(
            f"teaching_review dimension {dimension!r} score {score} is outside 0..{max_weight:g}"
        )
    return {"score": score, "reason": reason, "evidence": evidence}


def validate_teaching_review(review: Any) -> dict[str, Any]:
    """Validate and normalize a model teaching review.

    Raises ``ValueError`` with a useful message for missing/invalid dimensions,
    flags, reasons, evidence, confidence or any claim to have heard audio.
    """
    return _normalize_review(review)


def _normalize_review(review: Any) -> dict[str, Any]:
    if not isinstance(review, dict):
        raise ValueError("teaching_review must be a JSON object")
    _check_audio_claims(review)

    dims_container: Any = None
    for key in ("dimensions", "scores", "dimension_scores"):
        if key in review:
            dims_container = review[key]
            break
    if dims_container is not None:
        if not isinstance(dims_container, dict):
            raise ValueError("teaching_review dimensions must be an object")
        dimension_source = dims_container
        allow_top_level = False
    else:
        dimension_source = review
        allow_top_level = True

    dimensions: dict[str, dict[str, Any]] = {}
    for dimension in MODEL_DIMENSIONS:
        max_weight = DIMENSION_WEIGHTS[dimension]
        if dimension in dimension_source:
            value = dimension_source[dimension]
        elif allow_top_level and dimension in review:
            value = review[dimension]
        else:
            raise ValueError(f"teaching_review is missing dimension {dimension!r}")
        dimensions[dimension] = _extract_dimension_entry(value, dimension, max_weight)

    flags_container: Any = None
    flags_key: str | None = None
    for key in (
        "mandatory_rejection_flags",
        "rejection_flags",
        "flags",
        "mandatory_rejections",
    ):
        if key in review:
            flags_container = review[key]
            flags_key = key
            break

    flags: dict[str, bool]
    if flags_container is not None:
        if isinstance(flags_container, dict):
            flags = {}
            for flag in MANDATORY_REJECTIONS:
                if flag not in flags_container:
                    raise ValueError(f"teaching_review is missing mandatory rejection flag {flag!r}")
                flags[flag] = _require_bool(flags_container[flag], flag)
        elif isinstance(flags_container, list):
            # Also accept the output-style list of triggered rejection names.
            flags = {flag: False for flag in MANDATORY_REJECTIONS}
            for item in flags_container:
                if not isinstance(item, str) or item not in MANDATORY_REJECTIONS:
                    raise ValueError(
                        f"teaching_review {flags_key} list contains invalid condition {item!r}"
                    )
                flags[item] = True
        else:
            raise ValueError("teaching_review mandatory rejection flags must be an object or list")
    else:
        flags = {}
        for flag in MANDATORY_REJECTIONS:
            if flag not in review:
                raise ValueError(f"teaching_review is missing mandatory rejection flag {flag!r}")
            flags[flag] = _require_bool(review[flag], flag)

    if "reasons" not in review:
        raise ValueError("teaching_review is missing 'reasons'")
    reasons = review.get("reasons")
    if not isinstance(reasons, list) or any(not isinstance(item, str) for item in reasons):
        raise ValueError("teaching_review 'reasons' must be a list of strings")

    if "evidence" not in review:
        raise ValueError("teaching_review is missing 'evidence'")
    evidence = review.get("evidence")
    if not isinstance(evidence, (dict, list, str)):
        raise ValueError("teaching_review 'evidence' must be an object, list or string")

    raw_confidence = review.get("confidence", "medium")
    if raw_confidence is None:
        raw_confidence = "medium"
    if not isinstance(raw_confidence, str) or raw_confidence.lower() not in {"high", "medium", "low"}:
        raise ValueError("teaching_review confidence must be high, medium or low")
    confidence = raw_confidence.lower()

    return {
        "dimensions": dimensions,
        "flags": flags,
        "confidence": confidence,
        "reasons": list(reasons),
        "evidence": evidence,
    }


def _normalize_transcript(transcript: Any) -> tuple[dict[str, Any] | None, bool]:
    if not isinstance(transcript, dict):
        return None, False
    text = transcript.get("text")
    if not isinstance(text, str) or not text.strip():
        return None, False
    word_count_raw = transcript.get("word_count")
    if _is_number(word_count_raw) and math.isfinite(float(word_count_raw)) and float(word_count_raw) >= 1:
        word_count = int(word_count_raw)
    else:
        word_count = len(text.split())
    if word_count < 1:
        return None, False
    source = transcript.get("source")
    language = transcript.get("language")
    return (
        {
            "source": source if isinstance(source, str) else None,
            "language": language if isinstance(language, str) else None,
            "word_count": word_count,
            "text_excerpt": text.strip()[:400],
        },
        True,
    )


def _audio_dimension(media: Any) -> dict[str, Any]:
    if not isinstance(media, dict) or not isinstance(media.get("audio"), dict):
        return {
            "score": 0.0,
            "max": DIMENSION_WEIGHTS["audio_clarity"],
            "status": "unverified",
            "reason": "deterministic media audio analysis is missing",
        }
    audio = media["audio"]
    status = audio.get("status")
    checks = audio.get("checks") if isinstance(audio.get("checks"), dict) else {}
    unintelligible = bool(audio.get("unintelligible"))
    passed_checks = sum(
        1
        for entry in checks.values()
        if isinstance(entry, dict) and entry.get("status") == "passed"
    )
    if not checks and status == "passed":
        # Tolerate a minimal passed fixture lacking per-check details.
        passed_checks = AUDIO_CHECK_COUNT
    score = round((passed_checks / AUDIO_CHECK_COUNT) * DIMENSION_WEIGHTS["audio_clarity"], 2)
    if unintelligible:
        score = 0.0
        return {
            "score": 0.0,
            "max": DIMENSION_WEIGHTS["audio_clarity"],
            "status": "failed",
            "reason": "audio is flagged unintelligible by deterministic analysis",
        }
    if status == "passed":
        return {
            "score": score,
            "max": DIMENSION_WEIGHTS["audio_clarity"],
            "status": "passed",
            "reason": (
                f"{passed_checks}/{AUDIO_CHECK_COUNT} deterministic audio checks passed "
                f"({score}/{DIMENSION_WEIGHTS['audio_clarity']:g})."
            ),
        }
    if status == "failed":
        failed_names = [
            name
            for name, entry in checks.items()
            if isinstance(entry, dict) and entry.get("status") == "failed"
        ]
        failed_text = ", ".join(sorted(failed_names)) if failed_names else "unspecified check"
        return {
            "score": score,
            "max": DIMENSION_WEIGHTS["audio_clarity"],
            "status": "failed",
            "reason": (
                f"{passed_checks}/{AUDIO_CHECK_COUNT} deterministic audio checks passed; "
                f"failed checks: {failed_text}."
            ),
        }
    return {
        "score": 0.0,
        "max": DIMENSION_WEIGHTS["audio_clarity"],
        "status": "unverified",
        "reason": "deterministic audio analysis did not produce a verifiable result",
    }


def _model_dimension(
    review: dict[str, Any] | None,
    dimension: str,
) -> dict[str, float | str]:
    max_weight = DIMENSION_WEIGHTS[dimension]
    if review is None:
        return {
            "score": 0.0,
            "max": max_weight,
            "status": "unverified",
            "reason": "teaching_review is missing",
        }
    entry = review["dimensions"][dimension]
    score = round(float(entry["score"]), 2)
    threshold = PASS_FRACTION * max_weight
    passed = score + 1e-9 >= threshold
    reason = entry.get("reason") or (
        f"teaching_review score {score:g}/{max_weight:g} "
        f"{'meets' if passed else 'is below'} the 70% threshold ({threshold:g})."
    )
    return {
        "score": score,
        "max": max_weight,
        "status": "passed" if passed else "failed",
        "reason": reason,
    }


def _format_value(value: Any) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, float):
        if not math.isfinite(value):
            return "null"
        return f"{value:.4f}".rstrip("0").rstrip(".")
    if value is None:
        return "null"
    if isinstance(value, (dict, list)):
        return str(value)
    return str(value)


def evaluate_media(media: dict | None) -> str:
    """Build a deterministic textual evidence summary for model prompts."""
    if not isinstance(media, dict):
        return "MEDIA EVIDENCE: unavailable (no deterministic media analysis provided)."

    lines: list[str] = [
        "DETERMINISTIC MEDIA EVIDENCE",
        "Audio was measured with FFmpeg/numpy; the vision model did not hear audio.",
    ]
    probe = media.get("probe")
    if isinstance(probe, dict):
        lines.append(
            "Probe: "
            + ", ".join(
                f"{key}={_format_value(probe.get(key))}"
                for key in (
                    "duration_seconds",
                    "width",
                    "height",
                    "fps",
                    "video_codec",
                    "audio_codec",
                    "bitrate",
                )
            )
        )

    audio = media.get("audio")
    if isinstance(audio, dict):
        lines.append(
            "Audio: status="
            + _format_value(audio.get("status"))
            + ", unintelligible="
            + _format_value(bool(audio.get("unintelligible")))
        )
        metrics = audio.get("metrics") if isinstance(audio.get("metrics"), dict) else {}
        if metrics:
            lines.append(
                "Audio metrics: "
                + ", ".join(
                    f"{key}={_format_value(metrics.get(key))}" for key in sorted(metrics)
                )
            )
        checks = audio.get("checks") if isinstance(audio.get("checks"), dict) else {}
        for name in sorted(checks):
            entry = checks[name]
            if isinstance(entry, dict):
                lines.append(
                    f"Audio check {name}: status={_format_value(entry.get('status'))}, "
                    f"value={_format_value(entry.get('value'))}, "
                    f"detail={_format_value(entry.get('detail'))}"
                )
        reasons = audio.get("reasons")
        if isinstance(reasons, list) and reasons:
            lines.append(
                "Audio reasons: " + " | ".join(_format_value(item) for item in reasons)
            )
    else:
        lines.append("Audio: unavailable")

    visual = media.get("visual")
    if isinstance(visual, dict):
        lines.append(
            "Visual: status="
            + _format_value(visual.get("status"))
            + ", unreadable_teaching_material="
            + _format_value(bool(visual.get("unreadable_teaching_material")))
        )
        metrics = visual.get("metrics") if isinstance(visual.get("metrics"), dict) else {}
        if metrics:
            lines.append(
                "Visual metrics: "
                + ", ".join(
                    f"{key}={_format_value(metrics.get(key))}" for key in sorted(metrics)
                )
            )
        checks = visual.get("checks") if isinstance(visual.get("checks"), dict) else {}
        for name in sorted(checks):
            entry = checks[name]
            if isinstance(entry, dict):
                lines.append(
                    f"Visual check {name}: status={_format_value(entry.get('status'))}, "
                    f"value={_format_value(entry.get('value'))}, "
                    f"detail={_format_value(entry.get('detail'))}"
                )
        reasons = visual.get("reasons")
        if isinstance(reasons, list) and reasons:
            lines.append(
                "Visual reasons: " + " | ".join(_format_value(item) for item in reasons)
            )
    else:
        lines.append("Visual: unavailable")

    evidence_status = media.get("evidence_status")
    if isinstance(evidence_status, dict):
        lines.append(
            "Evidence status: audio="
            + _format_value(evidence_status.get("audio"))
            + ", visual="
            + _format_value(evidence_status.get("visual"))
        )
    return "\n".join(lines)


def _confidence_rank(value: str) -> int:
    return {"low": 1, "medium": 2, "high": 3}.get(value, 1)


def _rank_to_confidence(rank: int) -> str:
    if rank >= 3:
        return "high"
    if rank == 2:
        return "medium"
    return "low"


def evaluate_video(
    question: dict,
    video: dict,
    media: dict | None,
    transcript: dict | None,
    teaching_review: dict | None,
) -> dict[str, Any]:
    """Fuse deterministic media evidence, transcript availability and model review."""
    if question is None:
        question = {}
    if video is None:
        video = {}
    if not isinstance(question, dict):
        raise ValueError("question must be a dict")
    if not isinstance(video, dict):
        raise ValueError("video must be a dict")

    review = _normalize_review(teaching_review) if teaching_review is not None else None
    transcript_info, has_transcript = _normalize_transcript(transcript)

    dimensions: dict[str, dict[str, Any]] = {}
    for dimension in DIMENSION_ORDER:
        if dimension == "audio_clarity":
            dimensions[dimension] = _audio_dimension(media)
        else:
            dimensions[dimension] = _model_dimension(review, dimension)

    # Without a transcript, academic correctness cannot be fully verified even
    # if the vision review is confident from board frames alone.
    academic = dimensions["academic_accuracy"]
    if review is not None and academic["status"] == "passed" and not has_transcript:
        academic["status"] = "unverified"
        academic["score"] = 0.0
        academic["reason"] = (
            "transcript is missing; academic accuracy cannot be verified from frames alone "
            "(model score not credited)"
        )
    elif review is None and not has_transcript:
        academic["reason"] = "teaching_review and transcript are both missing"

    # Deterministic visual failure overrides a generous model visual score.
    visual_dim = dimensions["visual_readability"]
    visual_deterministic = None
    if isinstance(media, dict) and isinstance(media.get("visual"), dict):
        visual_deterministic = media["visual"]
    visual_det_failed = bool(
        isinstance(visual_deterministic, dict) and visual_deterministic.get("status") == "failed"
    )
    if visual_det_failed and review is not None:
        visual_dim["status"] = "failed"
        visual_dim["reason"] = (
            "deterministic visual analysis failed "
            f"({'; '.join(visual_deterministic.get('reasons') or ['visual check failed'])}); "
            "visual_readability is failed regardless of the model score"
        )

    audio_media = None
    if isinstance(media, dict) and isinstance(media.get("audio"), dict):
        audio_media = media["audio"]
    audio_unintelligible = bool(audio_media and audio_media.get("unintelligible"))

    checks: dict[str, dict[str, str]] = {}
    model_flags = review["flags"] if review is not None else {}
    review_present = review is not None

    # unintelligible_audio: deterministic evidence primary; model flag can also reject.
    if audio_unintelligible:
        checks["unintelligible_audio"] = {
            "status": "failed",
            "evidence": "deterministic audio analysis flagged audio as unintelligible",
        }
    elif model_flags.get("unintelligible_audio"):
        checks["unintelligible_audio"] = {
            "status": "failed",
            "evidence": "teaching_review flagged unintelligible_audio",
        }
    elif audio_media is None or audio_media.get("status") == "unverified":
        checks["unintelligible_audio"] = {
            "status": "unverified",
            "evidence": "deterministic audio analysis is unavailable/unverified",
        }
    else:
        checks["unintelligible_audio"] = {
            "status": "passed",
            "evidence": "deterministic audio analysis did not flag unintelligible audio",
        }

    # unreadable_essential_visual: deterministic flags or review flag.
    visual_unreadable = bool(
        isinstance(visual_deterministic, dict)
        and visual_deterministic.get("unreadable_teaching_material")
    )
    if visual_unreadable:
        checks["unreadable_essential_visual"] = {
            "status": "failed",
            "evidence": "deterministic visual analysis flagged unreadable teaching material",
        }
    elif model_flags.get("unreadable_essential_visual"):
        checks["unreadable_essential_visual"] = {
            "status": "failed",
            "evidence": "teaching_review flagged unreadable_essential_visual",
        }
    elif review_present:
        checks["unreadable_essential_visual"] = {
            "status": "passed",
            "evidence": "teaching_review reported no unreadable essential visuals",
        }
    elif visual_deterministic is not None:
        checks["unreadable_essential_visual"] = {
            "status": "passed",
            "evidence": "deterministic visual analysis did not flag unreadable teaching material",
        }
    else:
        checks["unreadable_essential_visual"] = {
            "status": "unverified",
            "evidence": "visual analysis and teaching_review are unavailable",
        }

    for flag in (
        "academically_incorrect",
        "wrong_subject_context",
        "misleading_teaching",
        "insufficient_relevant_content",
    ):
        if not review_present:
            checks[flag] = {
                "status": "unverified",
                "evidence": "teaching_review is missing",
            }
        elif model_flags.get(flag):
            checks[flag] = {
                "status": "failed",
                "evidence": f"teaching_review flagged {flag}",
            }
        else:
            checks[flag] = {
                "status": "passed",
                "evidence": f"teaching_review did not flag {flag}",
            }

    mandatory_rejections = [
        name for name in MANDATORY_REJECTIONS if checks[name]["status"] == "failed"
    ]

    unresolved_checks: list[str] = []
    for dimension in DIMENSION_ORDER:
        if dimensions[dimension]["status"] == "unverified":
            unresolved_checks.append(dimension)
    for name in MANDATORY_REJECTIONS:
        if checks[name]["status"] == "unverified" and name not in unresolved_checks:
            unresolved_checks.append(name)
    if not has_transcript and "transcript" not in unresolved_checks:
        # Keep academic_accuracy in unresolved; transcript availability is also
        # exposed in evidence, but the dimension itself is the required check.
        pass

    total_score = round(
        sum(float(dimensions[name]["score"]) for name in DIMENSION_ORDER), 2
    )

    confidence = review["confidence"] if review is not None else "low"
    confidence_rank = _confidence_rank(confidence)
    if media is None or not has_transcript or unresolved_checks:
        confidence_rank = min(confidence_rank, _confidence_rank("low"))
    if review is None:
        confidence_rank = _confidence_rank("low")
    confidence = _rank_to_confidence(confidence_rank)

    reasons: list[str] = []
    for name in mandatory_rejections:
        reasons.append(f"Mandatory rejection {name}: {checks[name]['evidence']}")

    failed_dimensions = [
        name for name in DIMENSION_ORDER if dimensions[name]["status"] == "failed"
    ]
    for name in failed_dimensions:
        reasons.append(f"Dimension {name} failed: {dimensions[name]['reason']}")

    unverified_dimensions = [
        name for name in DIMENSION_ORDER if dimensions[name]["status"] == "unverified"
    ]
    for name in unverified_dimensions:
        if name not in failed_dimensions:
            reasons.append(f"Dimension {name} unverified: {dimensions[name]['reason']}")
    for name in MANDATORY_REJECTIONS:
        if checks[name]["status"] == "unverified":
            reasons.append(f"Check {name} unverified: {checks[name]['evidence']}")

    all_passed = all(dimensions[name]["status"] == "passed" for name in DIMENSION_ORDER)
    if mandatory_rejections or failed_dimensions:
        status = "rejected"
    elif unresolved_checks:
        status = "unverified"
    elif (
        total_score + 1e-9 >= MINIMUM_RECOMMENDED_SCORE
        and all_passed
        and confidence_rank >= _confidence_rank("medium")
        and not unresolved_checks
    ):
        status = "recommended"
        reasons.append(
            f"All dimensions passed with score {total_score:g}/{MAX_SCORE:g} "
            f"(minimum {MINIMUM_RECOMMENDED_SCORE:g}); confidence {confidence}."
        )
    elif total_score + 1e-9 >= MINIMUM_RECOMMENDED_SCORE:
        status = "manual_review"
        reasons.append(
            f"Score {total_score:g}/{MAX_SCORE:g} meets the minimum but confidence is "
            f"{confidence} or signals conflict; manual review required."
        )
    else:
        status = "manual_review"
        reasons.append(
            f"Total score {total_score:g}/{MAX_SCORE:g} is below the minimum recommended "
            f"score {MINIMUM_RECOMMENDED_SCORE:g}; manual review required."
        )

    media_summary = evaluate_media(media)
    if media is None:
        evidence_media_status = {"audio": "unverified", "visual": "unverified"}
    elif isinstance(media.get("evidence_status"), dict):
        evidence_media_status = dict(media["evidence_status"])
    else:
        audio_conf = media.get("audio") if isinstance(media.get("audio"), dict) else {}
        visual_conf = media.get("visual") if isinstance(media.get("visual"), dict) else {}
        evidence_media_status = {
            "audio": audio_conf.get("status", "unverified"),
            "visual": visual_conf.get("status", "unverified"),
        }

    evidence: dict[str, Any] = {
        "question": {
            "question_text": question.get("question_text"),
            "subject_code": question.get("subject_code"),
            "subject_name": question.get("subject_name"),
            "module": question.get("module"),
            "topic": question.get("topic"),
        },
        "video": {
            "video_id": video.get("video_id") or video.get("id"),
            "url": video.get("url"),
            "title": video.get("title"),
        },
        "media_summary": media_summary,
        "media_status": evidence_media_status,
        "transcript": (
            transcript_info if transcript_info is not None else {"present": False}
        ),
        "teaching_review": (
            {
                "confidence": review["confidence"],
                "reasons": review["reasons"],
                "evidence": review["evidence"],
            }
            if review is not None
            else None
        ),
    }

    return {
        "status": status,
        "total_score": total_score,
        "max_score": int(MAX_SCORE),
        "minimum_score": int(MINIMUM_RECOMMENDED_SCORE),
        "dimensions": dimensions,
        "checks": checks,
        "mandatory_rejections": mandatory_rejections,
        "unresolved_checks": unresolved_checks,
        "confidence": confidence,
        "reasons": reasons,
        "evidence": evidence,
    }


__all__ = [
    "DIMENSION_WEIGHTS",
    "MODEL_DIMENSIONS",
    "MANDATORY_REJECTIONS",
    "MINIMUM_RECOMMENDED_SCORE",
    "MAX_SCORE",
    "evaluate_media",
    "evaluate_video",
    "validate_teaching_review",
]
