"""Deterministic audio/visual quality analysis for KTU Vault media.

This module intentionally makes no network calls and does not call any model.
Audio quality is measured with FFmpeg + numpy signal processing; visual
quality is measured with OpenCV + RapidOCR on frames sampled by FFmpeg.

Visual sampling / sharpness calibration
---------------------------------------
Frames are sampled evenly across the clip in a single FFmpeg filter pass and
scaled down to at most ``max_height`` (default 720) preserving aspect ratio;
smaller sources are not upscaled.  At 1280x720, sharp board/text frames
typically have a Laplacian variance > 120 while blurred frames are < 60.  The
low-sharpness threshold (60) is therefore stated at 1280x720 and scaled by the
sampled frame pixel area relative to 1280*720.  The median-sharpness check
uses 80 and the severe-blur ratio uses 40 at the sampled (<=720p) resolution.
"""
from __future__ import annotations

import argparse
import json
import math
import re
import shutil
import subprocess
import tempfile
from datetime import UTC, datetime
from pathlib import Path
from typing import Any, Iterable, Sequence

import cv2
import numpy as np

SCHEMA_VERSION = 1
SUBPROCESS_TIMEOUT = 180


def _resolve_binary(name: str) -> str:
    """Resolve ffmpeg/ffprobe from PATH with user-local fallbacks."""
    found = shutil.which(name)
    if found:
        return found
    home = Path.home()
    candidates = [
        home / ".local" / "bin" / name,
        home / ".local" / "opt" / "ffmpeg" / name,
        Path("/usr/local/bin") / name,
        Path("/usr/bin") / name,
    ]
    for candidate in candidates:
        if candidate.is_file() and candidate.stat().st_mode & 0o111:
            return str(candidate)
    return name


FFMPEG = _resolve_binary("ffmpeg")
FFPROBE = _resolve_binary("ffprobe")

# Audio thresholds / constants
AUDIO_SAMPLE_RATE = 16000
AUDIO_FRAME_SECONDS = 0.05
AUDIO_FRAME_SAMPLES = int(AUDIO_SAMPLE_RATE * AUDIO_FRAME_SECONDS)  # 800
AUDIO_DB_FLOOR = -120.0
SPEECH_ACTIVE_DB = -45.0
SILENCE_DB = -40.0

AUDIO_CHECK_THRESHOLDS = {
    "integrated_loudness": "-19..-14 LUFS",
    "true_peak": "<= -1.0 dBFS",
    "clipping": "<= 0.001",
    "snr": ">= 10 dB",
    "silence": "<= 0.40",
    "speech_band": ">= 0.45",
    "consistency": "<= 12 dB",
}

# Visual thresholds / constants
REFERENCE_WIDTH = 1280
REFERENCE_HEIGHT = 720
LOW_SHARPNESS_THRESHOLD_720 = 60.0
SHARPNESS_MEDIAN_MIN = 80.0
SEVERE_SHARPNESS_THRESHOLD = 40.0
DARK_MEAN_THRESHOLD = 35.0
OVEREXPOSED_MEAN_THRESHOLD = 225.0
TEXT_CONFIDENCE_MIN = 0.55
TEXT_UNREADABLE_CONFIDENCE = 0.42
MIN_SOURCE_HEIGHT = 480

AUDIO_METRIC_KEYS = [
    "integrated_lufs",
    "true_peak_dbfs",
    "lra_lu",
    "mean_volume_db",
    "max_volume_db",
    "rms_speech_dbfs",
    "rms_noise_floor_dbfs",
    "snr_db",
    "silence_ratio",
    "clipping_ratio",
    "speech_band_ratio",
    "loudness_consistency_db",
    "frame_rms_p10_db",
    "frame_rms_p50_db",
    "frame_rms_p90_db",
]

# Lazy singleton RapidOCR engine; imported only when frames need OCR.
_OCR_ENGINE: Any = None
_OCR_IMPORT_ERROR: str | None = None


def _utc_now() -> str:
    return datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def _finite_or_none(value: Any, digits: int | None = 4) -> float | None:
    try:
        number = float(value)
    except (TypeError, ValueError):
        return None
    if not math.isfinite(number):
        return None
    return round(number, digits) if digits is not None else number


def _run_text(cmd: Sequence[str], timeout: int = SUBPROCESS_TIMEOUT) -> tuple[bool, str, str]:
    """Run a command without a shell; never raises for execution failures."""
    try:
        proc = subprocess.run(
            list(cmd),
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
        )
    except (OSError, subprocess.SubprocessError) as exc:
        return False, "", f"{type(exc).__name__}: {exc}"
    return proc.returncode == 0, proc.stdout or "", proc.stderr or ""


def _run_bytes(cmd: Sequence[str], timeout: int = SUBPROCESS_TIMEOUT) -> tuple[bool, bytes, str]:
    try:
        proc = subprocess.run(
            list(cmd),
            capture_output=True,
            timeout=timeout,
            check=False,
        )
    except (OSError, subprocess.SubprocessError) as exc:
        return False, b"", f"{type(exc).__name__}: {exc}"
    return proc.returncode == 0, proc.stdout or b"", (proc.stderr or b"").decode("utf-8", "replace")


def _first_line(text: str, fallback: str) -> str:
    for line in (text or "").splitlines():
        stripped = line.strip()
        if stripped:
            return stripped[:300]
    return fallback


def _parse_fraction(value: Any) -> float | None:
    if value is None:
        return None
    text = str(value).strip()
    try:
        if "/" in text:
            num, den = text.split("/", 1)
            den_f = float(den)
            if den_f == 0:
                return None
            result = float(num) / den_f
        else:
            result = float(text)
    except (TypeError, ValueError, ZeroDivisionError):
        return None
    return result if math.isfinite(result) and result > 0 else None


def _probe_media(path: str | Path) -> tuple[dict[str, Any], str | None]:
    empty = {
        "duration_seconds": None,
        "width": None,
        "height": None,
        "fps": None,
        "video_codec": None,
        "audio_codec": None,
        "bitrate": None,
    }
    cmd = [
        FFPROBE,
        "-v",
        "error",
        "-print_format",
        "json",
        "-show_format",
        "-show_streams",
        str(path),
    ]
    ok, stdout, stderr = _run_text(cmd)
    if not ok:
        return empty, f"ffprobe failed: {_first_line(stderr, 'unable to read media')}"
    try:
        data = json.loads(stdout or "{}")
    except json.JSONDecodeError as exc:
        return empty, f"ffprobe returned invalid JSON: {exc}"
    streams = data.get("streams") if isinstance(data.get("streams"), list) else []
    fmt = data.get("format") if isinstance(data.get("format"), dict) else {}

    video = None
    for stream in streams:
        if not isinstance(stream, dict) or stream.get("codec_type") != "video":
            continue
        disposition = stream.get("disposition") if isinstance(stream.get("disposition"), dict) else {}
        if disposition.get("attached_pic"):
            continue
        video = stream
        break
    audio = None
    for stream in streams:
        if isinstance(stream, dict) and stream.get("codec_type") == "audio":
            audio = stream
            break

    duration = None
    for candidate in (
        fmt.get("duration"),
        video.get("duration") if video else None,
        audio.get("duration") if audio else None,
    ):
        try:
            val = float(candidate)
        except (TypeError, ValueError):
            continue
        if math.isfinite(val) and val > 0:
            duration = val
            break

    width = height = None
    fps = None
    if video:
        try:
            width = int(video.get("width")) if video.get("width") is not None else None
        except (TypeError, ValueError):
            width = None
        try:
            height = int(video.get("height")) if video.get("height") is not None else None
        except (TypeError, ValueError):
            height = None
        fps = _parse_fraction(video.get("avg_frame_rate")) or _parse_fraction(video.get("r_frame_rate"))

    bitrate = None
    try:
        br = int(float(fmt.get("bit_rate")))
        if br > 0:
            bitrate = br
    except (TypeError, ValueError):
        bitrate = None
    if bitrate is None:
        total = 0
        for stream in streams:
            if not isinstance(stream, dict):
                continue
            try:
                total += int(float(stream.get("bit_rate")))
            except (TypeError, ValueError):
                continue
        bitrate = total if total > 0 else None

    probe = {
        "duration_seconds": _finite_or_none(duration, 3),
        "width": width,
        "height": height,
        "fps": _finite_or_none(fps, 3),
        "video_codec": (video or {}).get("codec_name") if video else None,
        "audio_codec": (audio or {}).get("codec_name") if audio else None,
        "bitrate": bitrate,
    }
    return probe, None


def _empty_audio(reason: str) -> dict[str, Any]:
    return {
        "metrics": {key: None for key in AUDIO_METRIC_KEYS},
        "checks": {},
        "status": "unverified",
        "unintelligible": False,
        "reasons": [reason] if reason else [],
    }


def _empty_visual(reason: str) -> dict[str, Any]:
    return {
        "metrics": {
            "sample_count": 0,
            "resolution": None,
            "sampled_resolution": None,
            "sharpness_median": None,
            "sharpness_p10": None,
            "brightness_median": None,
            "contrast_median": None,
            "ocr_text_frames": 0,
            "ocr_text_boxes_median": 0.0,
            "ocr_confidence_median": None,
            "low_sharpness_frame_ratio": None,
            "dark_frame_ratio": None,
            "overexposed_frame_ratio": None,
        },
        "checks": {},
        "status": "unverified",
        "unreadable_teaching_material": False,
        "evidence_frames": [],
        "reasons": [reason] if reason else [],
    }


def _extract_pcm(path: str | Path) -> tuple[np.ndarray | None, str | None]:
    cmd = [
        FFMPEG,
        "-hide_banner",
        "-nostdin",
        "-v",
        "error",
        "-threads",
        "2",
        "-i",
        str(path),
        "-vn",
        "-ac",
        "1",
        "-ar",
        str(AUDIO_SAMPLE_RATE),
        "-f",
        "f32le",
        "-acodec",
        "pcm_f32le",
        "pipe:1",
    ]
    ok, stdout, stderr = _run_bytes(cmd)
    if not ok:
        return None, f"ffmpeg audio extraction failed: {_first_line(stderr, 'no decodable audio stream')}"
    if not stdout:
        return None, "ffmpeg audio extraction produced no samples"
    samples = np.frombuffer(stdout, dtype="<f4").astype(np.float64, copy=False)
    if samples.size == 0:
        return None, "ffmpeg audio extraction produced no samples"
    samples = np.nan_to_num(samples, nan=0.0, posinf=0.0, neginf=0.0)
    return samples, None


def _speech_band_ratio(frames: np.ndarray, active_mask: np.ndarray) -> float:
    selected_idx = np.flatnonzero(active_mask)
    if selected_idx.size == 0:
        selected_idx = np.arange(frames.shape[0], dtype=int)
    if selected_idx.size == 0:
        return 0.0
    window = np.hanning(frames.shape[1])
    freqs = np.fft.rfftfreq(frames.shape[1], d=1.0 / AUDIO_SAMPLE_RATE)
    speech_mask = (freqs >= 300.0) & (freqs <= 3400.0)
    total_mask = (freqs >= 80.0) & (freqs <= 7200.0)
    ratios: list[float] = []
    chunk_size = 512
    for start in range(0, selected_idx.size, chunk_size):
        chunk_idx = selected_idx[start : start + chunk_size]
        chunk = frames[chunk_idx] * window
        spectrum = np.fft.rfft(chunk, axis=1)
        power = (spectrum.real ** 2) + (spectrum.imag ** 2)
        speech_energy = power[:, speech_mask].sum(axis=1)
        total_energy = power[:, total_mask].sum(axis=1)
        valid = total_energy > 1e-18
        if np.any(valid):
            ratios.extend((speech_energy[valid] / total_energy[valid]).tolist())
    if not ratios:
        return 0.0
    return float(np.median(np.asarray(ratios, dtype=np.float64)))


def _signal_metrics(samples: np.ndarray) -> dict[str, float]:
    frame_len = AUDIO_FRAME_SAMPLES
    n_complete = samples.size // frame_len
    if n_complete == 0:
        frames = np.zeros((1, frame_len), dtype=np.float64)
        frames[0, : samples.size] = samples
    else:
        frames = samples[: n_complete * frame_len].astype(np.float64).reshape(n_complete, frame_len)

    rms = np.sqrt(np.mean(frames ** 2, axis=1))
    frame_db = 20.0 * np.log10(np.maximum(rms, 10.0 ** (AUDIO_DB_FLOOR / 20.0)))
    frame_db = np.clip(frame_db, AUDIO_DB_FLOOR, 0.0)

    active_mask = frame_db > SPEECH_ACTIVE_DB
    if np.any(active_mask):
        speech_frames = frame_db[active_mask]
        speech_level = float(np.percentile(speech_frames, 90))
        consistency = float(np.std(speech_frames))
    else:
        # Quiet-but-audible material: use the upper percentile as its speech level.
        speech_level = float(np.percentile(frame_db, 90))
        consistency = 0.0

    noise_floor = float(np.percentile(frame_db, 10))
    snr = speech_level - noise_floor
    silence_ratio = float(np.mean(frame_db < SILENCE_DB))
    clipping_ratio = float(np.mean(np.abs(samples) >= 0.999))
    speech_band_ratio = _speech_band_ratio(frames, active_mask)
    p10, p50, p90 = np.percentile(frame_db, [10, 50, 90])

    return {
        "rms_speech_dbfs": speech_level,
        "rms_noise_floor_dbfs": noise_floor,
        "snr_db": snr,
        "silence_ratio": silence_ratio,
        "clipping_ratio": clipping_ratio,
        "speech_band_ratio": speech_band_ratio,
        "loudness_consistency_db": consistency,
        "frame_rms_p10_db": float(p10),
        "frame_rms_p50_db": float(p50),
        "frame_rms_p90_db": float(p90),
    }


_NUM_RE = r"(-?(?:\d+(?:\.\d+)?|inf(?:inity)?))"


def _parse_ffmpeg_number(value: str | None) -> float | None:
    if value is None:
        return None
    try:
        number = float(value)
    except (TypeError, ValueError):
        return None
    return number if math.isfinite(number) else None


def _measure_ebur128(path: str | Path) -> tuple[dict[str, float | None], str | None]:
    cmd = [
        FFMPEG,
        "-hide_banner",
        "-nostdin",
        "-threads",
        "2",
        "-i",
        str(path),
        "-vn",
        "-af",
        "ebur128=peak=true",
        "-f",
        "null",
        "-",
    ]
    ok, _stdout, stderr = _run_text(cmd)
    if not ok:
        return {"integrated_lufs": None, "true_peak_dbfs": None, "lra_lu": None}, (
            f"ebur128 failed: {_first_line(stderr, 'measurement error')}"
        )
    # Only parse the final summary block to avoid streaming log noise.
    section = stderr.rsplit("Summary:", 1)[-1] if "Summary:" in stderr else stderr
    integrated_matches = re.findall(r"\bI:\s+" + _NUM_RE + r"\s+LUFS", section)
    lra_matches = re.findall(r"\bLRA:\s+" + _NUM_RE + r"\s+LU\b", section)
    peak_matches = re.findall(r"\bPeak:\s+" + _NUM_RE + r"\s+dBFS", section)
    metrics = {
        "integrated_lufs": _parse_ffmpeg_number(integrated_matches[-1] if integrated_matches else None),
        "true_peak_dbfs": _parse_ffmpeg_number(peak_matches[-1] if peak_matches else None),
        "lra_lu": _parse_ffmpeg_number(lra_matches[-1] if lra_matches else None),
    }
    return metrics, None


def _measure_volumedetect(path: str | Path) -> tuple[dict[str, float | None], str | None]:
    cmd = [
        FFMPEG,
        "-hide_banner",
        "-nostdin",
        "-threads",
        "2",
        "-i",
        str(path),
        "-vn",
        "-af",
        "volumedetect",
        "-f",
        "null",
        "-",
    ]
    ok, _stdout, stderr = _run_text(cmd)
    if not ok:
        return {"mean_volume_db": None, "max_volume_db": None}, (
            f"volumedetect failed: {_first_line(stderr, 'measurement error')}"
        )
    mean_matches = re.findall(r"mean_volume:\s+" + _NUM_RE + r"\s+dB", stderr)
    max_matches = re.findall(r"max_volume:\s+" + _NUM_RE + r"\s+dB", stderr)
    metrics = {
        "mean_volume_db": _parse_ffmpeg_number(mean_matches[-1] if mean_matches else None),
        "max_volume_db": _parse_ffmpeg_number(max_matches[-1] if max_matches else None),
    }
    return metrics, None


def _check_entry(passed: bool, value: Any, threshold: str, detail: str) -> dict[str, Any]:
    return {
        "status": "passed" if passed else "failed",
        "value": value,
        "threshold": threshold,
        "detail": detail,
    }


def analyze_audio(path: str | Path) -> dict[str, Any]:
    """Measure deterministic audio clarity/quality for a local media file."""
    media_path = Path(path)
    samples, extract_error = _extract_pcm(media_path)
    if samples is None:
        return _empty_audio(extract_error or "audio could not be analyzed")

    signal = _signal_metrics(samples)
    ebur, ebur_error = _measure_ebur128(media_path)
    vol, vol_error = _measure_volumedetect(media_path)

    raw_metrics: dict[str, Any] = {
        **ebur,
        **vol,
        **signal,
    }
    metrics = {key: _finite_or_none(raw_metrics.get(key), 6) for key in AUDIO_METRIC_KEYS}

    def num(key: str) -> float | None:
        value = metrics.get(key)
        return float(value) if isinstance(value, (int, float)) and math.isfinite(float(value)) else None

    lufs = num("integrated_lufs")
    if lufs is None:
        loudness_ok = False
        loudness_detail = "integrated loudness measurement unavailable"
    elif lufs < -19.0:
        loudness_ok = False
        loudness_detail = f"integrated loudness {lufs:.2f} LUFS is too low (quiet); minimum -19 LUFS"
    elif lufs > -14.0:
        loudness_ok = False
        loudness_detail = f"integrated loudness {lufs:.2f} LUFS is too high (loud); maximum -14 LUFS"
    else:
        loudness_ok = True
        loudness_detail = f"integrated loudness {lufs:.2f} LUFS is within -19..-14 LUFS"

    peak = num("true_peak_dbfs")
    if peak is None:
        peak_ok = False
        peak_detail = "true peak measurement unavailable"
    elif peak <= -1.0:
        peak_ok = True
        peak_detail = f"true peak {peak:.2f} dBFS is at or below -1.0 dBFS"
    else:
        peak_ok = False
        peak_detail = f"true peak {peak:.2f} dBFS exceeds -1.0 dBFS and may clip on playback"

    clipping = num("clipping_ratio")
    if clipping is None:
        clipping_ok = False
        clipping_detail = "clipping ratio unavailable"
    elif clipping <= 0.001:
        clipping_ok = True
        clipping_detail = f"clipping ratio {clipping:.5f} is at or below 0.001"
    else:
        clipping_ok = False
        clipping_detail = f"clipping ratio {clipping:.5f} exceeds 0.001"

    snr = num("snr_db")
    if snr is None:
        snr_ok = False
        snr_detail = "SNR unavailable"
    elif snr >= 10.0:
        snr_ok = True
        snr_detail = f"speech-to-noise ratio {snr:.2f} dB is at or above 10 dB"
    else:
        snr_ok = False
        snr_detail = f"speech-to-noise ratio {snr:.2f} dB is below 10 dB"

    silence = num("silence_ratio")
    if silence is None:
        silence_ok = False
        silence_detail = "silence ratio unavailable"
    elif silence <= 0.40:
        silence_ok = True
        silence_detail = f"silence ratio {silence:.3f} is at or below 0.40"
    else:
        silence_ok = False
        silence_detail = f"silence ratio {silence:.3f} exceeds 0.40"

    speech_band = num("speech_band_ratio")
    if speech_band is None:
        speech_band_ok = False
        speech_band_detail = "speech-band ratio unavailable"
    elif speech_band >= 0.45:
        speech_band_ok = True
        speech_band_detail = f"speech-band energy ratio {speech_band:.3f} is at or above 0.45"
    else:
        speech_band_ok = False
        speech_band_detail = f"speech-band energy ratio {speech_band:.3f} is below 0.45"

    consistency = num("loudness_consistency_db")
    if consistency is None:
        consistency_ok = False
        consistency_detail = "loudness consistency unavailable"
    elif consistency <= 12.0:
        consistency_ok = True
        consistency_detail = f"active-frame loudness std {consistency:.2f} dB is at or below 12 dB"
    else:
        consistency_ok = False
        consistency_detail = f"active-frame loudness std {consistency:.2f} dB exceeds 12 dB"

    checks = {
        "integrated_loudness": _check_entry(
            loudness_ok, lufs, AUDIO_CHECK_THRESHOLDS["integrated_loudness"], loudness_detail
        ),
        "true_peak": _check_entry(
            peak_ok, peak, AUDIO_CHECK_THRESHOLDS["true_peak"], peak_detail
        ),
        "clipping": _check_entry(
            clipping_ok, clipping, AUDIO_CHECK_THRESHOLDS["clipping"], clipping_detail
        ),
        "snr": _check_entry(snr_ok, snr, AUDIO_CHECK_THRESHOLDS["snr"], snr_detail),
        "silence": _check_entry(
            silence_ok, silence, AUDIO_CHECK_THRESHOLDS["silence"], silence_detail
        ),
        "speech_band": _check_entry(
            speech_band_ok, speech_band, AUDIO_CHECK_THRESHOLDS["speech_band"], speech_band_detail
        ),
        "consistency": _check_entry(
            consistency_ok,
            consistency,
            AUDIO_CHECK_THRESHOLDS["consistency"],
            consistency_detail,
        ),
    }

    rms_speech = num("rms_speech_dbfs")
    unintelligible_reasons: list[str] = []
    if snr is not None and snr < 7.0:
        unintelligible_reasons.append(f"SNR {snr:.2f} dB is below the 7 dB intelligibility floor")
    if speech_band is not None and speech_band < 0.35:
        unintelligible_reasons.append(
            f"speech-band energy ratio {speech_band:.3f} is below the 0.35 intelligibility floor"
        )
    if (
        silence is not None
        and rms_speech is not None
        and silence > 0.6
        and rms_speech < -35.0
    ):
        unintelligible_reasons.append(
            f"silence ratio {silence:.3f} with very quiet speech level {rms_speech:.2f} dBFS"
        )
    if clipping is not None and clipping > 0.05:
        unintelligible_reasons.append(f"clipping ratio {clipping:.3f} exceeds 0.05")
    unintelligible = bool(unintelligible_reasons)

    failed_checks = [name for name, entry in checks.items() if entry["status"] == "failed"]
    reasons: list[str] = []
    for name in failed_checks:
        reasons.append(f"{name}: {checks[name]['detail']}")
    if unintelligible:
        reasons.append("unintelligible audio: " + "; ".join(unintelligible_reasons))
    elif failed_checks:
        reasons.append(
            "Audio quality checks failed but audio is not flagged unintelligible "
            "(quiet/low-clarity audio is distinct from severe unintelligibility)."
        )
    else:
        reasons.append("All deterministic audio checks passed.")

    if ebur_error:
        reasons.append(ebur_error)
    if vol_error:
        reasons.append(vol_error)

    if unintelligible:
        status = "failed"
    elif failed_checks:
        status = "failed"
    else:
        status = "passed"

    return {
        "metrics": metrics,
        "checks": checks,
        "status": status,
        "unintelligible": unintelligible,
        "reasons": reasons,
    }


def _get_ocr_engine() -> Any:
    global _OCR_ENGINE, _OCR_IMPORT_ERROR
    if _OCR_ENGINE is not None:
        return _OCR_ENGINE
    if _OCR_IMPORT_ERROR is not None:
        return None
    try:
        from rapidocr_onnxruntime import RapidOCR  # imported lazily

        _OCR_ENGINE = RapidOCR()
    except Exception as exc:  # pragma: no cover - defensive against missing runtime
        _OCR_IMPORT_ERROR = f"{type(exc).__name__}: {exc}"
        return None
    return _OCR_ENGINE


def _ocr_frame(engine: Any, image_path: Path) -> tuple[list[str], list[float]]:
    if engine is None:
        return [], []
    try:
        result = engine(str(image_path))
    except Exception:
        return [], []
    if isinstance(result, tuple) and len(result) >= 1:
        result = result[0]
    if not result:
        return [], []
    texts: list[str] = []
    confidences: list[float] = []
    for item in result:
        if not isinstance(item, (list, tuple)) or len(item) < 3:
            continue
        text = item[1]
        score = item[2]
        if not isinstance(text, str) or not text.strip():
            continue
        try:
            confidence = float(score)
        except (TypeError, ValueError):
            continue
        if not math.isfinite(confidence):
            continue
        texts.append(text.strip())
        confidences.append(max(0.0, min(1.0, confidence)))
    return texts, confidences


def _visual_check(passed: bool, value: Any, threshold: str, detail: str) -> dict[str, Any]:
    return {
        "status": "passed" if passed else "failed",
        "value": value,
        "threshold": threshold,
        "detail": detail,
    }


def analyze_frames(
    frame_paths: Sequence[str | Path],
    source_width: int | None = None,
    source_height: int | None = None,
    duration_seconds: float | None = None,
) -> dict[str, Any]:
    """Analyze already-extracted frame image files (used by ``analyze_visual``)."""
    paths = [Path(p) for p in frame_paths]
    if not paths:
        return _empty_visual("no frames available for visual analysis")

    engine = _get_ocr_engine()
    frames: list[dict[str, Any]] = []
    ocr_import_reason = _OCR_IMPORT_ERROR

    for frame_path in paths:
        image = cv2.imread(str(frame_path))
        if image is None:
            continue
        height, width = image.shape[:2]
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        laplacian_var = float(cv2.Laplacian(gray, cv2.CV_64F).var())
        brightness = float(np.mean(gray))
        contrast = float(np.std(gray))
        texts, confidences = _ocr_frame(engine, frame_path)
        box_count = len(texts)
        mean_conf = float(np.mean(confidences)) if confidences else None
        threshold = LOW_SHARPNESS_THRESHOLD_720 * (
            (width * height) / float(REFERENCE_WIDTH * REFERENCE_HEIGHT)
        )
        frames.append(
            {
                "path": frame_path,
                "width": width,
                "height": height,
                "sharpness": laplacian_var,
                "brightness": brightness,
                "contrast": contrast,
                "ocr_boxes": box_count,
                "ocr_confidence": mean_conf,
                "ocr_texts": texts,
                "low_sharpness_threshold": threshold,
            }
        )

    if not frames:
        return _empty_visual("sampled frames could not be decoded")

    sharpness = [f["sharpness"] for f in frames]
    brightness = [f["brightness"] for f in frames]
    contrast = [f["contrast"] for f in frames]
    low_sharp_flags = [f["sharpness"] < f["low_sharpness_threshold"] for f in frames]
    dark_flags = [f["brightness"] < DARK_MEAN_THRESHOLD for f in frames]
    over_flags = [f["brightness"] > OVEREXPOSED_MEAN_THRESHOLD for f in frames]
    # Dark-background / lightboard slides with high-contrast readable text are
    # valid teaching material. Only count a dark/overexposed frame as blank when
    # its content has low contrast (and no reliable OCR text).
    readable_text_flags = [
        f["ocr_boxes"] > 0
        and f["ocr_confidence"] is not None
        and f["ocr_confidence"] >= TEXT_CONFIDENCE_MIN
        for f in frames
    ]
    blank_flags = [
        (dark or over)
        and f["contrast"] < 25.0
        and not readable
        for f, dark, over, readable in zip(
            frames, dark_flags, over_flags, readable_text_flags
        )
    ]
    dark_blank_flags = [blank and dark for blank, dark in zip(blank_flags, dark_flags)]
    over_blank_flags = [blank and over for blank, over in zip(blank_flags, over_flags)]

    text_frames = [f for f in frames if f["ocr_boxes"] > 0]
    ocr_text_frames = len(text_frames)
    if text_frames:
        ocr_boxes_median = float(np.median([f["ocr_boxes"] for f in text_frames]))
        confidences = [
            f["ocr_confidence"] for f in text_frames if f["ocr_confidence"] is not None
        ]
        ocr_confidence_median = (
            float(np.median(confidences)) if confidences else None
        )
    else:
        ocr_boxes_median = 0.0
        ocr_confidence_median = None

    sample_count = len(frames)
    sampled_height = int(round(float(np.median([f["height"] for f in frames]))))
    sampled_width = int(round(float(np.median([f["width"] for f in frames]))))
    if source_width and source_height:
        resolution_label = f"{int(source_width)}x{int(source_height)}"
        effective_source_height = int(source_height)
    else:
        resolution_label = f"{sampled_width}x{sampled_height}"
        effective_source_height = sampled_height

    sharpness_median = float(np.median(sharpness))
    sharpness_p10 = float(np.percentile(sharpness, 10))
    brightness_median = float(np.median(brightness))
    contrast_median = float(np.median(contrast))
    low_sharp_ratio = float(np.mean(low_sharp_flags))
    dark_ratio = float(np.mean(dark_flags))
    over_ratio = float(np.mean(over_flags))
    dark_blank_ratio = float(np.mean(dark_blank_flags))
    over_blank_ratio = float(np.mean(over_blank_flags))
    obstructed_ratio = float(np.mean(blank_flags))
    severe_blur_ratio = float(
        np.mean([value < SEVERE_SHARPNESS_THRESHOLD for value in sharpness])
    )

    resolution_ok = effective_source_height >= MIN_SOURCE_HEIGHT
    sharpness_ok = (
        sharpness_median >= SHARPNESS_MEDIAN_MIN and low_sharp_ratio <= 0.5
    )
    lighting_ok = dark_blank_ratio <= 0.4 and over_blank_ratio <= 0.4
    duration_positive = duration_seconds is None or duration_seconds > 0
    obstructed_failed = bool(duration_positive and obstructed_ratio > 0.7)

    if ocr_text_frames == 0 or ocr_confidence_median is None:
        text_status = "unverified"
        text_detail = (
            "No OCR text detected; text readability is unverified because essential "
            "board text may be faded or absent."
        )
        text_entry = {
            "status": text_status,
            "value": None,
            "threshold": ">= 0.55 median OCR confidence when text is detected",
            "detail": text_detail,
        }
    else:
        text_ok = ocr_confidence_median >= TEXT_CONFIDENCE_MIN
        text_detail = (
            f"median OCR confidence {ocr_confidence_median:.3f} is "
            + ("at or above" if text_ok else "below")
            + " 0.55"
        )
        text_entry = _visual_check(
            text_ok,
            ocr_confidence_median,
            ">= 0.55 median OCR confidence when text is detected",
            text_detail,
        )

    checks = {
        "resolution": _visual_check(
            resolution_ok,
            resolution_label,
            ">= 480p source height",
            (
                f"source height {effective_source_height}px "
                + ("meets" if resolution_ok else "is below")
                + " 480px"
            ),
        ),
        "sharpness": _visual_check(
            sharpness_ok,
            sharpness_median,
            ">= 80 median Laplacian variance and <= 0.5 low-sharpness ratio",
            (
                f"median Laplacian variance {sharpness_median:.2f}, "
                f"low-sharpness frame ratio {low_sharp_ratio:.3f}"
            ),
        ),
        "text_readability": text_entry,
        "lighting": _visual_check(
            lighting_ok,
            {
                "dark_frame_ratio": dark_ratio,
                "overexposed_frame_ratio": over_ratio,
                "dark_blank_frame_ratio": dark_blank_ratio,
                "overexposed_blank_frame_ratio": over_blank_ratio,
            },
            "dark-blank <= 0.4 and overexposed-blank <= 0.4",
            (
                f"dark frame ratio {dark_ratio:.3f} (blank {dark_blank_ratio:.3f}), "
                f"overexposed frame ratio {over_ratio:.3f} (blank {over_blank_ratio:.3f})"
            ),
        ),
        "obstructed": _visual_check(
            not obstructed_failed,
            obstructed_ratio,
            "<= 0.70 near-black/blank frame ratio",
            (
                f"near-black/blank frame ratio {obstructed_ratio:.3f}"
                + (" exceeds 0.70" if obstructed_failed else " is within 0.70")
            ),
        ),
    }

    text_detected = ocr_text_frames > 0 and ocr_confidence_median is not None
    unreadable_reasons: list[str] = []
    if (
        text_detected
        and ocr_confidence_median is not None
        and ocr_confidence_median < TEXT_UNREADABLE_CONFIDENCE
        and low_sharp_ratio > 0.4
    ):
        unreadable_reasons.append(
            f"detected text has low OCR confidence {ocr_confidence_median:.3f} (< 0.42) "
            f"with low-sharpness ratio {low_sharp_ratio:.3f} (> 0.4)"
        )
    if obstructed_ratio > 0.7:
        unreadable_reasons.append(
            f"near-black/blank frame ratio {obstructed_ratio:.3f} exceeds 0.70"
        )
    if severe_blur_ratio > 0.8:
        unreadable_reasons.append(
            f"{severe_blur_ratio * 100:.1f}% of frames have sharpness below "
            f"{SEVERE_SHARPNESS_THRESHOLD:.0f} (> 80%)"
        )
    unreadable = bool(unreadable_reasons)

    reasons: list[str] = []
    for name, entry in checks.items():
        if entry["status"] == "failed":
            if name == "obstructed":
                reasons.append("majority of sampled frames near-black/blank")
            else:
                reasons.append(f"{name}: {entry['detail']}")
        elif entry["status"] == "unverified":
            reasons.append(f"{name}: {entry['detail']}")
    if unreadable:
        reasons.append("unreadable teaching material: " + "; ".join(unreadable_reasons))
    if ocr_import_reason:
        reasons.append(f"OCR unavailable: {ocr_import_reason}")

    any_failed = any(entry["status"] == "failed" for entry in checks.values())
    any_unverified = any(entry["status"] == "unverified" for entry in checks.values())
    if unreadable or any_failed:
        status = "failed"
    elif any_unverified:
        status = "unverified"
    else:
        status = "passed"
    if status == "passed":
        reasons.append("All deterministic visual checks passed.")

    metrics = {
        "sample_count": sample_count,
        "resolution": resolution_label,
        "sampled_resolution": f"{sampled_width}x{sampled_height}",
        "sharpness_median": _finite_or_none(sharpness_median, 4),
        "sharpness_p10": _finite_or_none(sharpness_p10, 4),
        "brightness_median": _finite_or_none(brightness_median, 4),
        "contrast_median": _finite_or_none(contrast_median, 4),
        "ocr_text_frames": ocr_text_frames,
        "ocr_text_boxes_median": _finite_or_none(ocr_boxes_median, 4) or 0.0,
        "ocr_confidence_median": _finite_or_none(ocr_confidence_median, 4),
        "low_sharpness_frame_ratio": _finite_or_none(low_sharp_ratio, 4),
        "dark_frame_ratio": _finite_or_none(dark_ratio, 4),
        "overexposed_frame_ratio": _finite_or_none(over_ratio, 4),
    }

    return {
        "metrics": metrics,
        "checks": checks,
        "status": status,
        "unreadable_teaching_material": unreadable,
        "evidence_frames": [str(p) for p in paths],
        "reasons": reasons,
    }


def analyze_visual(
    path: str | Path,
    sample_count: int = 12,
    max_height: int = 720,
) -> dict[str, Any]:
    """Sample frames evenly across the video in one FFmpeg pass and analyze them."""
    media_path = Path(path)
    probe, probe_error = _probe_media(media_path)
    if probe_error:
        return _empty_visual(probe_error)
    if not probe.get("video_codec") or not probe.get("width") or not probe.get("height"):
        return _empty_visual("no decodable video stream found")
    duration = probe.get("duration_seconds")
    if not isinstance(duration, (int, float)) or not math.isfinite(float(duration)) or duration <= 0:
        return _empty_visual("unable to determine video duration for frame sampling")

    sample_count = max(1, int(sample_count))
    max_height = max(2, int(max_height))
    scale_filter = f"scale=-2:'trunc(min(ih,{max_height})/2)*2'"

    # Fast seeking: decode one frame per sampled timestamp with -ss before -i.
    # Full-video select/fps filters decode the entire lecture and time out on
    # long videos on CPU-capped hosts.
    timestamps: list[float] = []
    for i in range(sample_count):
        stamp = float(duration) * (i + 1) / (sample_count + 1)
        stamp = max(0.0, min(stamp, max(0.0, float(duration) - 0.05)))
        if not timestamps or stamp > timestamps[-1] + 1e-3:
            timestamps.append(stamp)

    temp_dir = Path(tempfile.mkdtemp(prefix="ktu_media_evidence_"))
    evidence_paths: list[Path] = []
    errors: list[str] = []
    for index, stamp in enumerate(timestamps):
        output_path = temp_dir / f"frame_{index:03d}.jpg"
        cmd = [
            FFMPEG,
            "-hide_banner",
            "-nostdin",
            "-v",
            "error",
            "-threads",
            "2",
            "-ss",
            f"{stamp:.3f}",
            "-i",
            str(media_path),
            "-an",
            "-frames:v",
            "1",
            "-vf",
            scale_filter,
            "-q:v",
            "2",
            "-y",
            str(output_path),
        ]
        ok, _stdout, stderr = _run_text(cmd)
        if ok and output_path.is_file() and output_path.stat().st_size > 0:
            evidence_paths.append(output_path)
        else:
            errors.append(stderr.strip() or "ffmpeg produced no frame")
    if not evidence_paths:
        for leftover in temp_dir.glob("frame_*.jpg"):
            try:
                leftover.unlink()
            except OSError:
                pass
        try:
            temp_dir.rmdir()
        except OSError:
            pass
        reason = f"frame sampling failed: {_first_line(errors[0] if errors else '', 'ffmpeg produced no frames')}"
        return _empty_visual(reason)

    result = analyze_frames(
        evidence_paths,
        source_width=probe.get("width"),
        source_height=probe.get("height"),
        duration_seconds=float(duration),
    )
    return result


def analyze_media(
    path: str | Path,
    sample_count: int = 12,
    max_height: int = 720,
) -> dict[str, Any]:
    """Run deterministic probe/audio/visual analysis; never raises on bad media."""
    media_path = Path(path)
    probe, probe_error = _probe_media(media_path)
    if probe_error:
        audio = _empty_audio(probe_error)
        visual = _empty_visual(probe_error)
    else:
        audio = analyze_audio(media_path)
        if not probe.get("audio_codec"):
            audio = _empty_audio("no audio stream present in media")
        visual = analyze_visual(media_path, sample_count=sample_count, max_height=max_height)
        if not probe.get("video_codec"):
            visual = _empty_visual("no video stream present in media")

    result = {
        "schema_version": SCHEMA_VERSION,
        "file": str(media_path),
        "analyzed_at": _utc_now(),
        "probe": probe,
        "audio": audio,
        "visual": visual,
        "evidence_status": {
            "audio": audio.get("status", "unverified"),
            "visual": visual.get("status", "unverified"),
        },
    }
    return result


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Deterministic audio/visual quality analysis for KTU Vault media."
    )
    parser.add_argument("media", help="Path to a local media file")
    parser.add_argument("--json-out", help="Optional path to write JSON output")
    parser.add_argument("--sample-count", type=int, default=12)
    parser.add_argument("--max-height", type=int, default=720)
    args = parser.parse_args(argv)

    result = analyze_media(args.media, sample_count=args.sample_count, max_height=args.max_height)
    text = json.dumps(result, indent=2, ensure_ascii=False)
    if args.json_out:
        out_path = Path(args.json_out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(text + "\n", encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
