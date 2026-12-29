# KTU Vault — Audio, Visual and Teaching Quality Upgrade Ledger

Updated: 2026-12-28T16:09Z
Model: `opencode-go/deepseek-v4.1-flash` via OpenCode CLI (exclusive; no Ollama/other models).

## Verified facts
- Image input works; audio input does NOT work via the CLI (`NO_AUDIO`). Audio quality is always deterministic FFmpeg/numpy; the model never hears audio.
- Known regression: CST402 (subject 68), paper 44, question 644 (`What do you mean by load balancing in a distributed environment.`), video `dHmpNRZ2Flo`.
- Paper 44 extraction state: `manual_review` (marks-sum flags only); question 644 text matches the source exactly. Paper integrity gate requires admin confirmation/override for manual_review.
- VQ04 root cause fixed: YouTube search records lacked `duration`/description so all candidates failed metadata filtering. Search now returns full metadata, caches search/metadata, respects quota/backoff, merges local caches, dedupes and ranks robustly.
- Deterministic media repairs: fast per-timestamp frame seeking (no long-video timeout), dark-background readable slides no longer falsely marked unreadable, cached-transcript reuse during caption backoff, persisted caption/media yt-dlp backoff, optimized batch query with SQLite indexes, per-question reviews not skipped on deterministic audio failure (only skipped when no evidence exists).
- Built-in cached-evidence reuse: prior recommendation caption caches were imported only for explicitly reused videos; all mapped videos with cached transcripts were evaluated.
- AMD server is reachable now via provisioned key/tunnel; OpenCode on AMD returns 401 invalid credential (model review stays on `arunhplap`); yt-dlp on AMD also gets HTTP 429 on YouTube subtitles. No access controls bypassed.
- Evaluated evidence (all in `quality.sqlite`):
  - q644 CST402: `dHmpNRZ2Flo` 41.86 rejected; alternatives `yG8xiK7Vorc` 64.71, `nbC7efrm2vs` 83.86 (audio true-peak fail), `ppFYIsQN-s8` 29.86, `6HHeHTM5zYo` 1.0 — all rejected, queued unreplaced with evidence.
  - `3IaB2a8tXLA` (cached transcript, 5 per-question mappings): CST303 q2 83.71, q28913 75.71; CS307 q9771 71.71, q11875 77.71, q49784 85.71 — all rejected (deterministic audio loudness/true-peak failures on strongest; per-question relevance/teaching evidence stored).
  - `6HHeHTM5zYo` q48300 (EE465): 64.57 rejected (wrong subject).
  - Candidate `A8rH4hkv970` for CST303 q2: cached transcript evaluated, media download HTTP 403 → rejected 52.0 (audio/visual unverified); no replacement proposed.
- 103 quality regression tests pass; frontend `tsc --noEmit` passes.

## Task ledger
| ID | Description | Status | Evidence / notes |
|---|---|---|---|
| VQ01 | Verify DeepSeek modalities (image/audio) | DONE | Image answer `42`; audio answer `NO_AUDIO` (WAV + MP3) |
| VQ02 | Deterministic media analysis module + tests | DONE | `audit/media_quality.py`; ffmpeg/ffprobe fallback, fast seek sampling, dark-readable-slide fix; tests pass |
| VQ03 | Quality rubric, mandatory rejections, evidence fusion + tests | DONE | `audit/video_quality.py`; pass/fail/unverified/audio-only/unreadable-board/wrong-subject tests pass |
| VQ04 | DeepSeek review module, quality pipeline, apply/rollback + tests | DONE | `youtube_data_api.py`, `quality_pipeline.py`, `quality_pipeline_cli.py` (`batch-mappings`, `--cached-only`), `video_quality_worker.py`; caches, backoff, per-question reviews, indexes; tests pass |
| VQ05 | Admin review queue API/UI + student video reports + tests | DONE | `backend/app/routers/video_quality.py`, `frontend/components/video-review-queue.tsx`; evidence/candidate fields + manual-review confirmation gate; `tests/test_video_quality_api.py` pass; `tsc --noEmit` passed |
| VQ06 | Run quality analysis on `dHmpNRZ2Flo` (question 644) | DONE | Deterministic media + OpenCode review cached; 41.86 rejected; evidence retained in `quality.sqlite` and pending queue item |
| VQ07 | Discover/evaluate ≥3 alternatives, select strongest verified | DONE | 4 q644 alternatives evaluated (64.71 / 83.86 / 29.86 / 1.0); all rejected; no verified replacement; left queued with evidence; `kEyULvNBCDM` blocked by YouTube 429 |
| VQ08 | Stage/apply validated replacement with backup + rollback | DONE | Validated apply/rollback path tested (integrity gate, manual-review override confirmation, backup, history, exact rollback); cached candidate `A8rH4hkv970` could not be verified due media 403; production overlay untouched |
| VQ09 | Platform-wide prioritized batch + persistent continuation | BLOCKED (in progress) | 12 evaluations across 4 subjects/7 videos (all cached-transcript mappings processed); 28,726 evaluable mappings remain (126 skipped integrity; 334 guard rows); YouTube subtitle HTTP 429 persists on both arunhplap and AMD (backoff until 16:40:56Z); capped user timer `ktu-video-quality.timer` auto-resumes every 30 min; see `VIDEO_QUALITY_BLOCKED.md` and `VIDEO_QUALITY_PROGRESS.md` |
