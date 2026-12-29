# KTU Vault — Video Quality Blocked Status

Updated: 2026-12-28T16:09Z (UTC)
Host: `arunhplap`; AMD host `admin@server.tailda589d.ts.net` is reachable via the
provisioned key (`/home/arun/.ssh/amd_ktu_ed25519`, `ktu-amd-dbtunnel.service`
active). Mac is never used. Model/CLI: `opencode-go/deepseek-v4.1-flash` via
OpenCode CLI only (no Ollama/other models).

## Hard external blocker: YouTube subtitle HTTP 429 (persists on both hosts)

yt-dlp receives HTTP 429 on YouTube subtitle downloads. The rate limit survived
the full original 30-minute backoff window (it was retried after expiry at
15:40:56Z and still returned 429):

| Time (UTC) | Host | video_id | Context | Error |
|---|---|---|---|---|
| 2026-12-28T14:27:03Z | arunhplap | `kEyULvNBCDM` | `replace --question-id 644` | subtitle HTTP 429 |
| 2026-12-28T14:47:33Z | arunhplap | `kEyULvNBCDM` | retry during replace 644 | subtitle HTTP 429 |
| 2026-12-28T15:08:31Z | arunhplap | `1im9Isc4mcc` | `batch-mappings --limit 5` | subtitle HTTP 429 |
| 2026-12-28T15:40:56Z | arunhplap | `1im9Isc4mcc` | post-30-min retry probe | subtitle HTTP 429 |
| 2026-12-28T15:51:00Z | AMD `server` | `1im9Isc4mcc` | yt-dlp probe on AMD | subtitle HTTP 429 |

Current persisted backoff in `quality.sqlite` `kv`:

- `yt_dlp_backoff_until` = `1798476056.5086083` (`2026-12-28T16:40:56.508608+00:00`)
- `yt_dlp_last_rate_limit` = JSON with the 15:40:56Z error/context above.

`QualityPipeline.analyze_video` enforces persisted caption/media backoff before
calling yt-dlp; while caption backoff is active, `batch-mappings` defers rows
that lack cached transcripts and continues processing rows whose transcript is
already cached. Access controls are never bypassed and no alternate unofficial
source is used.

## AMD server findings

- Reachable and usable for system tasks (`server`, 4 cores, 3.3 GB RAM); capped
  per-task usage enforced locally (`taskset -c 0,1` / nice 19 / single worker).
- AMD OpenCode CLI returns `401 Invalid credential` for
  `opencode-go/deepseek-v4.1-flash`; vision review cannot be moved there and
  credentials were not copied. Model review stays on `arunhplap`.
- Installed `yt-dlp==2026.12.12` and `httpx` into `/home/admin/ktu-amd/venv` for
  the probe; AMD also receives HTTP 429 on subtitle downloads (same error), so
  offloading does not bypass the YouTube rate limit.

## Second availability blocker

- `6HHeHTM5zYo` media returned `HTTP Error 403: Forbidden` at 14:14:41Z; later a
  retry obtained media and it was evaluated.
- Replacement candidate `A8rH4hkv970` (cached transcript from the earlier
  recommendation cache) returned `HTTP Error 403: Forbidden` on media download at
  16:05:52Z, so its evaluation could not verify audio/visual quality (rejected
  52.0 with unresolved audio/visual checks; no replacement proposed).

## Progress achieved while captions were rate-limited

- Processed all existing mappings that have a cached transcript from the prior
  recommendation cache:
  - `3IaB2a8tXLA` — 5 mappings evaluated per question across CST303 and CS307:
    q2 83.71, q9771 71.71, q11875 77.71, q28913 75.71, q49784 85.71 (all
    rejected; the strongest two fail only deterministic audio loudness/true-peak
    checks; scores/scores per question are retained in `quality.sqlite`).
  - `6HHeHTM5zYo` — mapping q48300 (EE465) evaluated 64.57 (rejected wrong
    subject: electrical harmonics).
- Known negative CST402 q644: 4 alternatives evaluated, all rejected; remains
  queued unreplaced with full evidence.
- Attempted cached-only replacement for CST303 q2 using `A8rH4hkv970`; media 403
  blocked verification, so no replacement was applied.

## Current durable state (query-derived from `quality.sqlite`)

- Questions: 62,950; mappings: 29,070 across 606 subjects; unique mapped videos: 17,992
- Evaluations: 12 (all `rejected`), covering 7 unique videos and 4 subjects
  (CS307, CST303, CST402, EE465)
- Media: 6 analyzed, 1 unavailable; Transcripts: 7 available, 2 failed
- Reviews: 12; Candidate runs: 8; Guard rows: 334
- Review queue: 2 pending items with evidence (`q644-dHmpNRZ2Flo-20261228T144733Z`
  and `q2-3IaB2a8tXLA-20261228T160629Z`); no proposed replacement verified
- Evaluable mappings remaining: 28,726; skipped due to extraction-repair
  processing/failed state: 126
- Production overlay `data/verified-question-videos.json` remains absent (no
  verified replacement candidate to apply).

## Automatic continuation configured

A capped user timer is enabled:

- `ktu-video-quality.service` + `ktu-video-quality.timer` (30-minute cadence,
  `CPUQuota=10%`, `MemoryMax=1500M`, `Nice=19`, `IOSchedulingClass=idle`,
  `LIMIT=5`, `PRIORITY=reported`).
- Worker: `audit/video_quality_batch_worker.sh` (resumes from SQLite; respects
  persisted backoff; defers rows needing fresh captions while backoff is active;
  logs under `audit/video-quality-run/logs/`).

Manual resume:

```bash
cd /home/arun/projects/KTU_Supply_Assist/KTU-SupplyPrep
LIMIT=5 PRIORITY=reported ./audit/video_quality_batch_worker.sh
# or
PATH="$HOME/.local/bin:$PATH" nice -n 19 ionice -c3 \
  .venv/bin/python3 -u audit/quality_pipeline_cli.py batch-mappings \
  --limit 5 --priority reported
```

## Verification

- Quality regression suites: **103 tests passed** (final run 2026-12-28T16:09Z).
- Frontend `tsc --noEmit` passed.
- Apply/rollback path verified by tests (backup, mapping history, manual-review
  integrity confirmation, exact-byte rollback); no production replacement was
  applied because no candidate met the rubric.
