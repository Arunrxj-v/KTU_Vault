# KTU Mate

Regular and supplementary examination preparation platform for APJ Abdul Kalam Technological University (KTU)
B.Tech students. Built around **real KTU supplementary question papers**, the **official KTU
curriculum**, exam-oriented answers, historical pattern analysis, predicted practice papers,
mock exams and persistent progress tracking.

> Not affiliated with or endorsed by KTU. Question papers and syllabi remain the property of
> the university. AI-assisted answers are **not** official KTU answer keys.

---

The [controlled public launch guide](documentation/KTU_MATE_LAUNCH.md) covers academic publication, canonical routes, indexing, configuration and rollback.

## 1. What works today

| Area | Status |
|---|---|
| Landing page, privacy, terms | ✅ |
| Google OAuth integration (needs credentials) | ✅ implemented, not configured here |
| Development email sign-in (local only) | ✅ |
| Onboarding: scheme → branch → semester → subjects | ✅ |
| Dashboard with unique-concept progress | ✅ |
| Subject workspace: 8 tabs | ✅ |
| Interactive previous-year questions (no PDFs needed) | ✅ |
| Inline answer expansion with AI notice | ✅ |
| Filtering + full-text search | ✅ |
| Official syllabus as structured content | ✅ (2019 CSE) |
| Historical importance ranking with evidence | ✅ |
| Predicted papers A/B/C with disclaimer | ✅ |
| Mock exam: timer, autosave, review flags, submit, result | ✅ |
| Revision queue (SM-2 inspired) + bookmarks | ✅ |
| Admin dashboard: coverage matrix, stats, review queue, jobs | ✅ |
| Background worker (predictions, parsing, answer generation) | ✅ |
| Automated tests | ✅ 20 tests |
| Docker Compose deployment | ✅ |

### Honest data limits

- **13 real supplementary papers**, **183 extracted questions**, **156 semantic clusters**,
  31 CSE subjects with syllabi (2019 scheme) are loaded.
- Only the 2019 CSE curriculum is verified. 2016 and 2024 scheme curricula are not yet ingested.
- Many source papers are scans: OCR text is flagged when uncertain (`Needs review` badges).
- Answer generation is deliberately bounded: only a subset of questions have authored answers;
  the rest are marked as pending rather than filled with invented content. Coverage is in
  `ANSWER_GENERATION_PROGRESS.md`.
- No extracted diagrams: the scanned papers contain no separable embedded figures.
- Predicted-paper accuracy is **not claimed** - no backtesting has been documented yet.

Full coverage: [`documentation/DATASET_COVERAGE.md`](documentation/DATASET_COVERAGE.md) ·
Missing resources: [`documentation/MISSING_RESOURCES.md`](documentation/MISSING_RESOURCES.md).

---

## 2. Architecture

```
                    ┌──────────────────────────────┐
  Browser ─────────▶│ Next.js frontend (:3000)     │
                    │ App Router · TS · Tailwind   │
                    └──────────────┬───────────────┘
                                   │ REST (credentials include)
                    ┌──────────────▼───────────────┐
                    │ FastAPI backend (:8000)      │
                    │ SQLAlchemy · Pydantic        │
                    └───┬─────────┬────────────┬───┘
                        │         │            │
              ┌─────────▼──┐ ┌────▼─────┐ ┌────▼─────────────┐
              │ PostgreSQL │ │ Redis    │ │ AI engine        │
              │ (data)     │ │ (queue)  │ │ Ollama / OpenAI  │
              └─────────▲──┘ └────┬─────┘ └──────────────────┘
                        │         │
                    ┌───┴─────────▼────────────┐
                    │ Background worker        │
                    │ parse · predict · answer │
                    └──────────────────────────┘
```

### Repository layout

```
KTU-SupplyPrep/
├── backend/          FastAPI app (models, routers, security, alembic migrations)
├── frontend/         Next.js app (landing, onboarding, dashboard, workspace, admin)
├── ingestion/        downloader, OCR, syllabus/question parsers, analysis, prediction
├── ai-engine/        provider-independent answer engine (Ollama / OpenAI-compatible)
├── workers/          answer-generation worker + background job worker
├── scripts/          dataset download, parsing, coverage reports
├── database/         DB init hooks (compose)
├── data/             raw documents, extracted text, processed JSON, manifests
├── tests/            pytest suite (API, parser, prediction, mock flow)
├── infrastructure/   worker Dockerfile
├── documentation/    status, coverage, deployment, security, backup, AI usage
├── docker-compose.yml
└── .env.example
```

---

## 3. Quick start (local development)

Requirements: Python 3.12+, Node 20+, Docker (for PostgreSQL + Redis).

```bash
cp .env.example .env
# set SESSION_SECRET: openssl rand -hex 32

# 1. Database + cache
docker compose up -d db redis

# 2. Python environment
python3 -m venv .venv
.venv/bin/pip install -r backend/requirements.txt

# 3. Schema (either migrations or create_all)
cd backend
DATABASE_URL=postgresql+psycopg://supplyprep:supplyprep@localhost:5433/supplyprep \
  ../.venv/bin/alembic upgrade head
cd ..

# 4. Academic dataset (already present in data/; re-runnable)
.venv/bin/python scripts/download_dataset.py
.venv/bin/python scripts/parse_papers.py
.venv/bin/python ingestion/catalog_loader.py
.venv/bin/python ingestion/paper_loader.py
.venv/bin/python ingestion/analysis.py
.venv/bin/python ingestion/prediction.py

# 5. Frontend dependencies
cd frontend && npm install && cd ..

# 6. Run
cd backend && ../.venv/bin/uvicorn app.main:app --reload --port 8000 &
cd frontend && npm run dev
```

Open <http://localhost:3000>. On localhost, the sign-in page offers a clearly-labelled
development sign-in (disabled automatically when `APP_ENV=production`).

### Google OAuth

1. Create an OAuth client at <https://console.cloud.google.com/apis/credentials>.
2. Authorized redirect URI: `http://localhost:8000/api/auth/google/callback`
   (or `https://your-domain/api/auth/google/callback` in production).
3. Set `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET`, `GOOGLE_REDIRECT_URI` in `.env`.
4. Set `APP_ENV=production` and `DEV_AUTH_ENABLED=false` for public deployments.

Secrets stay server-side; the browser only ever receives an HTTP-only session cookie.

### Answer preparation (offline, not runtime)

Answers are authored during content preparation and stored in PostgreSQL. The running
application never calls an AI model - "See Answer" only reveals stored content.

```bash
# author batches into data/generated-answers/batches/*.json, then:
.venv/bin/python scripts/load_authored_answers.py
.venv/bin/python scripts/link_predicted_answers.py
.venv/bin/python scripts/answer_progress_report.py   # ANSWER_GENERATION_PROGRESS.md
```

No AI provider is configured at runtime. Ollama is not required by this application.
See [`documentation/AI_USAGE.md`](documentation/AI_USAGE.md) and
[`documentation/MULTI_AGENT.md`](documentation/MULTI_AGENT.md).

---

## 4. Docker deployment

```bash
cp .env.example .env      # edit secrets
docker compose up -d --build
```

Services bind to `127.0.0.1` only by default (private deployment):

- frontend: <http://localhost:3000>
- backend API + docs: <http://localhost:8000/docs>
- PostgreSQL: `127.0.0.1:5433` · Redis: `127.0.0.1:6380`

No existing service on the host is modified. See
[`documentation/DEPLOYMENT.md`](documentation/DEPLOYMENT.md) for the full deployment,
HTTPS/reverse-proxy and public-access procedure.

---

## 5. Testing

```bash
.venv/bin/python -m pytest tests/ -v
```

The suite runs against an isolated `supplyprep_test` PostgreSQL database and covers:
question-paper parsing (structure, marks, modules, OR groups, missing marks), API security
(401/403), progress persistence, bookmarks, filtering/search, answer expansion, admin
authorization, onboarding, dashboard progress math, empty-dataset division-by-zero handling,
prediction generation and the complete mock-exam flow.

---

## 6. Data pipeline design

```
source discovery → download (checksum dedupe + manifest) → native text / OCR fallback
→ question parsing (parts, modules, sub-questions, OR groups, marks)
→ review flags → PostgreSQL → semantic clustering → importance scoring
→ predicted papers → answer generation (cached) → mock exams → progress
```

Every collected document records: source URL, organization, download date, scheme, branch
applicability, semester, subject code/name, exam year/month/type, document type, SHA-256
checksum, verification status and redistribution status. Raw documents are never overwritten.

Scoring weights are configurable starting assumptions (repetition 35%, recency 20%, marks 20%,
syllabus relevance 15%, structure consistency 10%) and are displayed with their evidence.
They are **not** presented as probabilities.

---

## 7. Documentation

- [Project status](documentation/PROJECT_STATUS.md)
- [Dataset coverage](documentation/DATASET_COVERAGE.md)
- [Missing resources](documentation/MISSING_RESOURCES.md)
- [Deployment guide](documentation/DEPLOYMENT.md)
- [Security](documentation/SECURITY.md)
- [Backup & recovery](documentation/BACKUP_RECOVERY.md)
- [AI usage & cost](documentation/AI_USAGE.md)
- [Data sources](documentation/DATA_SOURCES.md)
