# Project Status

Updated: 2026-12-18

## Current phase

Phase 8 - testing & deployment (vertical slice operational; full academic expansion pending).

## Completed

- [x] Infrastructure audit of Arun XP Lab: Ubuntu 26.04, 8 CPU, 14 GB RAM, GTX 1050 4 GB,
      131 GB free, Docker 29, Ollama with qwen3:8b/4b, Tailscale networking.
- [x] Dedicated project directory, git repository, documented directory structure.
- [x] Source registry and legal/access notes.
- [x] Downloader with SHA-256 deduplication and dataset manifest.
- [x] Real KTU supplementary papers + official CSE curriculum documents.
- [x] Full CSE S1-S8 curriculum registered (73 subjects, 84 mappings, 2019 scheme).
- [x] OCR fallback (RapidOCR) for scanned papers, with confidence flags.
- [x] Question parser: parts, modules, sub-questions, OR groups, marks, review flags.
- [x] Official syllabus parser: 31 CSE subjects, 130 modules (2019 scheme).
- [x] PostgreSQL schema (36 tables incl. migrations), indexes and constraints.
- [x] Alembic initial migration.
- [x] FastAPI API: catalog, questions, search/filter, answers, progress, bookmarks,
      revision, dashboard, important questions, predicted papers, mock exams, admin.
- [x] Session auth + Google OAuth integration (credentials configured, provider live).
- [x] Semantic clustering and explainable importance scoring.
- [x] Predicted paper generation (A/B/C) with evidence per question.
- [x] Pre-generated, permanently stored answers (100% of the first 180 eligible questions);
      the runtime never calls an AI model.
- [x] Next.js frontend: landing, login, onboarding, dashboard, subject workspace
      (8 tabs), admin dashboard, privacy and terms.
- [x] Background worker + admin-triggered jobs (no AI tasks).
- [x] Docker Compose packaging and local deployment.
- [x] 22 automated tests passing.

## Pending

- [ ] Answer generation for the questions in the newly expanded paper archive.
- [ ] Human review of flagged OCR extractions.
- [ ] 2016 and 2024 scheme curriculum registration (ECE/ME documents staged; CSE pending).
- [ ] More branches (ECE, ME, IT, AI&DS, AI&ML ...) registered from staged documents.
- [ ] Figure cropping workflow for scanned diagrams.
- [ ] Prediction backtesting harness against held-out historical papers.
- [ ] Rate limiting middleware and admin document-upload endpoint.
- [ ] Scheduled update cron installation (script ready, crontab intentionally untouched).
- [ ] pgvector-based embedding search (Python similarity used at current scale).

## Blocked

- Public HTTPS deployment and domain configuration require owner approval and credentials.
- Google OAuth is configured for localhost; a production redirect URI is needed for public deployment.

## Technical decisions

| Decision | Reason |
|---|---|
| PostgreSQL 16 in Docker on port 5433 | Port 5432 is already used by an unrelated service (checkr-db). |
| Redis on 6380 | 6379 may be used by other deployments. |
| Native PyMuPDF text first, RapidOCR only for unusable pages | Requirement: OCR only as fallback; no system tesseract available. |
| Token-set similarity clustering (no embeddings yet) | Works offline at current scale; embedding provider optional. |
| Local Ollama qwen3:4b for answers | No paid API; 4 GB GPU limits larger models. Answers capped and validated. |
| Dev email sign-in | Clearly labelled, disabled in production, so the slice is usable without OAuth secrets. |
| Private localhost binding | Opening public ports requires explicit owner approval. |

## Discovered data sources

- KTU official portal (`ktu.edu.in`) - scheme/regulation documents; some links are JS-served.
- PrepKTU archive - regular + supplementary papers per scheme/branch/semester.
- RGIIT college mirror - official KTU 2019 CSE S5/S6 curriculum PDF.

## Dataset coverage (summary)

- 13 supplementary papers, 183 questions, 156 semantic clusters, 5 subjects with papers.
- 31 subjects with syllabus, 1 branch (CSE), 1 scheme fully loaded (2019).
- ME curricula/syllabi for 2016, 2019 and 2024 collected and checksum-verified in
  `data/raw-stage/me/` (12 PDFs, 56.2 MB) - subject registration pending a ME-aware parser.
- See `DATASET_COVERAGE.md` for the per-subject matrix.

## Known issues

- OCR noise in several scanned papers (flagged `Needs review`; structure may be incomplete).
- CST305 2024 paper yielded only 2 questions due to poor scan quality.
- Local answer model occasionally emits reasoning; only tagged final answers are stored.
- Frontend answer tab loads questions in pages of 15.

## Next actions

1. Configure Google OAuth and switch `APP_ENV=production` when a public deployment is approved.
2. Ingest 2016/2024 curricula and additional branches from verified public sources.
3. Expand the supplementary-paper archive subject by subject; keep coverage reports current.
4. Add human review tooling for flagged questions.
5. Backtest prediction engine on held-out papers before publishing any accuracy claim.
