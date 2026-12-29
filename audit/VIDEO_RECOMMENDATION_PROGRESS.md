# Video recommendation progress

- Ranking regression fixed. Algorithm names alone do not satisfy checks for defining steps. The heuristic ranks evidence for review. Only question-specific reviewed ratings authorize a publishable proposal.
- Backend and all three question video surfaces are wired to the approved recommendation overlay, including timestamped links. The old URL fields remain available in audit reports and the legacy mapping backup.
- The first two comprehensive passes processed 57,526 rows and all 29,070 legacy mappings across a catalog of 721 subjects, 3 schemes, 12 branches and 8 semesters. The second pass completed live search for five questions with three caption requests. The separate Dijkstra probe retrieved one English track and got HTTP 429 for the Malayalam track. The English track is noisy and has no approved academic assessment.
- The YouTube Data API client uses search and video details, region and language checks, a daily SQLite quota ledger, bounded retries, and a seven-day query cache. Similar questions reuse discovery queries using scheme-specific subject IDs, modules, and existing topic or semantic cluster identifiers. A first API-mode run exposed a null syllabus title, which was handled before retrying.
- Validation passed for 27 targeted Python tests and frontend TypeScript checking. GPU enumeration found a GTX 1050, while the installed ONNX Runtime did not expose CUDA. The pipeline currently runs on CPU. No AI model or production service was started.
- Pending work includes live API verification, breadth of discovery and content review, independent quality calibration, and publishing approved recommendations. The local project has no YOUTUBE_API_KEY entry yet.

## Run and recover

Run from the repository root with `.venv/bin/python audit/audit_video_recommendations.py --search-budget 4`. Add `YOUTUBE_API_KEY` to the project `.env` to enable API discovery. The run directory contains SQLite checkpoints, a full report, a summary, and a snapshot of affected legacy records. Rerun against the same directory to reuse checkpoints. Run only one audit per directory.

Authorized evidence can be supplied as JSONL with `--evidence`. Each entry identifies `video_id`, `source`, `availability`, `last_checked`, and `transcript_text` or a `transcript` list with `text` and `start_time`. Optional chapter timestamps use `chapters` with `start_time`. Reviews supplied with `--reviews` bind `question_id` and `video_id` to the report's `question_hash` and the SHA-256 of the transcript serialized as sorted-key JSON. A review includes `reason`, optional integer `timestamp`, and all five `dimensions` on the 0–100 scale. Reviewers should confirm the spoken language, syllabus fit, correctness, and the requested type of explanation against the actual material. Caption download through the official YouTube API requires permission to edit those captions.

After explicit approval, `audit/publish_video_recommendations.py` accepts the approved report, its SHA-256 digest, and explicit question IDs. It backs up the approved overlay before atomically replacing it. To roll back, restore that backup to `data/verified-question-videos.json` using a temporary file in the same directory and an atomic rename. An initially absent overlay has an empty backup. Production and deployment require separate authorization.

## Latest audit run

The API mode dry run finished in 24.44 seconds with 56,600 discovery groups. It reported 57,526 cases requiring review and three legacy associations with cached unavailable status. It made zero YouTube Data API requests because the key was absent. No replacement met the review requirement. The report records this evidence gap and remains available alongside the legacy backup and checkpoint database.

## Live API verification

With the key present in `.env`, the bounded live run finished successfully in 29.3 seconds. It completed discovery for two questions with four API requests and reused 57,524 checkpoints. All 57,526 questions still require review. This batch supplied no new transcript evidence or eligible replacements.

## Persistent full discovery

The resource-limited `ktu-video-audit.service` and `ktu-video-audit.timer` are installed as user systemd units. User lingering is enabled. The timer runs every four hours aligned to Pacific Time, catches up after interruptions, and checks after boot. Each run advances the full query queue within a conservative daily budget of 9,000 local accounting units, charging 100 per search and one per video details request. This is a local spending limit. Project quota and consumption by other callers are visible in Google Cloud Console. HTTP 429 pauses future requests for at least 30 minutes and honors longer Retry-After values. A provider quota error pauses until the next Pacific midnight.

From the repository root, run `.venv/bin/python audit/video_audit_status.py`. Use `systemctl --user status ktu-video-audit.timer ktu-video-audit.service` to inspect scheduling, and `journalctl --user -u ktu-video-audit.service -n 30 --no-pager` for recent completed runs. Status counts search jobs directly from the queue. Question and review totals reflect the last atomically published dry-run report.

The catalog has 721 subjects, 57,526 PYQs, 29,070 existing mappings and zero records in the academic topics table. The discovery workflow derives 56,600 groups from question text and available curriculum context. The current queue has over 224,000 distinct searches. At the configured budget a complete search of that queue would take years. Discovery can keep running independently while authorized evidence and reviews are added to the run directory. Cached evidence can be reused by video ID. Each proposed match still needs a question-specific review because questions on the same topic can ask for different methods or depth.

Search completion survives metadata expiry so the queue keeps advancing. Expired search payloads are purged and completed searches with expired records can be refreshed in a later audit campaign. The approval workflow remains gated on reviewed recommendations.


## HY4.1 Flash orchestration status (2026-12-27T19:11Z)

- Verified existing Codex work preserved (uncommitted engine/API/backend/frontend/tests/checkpoints). No git reset/init.
- Verified `opencode-go/hy4-flash` via OpenCode CLI (`HY4_FLASH_OK`); Beam/Iceman/Codex/Ollama are not used for this task.
- `ktu-video-audit.timer` and a single `ktu-video-audit.service` instance are active; YOUTUBE_API_KEY exists in `.env` and is used without exposure.
- `audit/video_audit_status.py` upgraded with HY4.1 Flash to report schemes, branches, semesters, subjects, questions, mappings, academic topics, discovered videos, question/review counts, quota, HY4 usage, CPU/RAM/GPU and measured-throughput ETA. Handles locked SQLite without fabrication.
- Current status: 57,526 PYQs, 29,070 existing mappings, 89 discovery jobs completed, local quota 8,942/9,000 units used, 57,526 questions still require content evidence and review, 0 verified replacements, 0 production mapping changes.
- Persistent ledger: `audit/VIDEO_RECOMMENDATION_TASK_LEDGER.md`.


## T04 hardening (2026-12-27T19:20Z)

- Query generation now strips `Marks` table-header leaks and leading prompt boilerplate before constructing YouTube searches (`audit/recommendation_engine.py`), reducing duplicate meaningless queries.
- `audit/audit_video_recommendations.py` now commits SQLite checkpoints and atomically refreshes `report.jsonl`/`summary.json` every 250 processed rows, preventing a long interruption from leaving only an uncommitted `report.tmp`.
- Focused engine/API tests: 10 passed.
- Persistent timer is active but the stalled 18:54Z service was stopped; next automated run remains scheduled at 20:15 UTC with conservative resource limits.


## T05 review intake foundation (2026-12-27T19:27Z)

- HY4.1 Flash via OpenCode CLI implemented `audit/video_review_intake.py` and `audit/build_video_replacement_report.py`.
- Deterministic validation enforces authorized evidence, `question_hash` and `transcript_hash` bindings, five 0–100 dimensions, reason/timestamp/confidence, and never writes production mappings or SQLite checkpoints.
- Dry-run report generator produces Markdown + JSON summary from `report.jsonl` plus validated reviews.
- Focused tests: 27 passed; full suite: 150 passed.
- Still pending: real authorized transcript evidence, batched HY4.1 Flash content review of candidates, and comprehensive replacement report before approval.


## Evidence availability verification (2026-12-27T19:30Z)

- No authorized evidence JSONL or review JSONL is present in `audit/video-recommendation-run/`.
- `youtube_transcript_api`, `whisper`, `faster_whisper`, and `torch` are not installed; `yt-dlp` binary exists but no caption-edit permission is assumed.
- Therefore no HY4.1 Flash academic approval or timestamp verification can be produced yet without fabricating evidence; candidates remain provisional/manual-review.


## Bounded topic-grouped HUT300 discovery (2026-12-28T02:44Z)

- HY4.1 Flash via OpenCode CLI implemented `audit/bounded_discovery_shortlist.py` and `tests/test_bounded_discovery_shortlist.py` (6 offline tests pass).
- Calibrated similarity threshold to 0.22 so semantically equivalent PYQs group together while distinct questions stay separate.
- First isolated run (`audit/bounded-discovery-run`, separate SQLite quota/cache DB) grouped 358 HUT300 questions into 273 topic groups and executed 10 targeted queries before YouTube API HTTP 429 rateLimitExceeded.
- Produced 46 unique metadata-screened candidates, all explicitly `UNVERIFIED_NEEDS_REVIEW`; no production proposal or replacement.
- Actual API calls: 21 (10 search.list + 11 videos.list), local quota 1,110/3,000 units used; persisted backoff until 2026-12-28T03:14Z.
- Files: `audit/bounded-discovery-run/shortlist.jsonl`, `shortlist.md`, `summary.json`.
