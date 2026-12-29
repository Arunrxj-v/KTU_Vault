"""Build, run and validate vision-model teaching reviews for video quality.

This module owns ONLY prompt construction, invoking the OpenCode CLI, and
parsing/validating the model JSON.  It performs no network I/O other than the
OpenCode subprocess and never judges audio itself: deterministic FFmpeg/numpy
analysis in :mod:`audit.media_quality` decides audio quality.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from audit.video_quality import (  # noqa: E402
    DIMENSION_WEIGHTS,
    MANDATORY_REJECTIONS,
    MODEL_DIMENSIONS,
    validate_teaching_review,
)

OPENCODE_BIN = "/home/arun/.opencode/bin/opencode"
MODEL = "opencode-go/deepseek-v4.1-flash"
DEFAULT_RUN_DIR = ROOT / "audit" / "video-quality-run"
MODEL_CALLS_FILENAME = "model_calls.jsonl"
MAX_TRANSCRIPT_CHARS = 6000
CORRECTION_MESSAGE = (
    "Return only valid JSON matching the exact schema requested above. "
    "Do not include markdown fences, prose, or any text outside the JSON object."
)

RATE_LIMIT_MARKERS = (
    "429",
    "too many requests",
    "rate limit",
    "rate-limit",
    "quota exceeded",
    "overloaded",
    "try again later",
)


class ReviewUnavailable(RuntimeError):
    """Raised when the OpenCode review subprocess cannot produce a review."""


def _utc_now() -> str:
    return datetime.now(UTC).isoformat()


def _format_transcript_language(video: dict) -> str:
    for key in ("transcript_language", "language", "caption_language"):
        value = video.get(key)
        if isinstance(value, str) and value.strip():
            return value.strip()
    return "unknown"


def _format_visual_summary(media_summary: Any) -> str:
    """Serialize ONLY deterministic visual/probe evidence; never audio metrics."""
    if not isinstance(media_summary, dict):
        return "Visual evidence unavailable (no deterministic visual analysis provided)."

    lines: list[str] = ["DETERMINISTIC VISUAL EVIDENCE (visual/OCR only; no audio data)"]
    probe = media_summary.get("probe")
    if isinstance(probe, dict):
        # Deliberately exclude audio_codec and any audio-related field.
        probe_parts = [
            f"duration_seconds={probe.get('duration_seconds')}",
            f"width={probe.get('width')}",
            f"height={probe.get('height')}",
            f"fps={probe.get('fps')}",
        ]
        lines.append("Video probe: " + ", ".join(probe_parts))

    visual = media_summary.get("visual")
    if not isinstance(visual, dict):
        lines.append("Visual analysis: unavailable")
        return "\n".join(lines)

    lines.append(
        "Visual status: status="
        + str(visual.get("status"))
        + ", unreadable_teaching_material="
        + str(bool(visual.get("unreadable_teaching_material"))).lower()
    )
    metrics = visual.get("metrics") if isinstance(visual.get("metrics"), dict) else {}
    if metrics:
        allowed = (
            "sample_count",
            "resolution",
            "sampled_resolution",
            "sharpness_median",
            "sharpness_p10",
            "brightness_median",
            "contrast_median",
            "ocr_text_frames",
            "ocr_text_boxes_median",
            "ocr_confidence_median",
            "low_sharpness_frame_ratio",
            "dark_frame_ratio",
            "overexposed_frame_ratio",
        )
        lines.append(
            "Visual sharpness/OCR metrics: "
            + ", ".join(f"{k}={metrics.get(k)}" for k in allowed if k in metrics)
        )
    checks = visual.get("checks") if isinstance(visual.get("checks"), dict) else {}
    for name in sorted(checks):
        entry = checks[name]
        if isinstance(entry, dict):
            lines.append(
                f"Visual check {name}: status={entry.get('status')}, "
                f"value={entry.get('value')}, detail={entry.get('detail')}"
            )
    reasons = visual.get("reasons")
    if isinstance(reasons, list) and reasons:
        lines.append("Visual reasons: " + " | ".join(str(item) for item in reasons))
    return "\n".join(lines)


def _format_frames(frame_files: list[Any], media_summary: Any) -> str:
    if not frame_files:
        return "No frames supplied."
    lines: list[str] = []
    timestamps: list[Any] = []
    if isinstance(media_summary, dict):
        visual = media_summary.get("visual")
        if isinstance(visual, dict):
            raw = visual.get("frame_timestamps") or visual.get("sampled_frame_timestamps")
            if isinstance(raw, list):
                timestamps = raw
    for index, item in enumerate(frame_files, 1):
        if isinstance(item, dict):
            path = item.get("path") or item.get("file") or f"frame_{index:02d}"
            stamp = item.get("timestamp") or item.get("timestamp_seconds")
            suffix = f" @ {stamp}s" if stamp is not None else ""
        else:
            path = str(item)
            stamp = timestamps[index - 1] if index - 1 < len(timestamps) else None
            suffix = f" @ approx {stamp}s" if stamp is not None else ""
        lines.append(f"{index}. {path}{suffix}")
    return (
        "Sampled attached frames in chronological order (evenly spaced, earliest to "
        "latest):\n" + "\n".join(lines)
    )


def build_review_prompt(
    question: dict,
    video: dict,
    media_summary: dict,
    transcript_text: str | None,
    frame_files: list[str],
) -> str:
    """Build the strict vision-only teaching review prompt."""
    question = question if isinstance(question, dict) else {}
    video = video if isinstance(video, dict) else {}

    subject_code = question.get("subject_code") or question.get("subject") or "unknown"
    subject_name = question.get("subject_name") or "unknown"
    module = question.get("module_title") or question.get("module") or question.get("module_number")
    topic = question.get("topic") or "unknown"
    marks = question.get("marks")
    duration = video.get("duration")
    if duration is None:
        duration = video.get("duration_seconds")

    has_transcript = bool(isinstance(transcript_text, str) and transcript_text.strip())
    transcript_language = _format_transcript_language(video)
    if has_transcript:
        cleaned = " ".join(transcript_text.split())
        if len(cleaned) > MAX_TRANSCRIPT_CHARS:
            cleaned = cleaned[:MAX_TRANSCRIPT_CHARS] + " ...[transcript truncated]"
        transcript_block = (
            f"Transcript (language: {transcript_language}):\n{cleaned}"
        )
    else:
        transcript_block = (
            f"Transcript: NONE AVAILABLE (language: {transcript_language}). "
            "No captions/transcript were retrieved. Do not invent or assume spoken content.\n"
            "Because the transcript is missing, academic correctness, explanation quality "
            "and exam usefulness are limited to visible board/slide evidence only and must "
            "be scored conservatively. Note this limitation explicitly in evidence.limitations "
            "and reasons, and use confidence: low."
        )

    schema = {
        "dimensions": {
            "academic_accuracy": {"score": "0-20", "reason": "...", "evidence": "..."},
            "question_relevance": {"score": "0-20", "reason": "...", "evidence": "..."},
            "explanation_quality": {"score": "0-20", "reason": "...", "evidence": "..."},
            "visual_readability": {"score": "0-15", "reason": "...", "evidence": "..."},
            "language_accessibility": {"score": "0-5", "reason": "...", "evidence": "..."},
            "exam_usefulness": {"score": "0-5", "reason": "...", "evidence": "..."},
        },
        "flags": {
            "unintelligible_audio": False,
            "unreadable_essential_visual": False,
            "academically_incorrect": False,
            "wrong_subject_context": False,
            "misleading_teaching": False,
            "insufficient_relevant_content": False,
        },
        "confidence": "high|medium|low",
        "reasons": ["..."],
        "evidence": {"visual": "...", "transcript": "...", "limitations": "..."},
    }

    dimension_lines = [
        f"- academic_accuracy: max 20 points ({int(DIMENSION_WEIGHTS['academic_accuracy'])})",
        f"- question_relevance: max 20 points ({int(DIMENSION_WEIGHTS['question_relevance'])})",
        f"- explanation_quality: max 20 points ({int(DIMENSION_WEIGHTS['explanation_quality'])})",
        f"- visual_readability: max 15 points ({int(DIMENSION_WEIGHTS['visual_readability'])})",
        f"- language_accessibility: max 5 points ({int(DIMENSION_WEIGHTS['language_accessibility'])})",
        f"- exam_usefulness: max 5 points ({int(DIMENSION_WEIGHTS['exam_usefulness'])})",
    ]
    flag_lines = [f"- {flag}" for flag in MANDATORY_REJECTIONS]

    prompt = f"""You are reviewing a YouTube lecture video for KTU Vault as an exam-preparation resource.

CRITICAL EVIDENCE RULES:
You can see attached frames. You cannot hear audio. Never comment on or score audio. Judge only visible frames and the provided transcript/metadata.
Do not mention loudness, clarity, voice, narration audio, sound, or audio quality anywhere.
Audio is scored separately by deterministic code, not by you.

QUESTION
- Question ID: {question.get('id', question.get('question_id', 'unknown'))}
- Subject code: {subject_code}
- Subject name: {subject_name}
- Module/Topic: {module if module is not None else 'unknown'} / {topic}
- Marks: {marks if marks is not None else 'unknown'}
- Question text: {question.get('question_text') or ''}

VIDEO
- Video ID: {video.get('video_id') or video.get('id') or 'unknown'}
- URL: {video.get('url') or 'unknown'}
- Title: {video.get('title') or 'unknown'}
- Channel: {video.get('channel') or 'unknown'}
- Duration (seconds): {duration if duration is not None else 'unknown'}

{_format_frames(frame_files, media_summary)}

{_format_visual_summary(media_summary)}

{transcript_block}

SCORING DIMENSIONS (strict maximum points; use the exact keys below):
{chr(10).join(dimension_lines)}

MANDATORY REJECTION FLAGS (boolean; set true ONLY on clear, specific evidence):
{chr(10).join(flag_lines)}
- Set unintelligible_audio to false always. Deterministic code decides audio intelligibility; you cannot hear audio and must never set this flag true.
- Set every other flag true only when the visible frames and/or transcript clearly show that condition.

CONFIDENCE
- Use "high", "medium" or "low".
- Use confidence: low when the transcript is missing.
- Use confidence: low whenever evidence is weak or ambiguous.

STRICT JSON OUTPUT SCHEMA (return only the JSON object, no markdown fences, no commentary):
{json.dumps(schema, ensure_ascii=False, indent=2)}

Return only the JSON object."""
    return prompt


def _parse_events(stdout: str) -> tuple[str, dict[str, Any]]:
    """Concatenate text events and aggregate step_finish usage from JSONL stdout."""
    text_chunks: list[str] = []
    usage: dict[str, Any] = {
        "tokens_in": 0,
        "tokens_out": 0,
        "reasoning_tokens": 0,
        "cache_read_tokens": 0,
        "cache_write_tokens": 0,
        "cost": 0.0,
        "steps": 0,
    }
    for raw_line in (stdout or "").splitlines():
        line = raw_line.strip()
        if not line:
            continue
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        if not isinstance(event, dict):
            continue
        event_type = event.get("type")
        if event_type == "text":
            part = event.get("part")
            if isinstance(part, dict) and isinstance(part.get("text"), str):
                text_chunks.append(part["text"])
        elif event_type in {"step_finish", "step-finish"}:
            part = event.get("part") if isinstance(event.get("part"), dict) else {}
            tokens = part.get("tokens") if isinstance(part.get("tokens"), dict) else {}
            if not tokens and isinstance(event.get("tokens"), dict):
                tokens = event["tokens"]
            cache = tokens.get("cache") if isinstance(tokens.get("cache"), dict) else {}
            try:
                tokens_in = int(tokens.get("input") or 0)
            except (TypeError, ValueError):
                tokens_in = 0
            try:
                tokens_out = int(tokens.get("output") or 0)
            except (TypeError, ValueError):
                tokens_out = 0
            try:
                reasoning = int(tokens.get("reasoning") or 0)
            except (TypeError, ValueError):
                reasoning = 0
            try:
                cache_read = int(cache.get("read") or 0)
            except (TypeError, ValueError):
                cache_read = 0
            try:
                cache_write = int(cache.get("write") or 0)
            except (TypeError, ValueError):
                cache_write = 0
            raw_cost = part.get("cost", event.get("cost", 0.0))
            try:
                cost = float(raw_cost or 0.0)
            except (TypeError, ValueError):
                cost = 0.0
            usage["tokens_in"] += tokens_in
            usage["tokens_out"] += tokens_out
            usage["reasoning_tokens"] += reasoning
            usage["cache_read_tokens"] += cache_read
            usage["cache_write_tokens"] += cache_write
            usage["cost"] += cost
            usage["steps"] += 1
    usage["cost"] = round(float(usage["cost"]), 6)
    return "".join(text_chunks).strip(), usage


def parse_usage(stdout: str) -> dict[str, Any]:
    """Extract token/cost usage from OpenCode JSONL step_finish events."""
    _text, usage = _parse_events(stdout)
    return usage


def _extract_json_object(text: str) -> dict[str, Any]:
    if not isinstance(text, str) or not text.strip():
        raise ValueError("model review output contained no text events")
    # Strip markdown code fences but keep interior content.
    cleaned = re.sub(r"(?m)^\s*```[a-zA-Z0-9_-]*\s*$", "", text)
    cleaned = cleaned.replace("```", "")
    start = cleaned.find("{")
    if start < 0:
        raise ValueError("no JSON object found in model review output")
    decoder = json.JSONDecoder()
    try:
        obj, _end = decoder.raw_decode(cleaned[start:])
    except json.JSONDecodeError as exc:
        raise ValueError(f"invalid JSON in model review output: {exc.msg}") from exc
    if not isinstance(obj, dict):
        raise ValueError("model review output JSON must be an object")
    return obj


def parse_review_output(stdout: str) -> dict:
    """Parse OpenCode JSONL stdout and return a validated, normalized review."""
    text, _usage = _parse_events(stdout)
    if not text:
        # A non-JSONL raw JSON response is not expected, but provide a clear error.
        raise ValueError("model review output contained no text events with JSON")
    obj = _extract_json_object(text)
    try:
        return validate_teaching_review(obj)
    except ValueError as exc:
        raise ValueError(f"invalid teaching review: {exc}") from exc


def _append_call_log(
    log_path: Path,
    *,
    question: dict,
    video: dict,
    attempt: int,
    usage: dict[str, Any],
    status: str,
    error: str | None,
) -> None:
    record = {
        "timestamp": _utc_now(),
        "question_id": question.get("id", question.get("question_id")),
        "video_id": video.get("video_id") or video.get("id"),
        "model": MODEL,
        "attempts": attempt,
        "tokens_in": int(usage.get("tokens_in") or 0),
        "tokens_out": int(usage.get("tokens_out") or 0),
        "cost": float(usage.get("cost") or 0.0),
        "status": status,
        "error_excerpt": (error or "")[:300],
    }
    try:
        log_path.parent.mkdir(parents=True, exist_ok=True)
        with log_path.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(record, ensure_ascii=False) + "\n")
    except OSError:
        pass


def _aggregate_usage(total: dict[str, Any], addition: dict[str, Any]) -> None:
    for key in (
        "tokens_in",
        "tokens_out",
        "reasoning_tokens",
        "cache_read_tokens",
        "cache_write_tokens",
        "steps",
    ):
        total[key] = int(total.get(key, 0)) + int(addition.get(key, 0) or 0)
    total["cost"] = round(float(total.get("cost", 0.0)) + float(addition.get("cost", 0.0) or 0.0), 6)


def _stderr_tail(stderr: str, limit: int = 800) -> str:
    return (stderr or "").strip()[-limit:]


def _is_rate_limited(stderr: str, stdout: str = "") -> bool:
    low = f"{stderr or ''}\n{stdout or ''}".lower()
    return any(marker in low for marker in RATE_LIMIT_MARKERS)


def review_teaching(
    question: dict,
    video: dict,
    media: dict | None,
    transcript_text: str | None,
    frame_files: list[str],
    timeout: int = 240,
    *,
    run_dir: Path | None = None,
    log_path: Path | None = None,
) -> dict:
    """Invoke OpenCode CLI for a vision teaching review and validate its JSON.

    Returns ``{"review": normalized, "usage": {...}, "attempts": n}``.
    On invalid JSON, retries exactly once with a correction instruction while
    keeping the same frames. Subprocess failures raise ``ReviewUnavailable``.
    Never fabricates a review.
    """
    prompt = build_review_prompt(question, video, media or {}, transcript_text, frame_files)
    base_cmd = [
        OPENCODE_BIN,
        "run",
        "--model",
        MODEL,
        "--auto",
        "--format",
        "json",
        "--title",
        "KTU Video Quality Review",
    ]
    for frame in frame_files or []:
        base_cmd.extend(["--file", str(frame)])
    calls_log = log_path
    if calls_log is None:
        calls_log = (Path(run_dir) if run_dir is not None else DEFAULT_RUN_DIR) / MODEL_CALLS_FILENAME

    total_usage: dict[str, Any] = {
        "tokens_in": 0,
        "tokens_out": 0,
        "reasoning_tokens": 0,
        "cache_read_tokens": 0,
        "cache_write_tokens": 0,
        "cost": 0.0,
        "steps": 0,
    }
    last_error: str | None = None
    for attempt in (1, 2):
        current_prompt = prompt if attempt == 1 else f"{prompt}\n\n{CORRECTION_MESSAGE}"
        cmd = [*base_cmd, current_prompt]
        try:
            proc = subprocess.run(
                cmd,
                cwd=str(ROOT),
                capture_output=True,
                text=True,
                timeout=timeout,
                check=False,
            )
        except subprocess.TimeoutExpired:
            _append_call_log(
                calls_log,
                question=question,
                video=video,
                attempt=attempt,
                usage=total_usage,
                status="timeout",
                error=f"OpenCode review timed out after {timeout}s",
            )
            raise ReviewUnavailable(f"OpenCode review timed out after {timeout}s") from None
        except OSError as exc:
            message = f"failed to start OpenCode review: {exc}"
            _append_call_log(
                calls_log,
                question=question,
                video=video,
                attempt=attempt,
                usage=total_usage,
                status="error",
                error=message,
            )
            raise ReviewUnavailable(message) from None

        stdout = proc.stdout or ""
        stderr = proc.stderr or ""
        attempt_usage = parse_usage(stdout)
        _aggregate_usage(total_usage, attempt_usage)
        if proc.returncode != 0:
            tail = _stderr_tail(stderr or stdout)
            status = "rate_limited" if _is_rate_limited(stderr, stdout) else "error"
            message = (
                f"OpenCode review failed (exit {proc.returncode}"
                + (", rate-limited" if status == "rate_limited" else "")
                + f"): {tail or 'no stderr'}"
            )
            _append_call_log(
                calls_log,
                question=question,
                video=video,
                attempt=attempt,
                usage=attempt_usage,
                status=status,
                error=tail or message,
            )
            raise ReviewUnavailable(message)
        try:
            review = parse_review_output(stdout)
        except ValueError as exc:
            last_error = str(exc)
            _append_call_log(
                calls_log,
                question=question,
                video=video,
                attempt=attempt,
                usage=attempt_usage,
                status="invalid_json",
                error=last_error,
            )
            if attempt == 1:
                continue
            raise ValueError(
                f"model review output remained invalid after retry: {last_error}"
            ) from exc
        _append_call_log(
            calls_log,
            question=question,
            video=video,
            attempt=attempt,
            usage=attempt_usage,
            status="success",
            error=None,
        )
        return {"review": review, "usage": total_usage, "attempts": attempt}
    raise ValueError(f"model review output remained invalid after retry: {last_error}")


__all__ = [
    "OPENCODE_BIN",
    "MODEL",
    "ReviewUnavailable",
    "build_review_prompt",
    "parse_review_output",
    "parse_usage",
    "review_teaching",
]
