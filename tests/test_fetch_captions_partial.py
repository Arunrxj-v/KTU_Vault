from types import SimpleNamespace

import pytest

from audit import video_quality_worker as vqw


VALID_VTT = """WEBVTT

00:00:00.000 --> 00:00:02.000
Hello from English captions.
"""


def test_fetch_captions_returns_partial_captions_on_nonzero_exit(monkeypatch, tmp_path):
    def fake_run(cmd, **kwargs):
        dest = tmp_path / "caps.en.vtt"
        dest.write_text(VALID_VTT, encoding="utf-8")
        return SimpleNamespace(
            returncode=1,
            stdout="",
            stderr="ERROR: Unable to download video subtitles for 'ml': HTTP Error 429",
        )

    monkeypatch.setattr(vqw.subprocess, "run", fake_run)

    transcript = vqw.fetch_captions("x", tmp_path)

    assert transcript is not None
    assert "Hello from English captions." in transcript["text"]
    assert transcript["source"] == "captions"


def test_fetch_captions_raises_rate_limited_when_no_captions(monkeypatch, tmp_path):
    def fake_run(cmd, **kwargs):
        return SimpleNamespace(
            returncode=1,
            stdout="",
            stderr="ERROR: Unable to download video subtitles for 'ml': HTTP Error 429",
        )

    monkeypatch.setattr(vqw.subprocess, "run", fake_run)

    with pytest.raises(vqw.RateLimited):
        vqw.fetch_captions("x", tmp_path)
