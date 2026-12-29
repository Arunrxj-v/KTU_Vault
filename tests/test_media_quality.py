import json
import shutil
import subprocess
from pathlib import Path

import pytest
from PIL import Image, ImageDraw, ImageFilter, ImageFont

import audit.media_quality as mq

FFMPEG = shutil.which("ffmpeg") or "ffmpeg"
AUDIO_CHECKS = {
    "integrated_loudness",
    "true_peak",
    "clipping",
    "snr",
    "silence",
    "speech_band",
    "consistency",
}


def _run(cmd):
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    assert result.returncode == 0, result.stderr
    return result


def _make_text_frame(path: Path, *, bg=(200, 204, 198), fg=(10, 10, 10), blur=0) -> None:
    image = Image.new("RGB", (1280, 720), bg)
    draw = ImageDraw.Draw(image)
    font = ImageFont.load_default(size=64)
    lines = (
        "OSI REFERENCE MODEL",
        "Application Layer Protocol",
        "Transport Layer End to End",
    )
    y = 80
    for line in lines:
        draw.text((70, y), line, fill=fg, font=font)
        y += 180
    if blur:
        image = image.filter(ImageFilter.GaussianBlur(blur))
    image.save(path, quality=95)


class _NoTextOCR:
    def __call__(self, _path):
        return None, []


@pytest.fixture(scope="module")
def synthetic(tmp_path_factory):
    root = tmp_path_factory.mktemp("media_quality")
    files = {"root": root}

    good = root / "good.wav"
    _run(
        [
            FFMPEG, "-hide_banner", "-loglevel", "error", "-y",
            "-f", "lavfi", "-i", "sine=frequency=1000:sample_rate=48000:duration=2",
            "-af", "volume=5dB,apad=pad_dur=0.5",
            "-c:a", "pcm_s16le", str(good),
        ]
    )
    files["good"] = good

    quiet = root / "quiet.wav"
    _run(
        [
            FFMPEG, "-hide_banner", "-loglevel", "error", "-y",
            "-f", "lavfi", "-i", "sine=frequency=1000:sample_rate=48000:duration=2",
            "-af", "volume=-6dB,apad=pad_dur=0.5",
            "-c:a", "pcm_s16le", str(quiet),
        ]
    )
    files["quiet"] = quiet

    clipped = root / "clipped.wav"
    _run(
        [
            FFMPEG, "-hide_banner", "-loglevel", "error", "-y",
            "-f", "lavfi", "-i", "sine=frequency=440:sample_rate=48000:duration=2",
            "-af", "volume=30dB",
            "-c:a", "pcm_s16le", str(clipped),
        ]
    )
    files["clipped"] = clipped

    heavy_quiet = root / "heavy_quiet_silence.wav"
    _run(
        [
            FFMPEG, "-hide_banner", "-loglevel", "error", "-y",
            "-f", "lavfi", "-i", "sine=frequency=1000:sample_rate=48000:duration=0.5",
            "-af", "volume=-25dB,apad=pad_dur=2",
            "-c:a", "pcm_s16le", str(heavy_quiet),
        ]
    )
    files["heavy_quiet"] = heavy_quiet

    sharp = root / "sharp.jpg"
    _make_text_frame(sharp)
    files["sharp"] = sharp

    blurred = root / "blurred_low_contrast.jpg"
    _make_text_frame(blurred, bg=(190, 190, 190), fg=(130, 130, 130), blur=6)
    files["blurred"] = blurred

    dark = root / "dark.jpg"
    Image.new("RGB", (1280, 720), (0, 0, 0)).save(dark, quality=95)
    files["dark"] = dark

    corrupt = root / "corrupt.mp4"
    corrupt.write_bytes(b"not a real video file")
    files["corrupt"] = corrupt

    video = root / "sample.mp4"
    _run(
        [
            FFMPEG, "-hide_banner", "-loglevel", "error", "-y",
            "-f", "lavfi", "-i", "testsrc2=size=640x480:rate=10:duration=3",
            "-f", "lavfi", "-i", "sine=frequency=1000:sample_rate=48000:duration=2.4",
            "-af", "volume=5dB,apad=pad_dur=0.6",
            "-t", "3",
            "-c:v", "libx264", "-pix_fmt", "yuv420p",
            "-c:a", "aac", str(video),
        ]
    )
    files["video"] = video
    return files


def test_good_audio_passes_all_checks(synthetic):
    result = mq.analyze_audio(synthetic["good"])
    assert result["status"] == "passed"
    assert result["unintelligible"] is False
    assert set(result["checks"]) == AUDIO_CHECKS
    assert all(entry["status"] == "passed" for entry in result["checks"].values())

    metrics = result["metrics"]
    assert -19.0 <= metrics["integrated_lufs"] <= -14.0
    assert metrics["true_peak_dbfs"] <= -1.0
    assert metrics["clipping_ratio"] <= 0.001
    assert metrics["snr_db"] >= 10.0
    assert metrics["silence_ratio"] <= 0.40
    assert metrics["speech_band_ratio"] >= 0.45
    assert metrics["loudness_consistency_db"] <= 12.0
    assert metrics["frame_rms_p10_db"] <= metrics["frame_rms_p50_db"] <= metrics["frame_rms_p90_db"]
    assert metrics["max_volume_db"] > -20.0
    assert "measurement unavailable" not in " ".join(result["reasons"])


def test_quiet_and_clipped_audio_distinguish_unintelligible(synthetic):
    quiet = mq.analyze_audio(synthetic["quiet"])
    assert quiet["status"] == "failed"
    assert quiet["unintelligible"] is False
    assert quiet["metrics"]["integrated_lufs"] < -19.0
    assert quiet["checks"]["integrated_loudness"]["status"] == "failed"
    assert "too low" in quiet["checks"]["integrated_loudness"]["detail"]
    assert "not flagged unintelligible" in " ".join(quiet["reasons"])

    clipped = mq.analyze_audio(synthetic["clipped"])
    assert clipped["status"] == "failed"
    assert clipped["metrics"]["clipping_ratio"] > 0.05
    assert clipped["unintelligible"] is True
    assert clipped["checks"]["clipping"]["status"] == "failed"
    assert clipped["checks"]["true_peak"]["status"] == "failed"
    assert any("unintelligible" in reason for reason in clipped["reasons"])

    heavy = mq.analyze_audio(synthetic["heavy_quiet"])
    assert heavy["status"] == "failed"
    assert heavy["unintelligible"] is True
    assert heavy["metrics"]["silence_ratio"] > 0.6
    assert heavy["metrics"]["rms_speech_dbfs"] < -35.0


def test_sharp_synthetic_frame_passes_with_real_ocr(synthetic):
    result = mq.analyze_frames(
        [synthetic["sharp"]],
        source_width=1280,
        source_height=720,
        duration_seconds=2.0,
    )
    assert result["status"] == "passed"
    assert result["unreadable_teaching_material"] is False
    metrics = result["metrics"]
    assert metrics["sharpness_median"] > 120.0
    assert metrics["low_sharpness_frame_ratio"] == 0.0
    assert metrics["ocr_text_frames"] >= 1
    assert metrics["ocr_text_boxes_median"] >= 1
    assert metrics["ocr_confidence_median"] >= 0.55
    assert result["checks"]["text_readability"]["status"] == "passed"
    assert result["checks"]["sharpness"]["status"] == "passed"
    assert result["checks"]["resolution"]["status"] == "passed"
    assert result["checks"]["lighting"]["status"] == "passed"
    assert result["checks"]["obstructed"]["status"] == "passed"
    assert result["evidence_frames"] == [str(synthetic["sharp"])]


def test_blurred_dark_and_no_text_paths(synthetic, monkeypatch):
    monkeypatch.setattr(mq, "_OCR_ENGINE", _NoTextOCR())

    no_text_sharp = mq.analyze_frames(
        [synthetic["sharp"]],
        source_width=1280,
        source_height=720,
        duration_seconds=2.0,
    )
    assert no_text_sharp["metrics"]["ocr_text_frames"] == 0
    assert no_text_sharp["metrics"]["ocr_confidence_median"] is None
    assert no_text_sharp["checks"]["text_readability"]["status"] == "unverified"
    assert no_text_sharp["status"] == "unverified"
    assert no_text_sharp["unreadable_teaching_material"] is False

    blurred = mq.analyze_frames(
        [synthetic["blurred"]],
        source_width=1280,
        source_height=720,
        duration_seconds=2.0,
    )
    assert blurred["status"] == "failed"
    assert blurred["unreadable_teaching_material"] is True
    assert blurred["metrics"]["sharpness_median"] < 60.0
    assert blurred["metrics"]["low_sharpness_frame_ratio"] == 1.0
    assert blurred["checks"]["sharpness"]["status"] == "failed"

    dark = mq.analyze_frames(
        [synthetic["dark"]],
        source_width=1280,
        source_height=720,
        duration_seconds=2.0,
    )
    assert dark["status"] == "failed"
    assert dark["metrics"]["dark_frame_ratio"] == 1.0
    assert dark["checks"]["obstructed"]["status"] == "failed"
    assert dark["checks"]["lighting"]["status"] == "failed"
    assert dark["unreadable_teaching_material"] is True
    assert any(
        "majority of sampled frames near-black/blank" in reason
        for reason in dark["reasons"]
    )


def test_dark_background_readable_slides_pass(tmp_path, monkeypatch):
    image = Image.new("RGB", (1280, 720), (8, 8, 8))
    draw = ImageDraw.Draw(image)
    font = ImageFont.load_default(size=64)
    for index, line in enumerate((
        "LOAD BALANCING IN DISTRIBUTED SYSTEMS",
        "Workload distribution across nodes",
        "Round robin and least connection",
    )):
        draw.text((70, 80 + index * 180), line, fill=(250, 250, 250), font=font)
    dark_slide = tmp_path / "dark_slide.jpg"
    image.save(dark_slide, quality=95)

    class _DarkTextOCR:
        def __call__(self, _path):
            return ([[[[0, 0], [10, 0], [10, 10], [0, 10]],
                      "LOAD BALANCING IN DISTRIBUTED SYSTEMS", 0.92]], 0.01)

    monkeypatch.setattr(mq, "_OCR_ENGINE", _DarkTextOCR())
    monkeypatch.setattr(mq, "_OCR_IMPORT_ERROR", None)
    result = mq.analyze_frames(
        [dark_slide], source_width=1280, source_height=720, duration_seconds=120.0,
    )
    assert result["metrics"]["dark_frame_ratio"] == 1.0
    assert result["metrics"]["ocr_confidence_median"] >= 0.55
    assert result["status"] == "passed"
    assert result["unreadable_teaching_material"] is False
    assert result["checks"]["lighting"]["status"] == "passed"
    assert result["checks"]["obstructed"]["status"] == "passed"


def test_corrupt_and_missing_streams_unverified_not_exception(synthetic):
    corrupt = mq.analyze_media(synthetic["corrupt"])
    assert corrupt["schema_version"] == 1
    assert corrupt["evidence_status"] == {"audio": "unverified", "visual": "unverified"}
    assert corrupt["audio"]["status"] == "unverified"
    assert corrupt["visual"]["status"] == "unverified"
    assert set(corrupt["probe"]) == {
        "duration_seconds", "width", "height", "fps",
        "video_codec", "audio_codec", "bitrate",
    }
    assert all(value is None for value in corrupt["probe"].values())
    assert corrupt["file"].endswith("corrupt.mp4")
    assert corrupt["analyzed_at"].endswith("Z")

    audio_only = mq.analyze_media(synthetic["good"])
    assert audio_only["audio"]["status"] == "passed"
    assert audio_only["visual"]["status"] == "unverified"
    assert audio_only["probe"]["width"] is None
    assert any("no video stream" in reason for reason in audio_only["visual"]["reasons"])

    assert mq.analyze_visual(synthetic["corrupt"])["status"] == "unverified"
    missing = mq.analyze_audio(synthetic["root"] / "missing.mp4")
    assert missing["status"] == "unverified"
    assert missing["unintelligible"] is False


def test_analyze_media_video_and_cli_json(synthetic, tmp_path, monkeypatch):
    monkeypatch.setattr(mq, "_OCR_ENGINE", _NoTextOCR())
    result = mq.analyze_media(synthetic["video"], sample_count=2)
    assert result["schema_version"] == 1
    assert result["analyzed_at"].endswith("Z")
    probe = result["probe"]
    assert probe["width"] == 640
    assert probe["height"] == 480
    assert probe["fps"] == pytest.approx(10.0, abs=0.1)
    assert probe["video_codec"] == "h264"
    assert probe["audio_codec"] == "aac"
    assert 2.5 <= probe["duration_seconds"] <= 3.5
    assert isinstance(probe["bitrate"], int) and probe["bitrate"] > 0

    metrics = result["audio"]["metrics"]
    assert set(metrics) == set(mq.AUDIO_METRIC_KEYS)
    assert result["audio"]["status"] == "passed"
    assert result["visual"]["metrics"]["sample_count"] == 2
    assert result["visual"]["metrics"]["resolution"] == "640x480"
    assert result["visual"]["metrics"]["sampled_resolution"] == "640x480"
    assert len(result["visual"]["evidence_frames"]) == 2
    for frame in result["visual"]["evidence_frames"]:
        assert Path(frame).exists()
        assert not frame.startswith("data:")
    assert result["visual"]["checks"]["resolution"]["status"] == "passed"
    assert result["visual"]["checks"]["text_readability"]["status"] == "unverified"

    out = tmp_path / "result.json"
    code = mq.main([str(synthetic["corrupt"]), "--json-out", str(out)])
    assert code == 0
    written = json.loads(out.read_text(encoding="utf-8"))
    assert written["schema_version"] == 1
    assert written["evidence_status"]["audio"] == "unverified"
