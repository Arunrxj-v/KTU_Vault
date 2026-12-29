# KTU Vault — Autonomous YouTube Recommendation Quality Upgrade Ledger

Updated: 2026-12-27T19:00Z
AI model: `opencode-go/hy4-flash` (verified via OpenCode CLI, `model_check: HY4_FLASH_OK`)
Free contributor models: disabled for this task.

## Verified existing implementation (Codex work)
- `audit/recommendation_engine.py`, `audit/youtube_data_api.py`, `audit/audit_video_recommendations.py`,
  `audit/publish_video_recommendations.py`, `audit/video_audit_status.py`, `audit/run_video_audit_worker.sh`,
  `tests/test_recommendation_engine.py`, `tests/test_youtube_data_api.py`.
- Backend/frontend integration already wired to the approved overlay; 27 targeted tests previously reported, 9 focused engine/API tests pass now.
- Persistent systemd timer `ktu-video-audit.timer` + service `ktu-video-audit.service` active; one instance only.
- SQLite checkpoint and quota ledger operational: 57,526 audit checkpoints, 224,661 discovery jobs, 204 discovered videos cached, daily local quota 8,942/9,000 units used at 19:00 UTC.
- `YOUTUBE_API_KEY` present in `.env` and used without logging/printing.
- Backup and rollback files present (`legacy-*.json`, publish script backup procedure).

## Key findings / blockers
- Metadata-only recommendations are not approved for publication; 57,526 questions currently require content evidence/review.
- Authorized transcripts/captions are not broadly available. Official YouTube captions download requires caption-edit permission; no fabricated transcripts are permitted.
- Current discovery queue of 224,572 pending searches is far too broad for the 9,000-unit/day local budget. Need topic/module-level query consolidation and HY4.1 Flash review batches before replacement report is ready.
- Production mapping changes require explicit user approval; no production overlay changes made.
- systemd service was active for ~8 minutes at 19:00 UTC; monitor completion before editing checkpoint DB.

## Task ledger
| ID | Description | Dependencies | Status | Attempts | Evidence | Last checkpoint | Failure | Next action |
|---|---|---|---|---:|---|---|---|---|
| T01 | Verify repository, existing Codex outputs, running jobs, model config | none | DONE | 1 | Model check OK; systemd timer active; uncommitted files preserved | 2026-12-27T19:00Z | none | Keep uncommitted Codex work intact |
| T02 | Stabilize status command under active SQLite worker | T01 | DONE | 1 | Added 30s readonly timeout; status output produced | 2026-12-27T19:00Z | initial `database is locked` | Superseded by T08 |
| T03 | Confirm engine/API regression tests | T01 | DONE | 1 | 9 passed (`test_recommendation_engine.py`, `test_youtube_data_api.py`) | 2026-12-27T18:59Z | none | Run full suite later |
| T04 | Harden discovery queue / reduce redundant searches | T01,T03 | DONE | 3 | Normalized `Marks`-prefixed search queries in `recommendation_engine.py`; added test; added periodic SQLite commit + atomic report/summary checkpoint every 250 rows in `audit_video_recommendations.py`; 10 engine/API tests, 123 full tests pass; SQLite PRAGMA quick_check=ok | 2026-12-27T19:23Z | prior 22m D-state disk stall | Timer DISABLED after repeat 20m D-state disk stalls on 2026-12-28; checkpoint safe (PRAGMA quick_check=ok), atomic 250-row report checkpoint verified after fixing file-handle reuse bug; `os.replace` works safely across checkpoints; re-enable only after disk/SQLite I/O mitigation |
| T05 | Authorized evidence import and HY4.1 Flash review batches | T04 | BLOCKED_EVIDENCE | 3 | HY4.1 Flash via OpenCode CLI implemented `audit/video_review_intake.py` (validates evidence/review contract, question_hash/transcript_hash bindings, dimensions, reason/timestamp) and `audit/build_video_replacement_report.py` (dry-run Markdown + JSON summary; no production writes); 27 focused tests pass | 2026-12-27T19:27Z | none | Build batched HY4.1 Flash reviewer for authorized evidence and run on real candidates |
| T06 | Comprehensive dry-run replacement report | T05 | PENDING | 0 | 0 eligible replacements | — | — | Generate only after evidence/reviews exist |
| T07 | Backup/rollback workflow test | T01 | PENDING | 0 | Publish script present, not yet tested | — | — | Test on temp overlay path only |
| T08 | Full status dashboard metrics (schemes/branches/semesters, CPU/RAM/GPU, ETA) | T02 | DONE | 1 | HY4.1 Flash via OpenCode CLI extended `video_audit_status.py`; verified JSON includes schemes/branches/semesters/subjects/questions/mappings/topics/quota/CPU/RAM/GPU/measured-throughput ETA; fixed set serialization and model_check string | 2026-12-27T19:11Z | fixed 2 runtime bugs after HY4 turn | Keep status command as the persistent dashboard |
| T09 | Approval gate before production overlay changes | T06,T07 | BLOCKED_USER_APPROVAL | 0 | No production writes performed | — | requires approval | Present dry-run report for approval |
