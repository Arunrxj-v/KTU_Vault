# KTU Vault — Video Quality Progress

Generated: 2026-12-28T16:11:42.307285+00:00 from `audit/video-quality-run/quality.sqlite` (actual DB queries).

## Counts

| Metric | Count |
|---|---:|
| questions | 62950 |
| mappings | 29070 |
| unique_videos | 17992 |
| subjects_with_mappings | 606 |
| evaluations | 12 |
| evaluated_unique_videos | 7 |
| subjects_evaluated | 4 |
| media_analyzed | 6 |
| media_unavailable | 1 |
| transcripts_available | 7 |
| reviews_available | 12 |
| candidate_runs | 8 |
| review_queue_total | 2 |
| review_queue_pending | 2 |
| review_queue_applied | 0 |
| guarded | 334 |
| ytdlp_backoff_until | 1798476056.5086083 |
| fetch_errors | 3 |
| mappings_remaining_evaluable | 28726 |
| mappings_skipped_integrity | 126 |

## Breakdown

- Question integrity: {"manual_review": 47260, "unverified": 749, "verified": 14941}
- Evaluation status: {"rejected": 12}
- Top reported questions: none
- yt-dlp last rate limit: {"at": "2026-12-28T15:40:56.508610+00:00", "until": 1798476056.5086083, "error": "ERROR: Unable to download video subtitles for 'en': HTTP Error 429: Too Many Requests", "context": "post-30min retry probe video 1im9Isc4mcc"}

## Recent review queue items

- {"created_at": "2026-12-28T16:06:29.702766+00:00", "decision": "reject", "existing_video": "3IaB2a8tXLA", "id": "q2-3IaB2a8tXLA-20261228T160629Z", "proposed_score": null, "proposed_video": null, "question_id": 2, "status": "pending"}
- {"created_at": "2026-12-28T14:47:33.251281+00:00", "decision": "reject", "existing_video": "dHmpNRZ2Flo", "id": "q644-dHmpNRZ2Flo-20261228T144733Z", "proposed_score": null, "proposed_video": null, "question_id": 644, "status": "pending"}

## Recent candidate runs

- {"question_id": 2, "score": 52.0, "status": "rejected", "video_id": "A8rH4hkv970"}
- {"question_id": 644, "score": 29.86, "status": "rejected", "video_id": "ppFYIsQN-s8"}
- {"question_id": 644, "score": 83.86, "status": "rejected", "video_id": "nbC7efrm2vs"}
- {"question_id": 644, "score": 64.71, "status": "rejected", "video_id": "yG8xiK7Vorc"}
- {"question_id": 644, "score": 29.86, "status": "rejected", "video_id": "ppFYIsQN-s8"}
- {"question_id": 644, "score": 1.0, "status": "rejected", "video_id": "6HHeHTM5zYo"}
- {"question_id": 644, "score": 83.86, "status": "rejected", "video_id": "nbC7efrm2vs"}
- {"question_id": 644, "score": 64.71, "status": "rejected", "video_id": "yG8xiK7Vorc"}

## Mission notes

- VQ01-VQ08 implemented/validated; VQ09 BLOCKED externally by persistent YouTube subtitle HTTP 429 on both arunhplap and AMD. See audit/VIDEO_QUALITY_BLOCKED.md.
- Quality regression suites: 103 tests passed (final run 2026-12-28T16:09Z); frontend tsc --noEmit passed.
- DB-verified evaluations: 12 across 7 unique videos and 4 subjects (CS307, CST303, CST402, EE465); all rejected with preserved evidence. Remaining evaluable mappings: 28,726; skipped extraction-repair processing/failed mappings: 126; guard log rows: 334.
- Processed all existing mappings with cached transcripts: 3IaB2a8tXLA across CST303/CS307 (q2 83.71, q9771 71.71, q11875 77.71, q28913 75.71, q49784 85.71; rejected mainly on deterministic audio loudness/true-peak, per-question relevance reviews stored), plus 6HHeHTM5zYo q48300 EE465 64.57 (wrong subject).
- Known negative CST402 q644 dHmpNRZ2Flo 41.86 rejected; 4 alternatives evaluated (yG8xiK7Vorc 64.71, nbC7efrm2vs 83.86 audio true-peak fail, ppFYIsQN-s8 29.86, 6HHeHTM5zYo 1.0); no verified candidate, queued unreplaced with evidence.
- Cached candidate A8rH4hkv970 for CST303 q2: transcript existed but media download returned HTTP 403, evaluation rejected 52.0 with audio/visual unresolved; no replacement proposed. Apply/rollback path tested; production overlay data/verified-question-videos.json remains absent.
- AMD server reachable via provisioned key: OpenCode returns 401 invalid credential (model reviews remain on arunhplap); yt-dlp on AMD also receives HTTP 429 for YouTube subtitles; media download endpoint works but no transcript verification possible. Access controls not bypassed.
- Persisted backoff yt_dlp_backoff_until=1798476056.5086083 (2026-12-28T16:40:56Z); capped user systemd timer ktu-video-quality.timer (CPUQuota=10%, MemoryMax=1500M, Nice=19, LIMIT=5 PRIORITY=reported, every 30 min) auto-resumes via audit/video_quality_batch_worker.sh.
- Only arunhplap and AMD used; no Mac; no Ollama/other models; only opencode-go/deepseek-v4.1-flash via OpenCode CLI.

