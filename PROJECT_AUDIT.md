# KTU Vault — Initial Codebase Audit

Date: 2026-12-25 (UTC)
Scope: read-only source + live PostgreSQL audit of `/home/arun/projects/KTU_Supply_Assist/KTU-SupplyPrep`.
Checkpoint: commit `5657790` ("Checkpoint before KTU Vault quality audit"), code archive `backups/checkpoints/pre-audit-20261225T102236Z.tar.gz`.

## 1. Architecture Overview

- **Backend:** FastAPI (`backend/app/`), SQLAlchemy 2.0 ORM, PostgreSQL (localhost:5433, db `supplyprep`), signed-cookie sessions (`itsdangerous`, `backend/app/security.py`), Google OAuth (`backend/app/routers/auth.py`).
- **Frontend:** Next.js App Router (`frontend/app/`, `frontend/components/`), API base in `frontend/lib/api.ts`. Deployed static build under `/home/arun/.local/share/ktu-supplyprep/public/frontend`.
- **Models:** `backend/app/models/catalog.py` (Scheme, Branch, Subject, Syllabus, Module, Topic), `content.py` (SourceDocument, ExaminationPaper, Question, QuestionFigure, Answer, SemanticCluster, PredictedPaper), `users.py` (User, progress, bookmarks, revision, review jobs, error reports, audit logs).
- **Ingestion:** `ingestion/question_parser.py`, `ingestion/clean_question_parser.py`, `ingestion/ocr.py`, `ingestion/figures.py`, `ingestion/paper_loader.py`, `ingestion/prediction.py`, `ingestion/analysis.py`; orchestration scripts under `scripts/`.
- **AI answers:** batch files + `scripts/load_authored_answers.py` versioned loader; no runtime inference in API/frontend.
- **Tests:** `tests/conftest.py`, `tests/test_api.py`, `tests/test_question_parser.py` (pytest).

## 2. Findings by System

### 2.1 Question segmentation, numbering, marks (CRITICAL)
- **Root cause:** two parsers (`question_parser.py` and `clean_question_parser.py`) rely on OCR/native text line order and infer numbers from `question_number_inferred`; when OCR splits a multi-line question or drops left-margin numbers, continuation lines become separate `Question` rows and later question numbers shift.
- **Evidence — CST402 May 2024 regular (`paper 1960`, `2024-may-1176.pdf`):** native PDF text lists Part A numbers 1–10 and Part B 11–19, but DB stores Part A numbers starting `7,8,9,10,11,12,13,14,15,16` and duplicate Part B numbers `14,14,15,15,...` (24 rows vs ~19 real questions). Marks for Part B are `None`.
- **Evidence — CST402 Sept 2026 supplementary (`paper 19`):** image-only 2-page PDF (`get_text()` empty). OCR merged multiple independent questions into 8 rows (`244`–`251`), e.g. row 244 contains Q1 plus `(3) List and brief...`, and rows 248–251 all have number `16` with `marks=None`.
- **Global:** 2,548 / 3,357 papers have duplicate `(section, question_number)` pairs; 240 papers have duplicate Part A numbers; 52,626 question IDs have multiple conflicting snippet bounding boxes across regeneration passes.
- **Affected files:** `ingestion/question_parser.py`, `ingestion/clean_question_parser.py`, `ingestion/ocr.py`, `scripts/reextract_subject.py`, `backend/app/models/content.py` (Question lacks `bbox`, `confidence`, `marks_source`, `extraction_version`).
- **Severity:** CRITICAL — academically wrong questions, numbers, and marks.

### 2.2 Metadata inconsistencies (HIGH)
- `paper 800` (`ECT312`) has `exam_year=1202`, `exam_month='Decembe'` (OCR corruption).
- 1,600+ open `ContentReviewJob` rows for `archive import: part_a_count_*`, `clean_rebuild_parser`, `question-level flags`; 838 for `unreadable question text (5 chars): "Marks"`.
- `Scheme` labels are already explicit: `2019` = "KTU 2019 Scheme", `2024` = "KTU 2024 Scheme", `2016` = "KTU 2015/2016 Legacy Scheme (Pre-2019 KTU B.Tech regulations (2015/2016 cohort))" — the 2016 label is intentional for pre-2019 papers, not an error.
- `catalog.py` exposes `paper_count`, `supplementary_paper_count`, `question_count`, `syllabus_available`, `note_count`; no `last_exam_date` derived from corrupt years. Need verification of frontend "latest exam date" source.
- **Severity:** HIGH for corrupt date; moderate for review-queue backlog.

### 2.3 Semantic clustering and progress inconsistency (HIGH)
- **Root cause:** three different definitions coexist:
  - `me.subject_progress` uses `COUNT(DISTINCT COALESCE(semantic_cluster_id, -id))` → for CST402 = **92** (42 clustered + 50 unclustered Questions each counted individually).
  - `study.subject_analysis` uses `COUNT(DISTINCT semantic_cluster_id)` where non-null → **42**.
  - Dashboard "unique concepts" (frontend) displays **92** but "Preparation progress" displays **0 of 0** due to frontend computing progress from a different field than `subject_progress`.
  - `HistoricalQuestionStat` has 42 rows; `question_hash` distinct = 110 of 117 raw questions.
- **Affected files:** `backend/app/routers/me.py:35`, `backend/app/routers/study.py:109`, `frontend/app/dashboard/page.tsx`, `frontend/app/subjects/[id]/page.tsx`.
- **Severity:** HIGH — inconsistent student-facing counts and 0/0 progress.

### 2.4 AI answer quality and verification (HIGH)
- 51,586 stored answers; answer generation is batch-based with a strict validator (`scripts/load_authored_answers.py:111`: `minimum = 40 if marks is None else max(30, marks*10)`), which over-rejects valid concise 2–3 mark exam answers and inflates review jobs.
- `Answer` has only `quality_status` / `review_status` strings; no separate verification stage, per-mode structured content (Exam Answer / Detailed Explanation / Quick Revision), or source grounding fields.
- Observed Lamport mutual exclusion answer mixed Lamport + Ricart–Agrawala deferred-reply mechanism (user report; needs targeted review).
- `ErrorReport` exists (`admin.py:276`) but lacks category field; student issue reporting UI not evidenced.
- **Severity:** HIGH for correctness/trust; moderate for presentation modes.

### 2.5 Video recommendations (MEDIUM)
- `data/question-topic-videos.json` now maps 29,076 / 58,359 (49.8%) by strict >=2 topic-keyword overlap; earlier bulk weak map was removed.
- `data/youtube-classes.json` module groups still contain repeated video IDs across unrelated modules; `/subjects/{id}/classes` and `/subjects/{id}/question-topic-videos` read JSON directly.
- Deduplication by video ID, broken-link detection, and description/transcript matching are not implemented.
- **Severity:** MEDIUM.

### 2.6 Notes, syllabus, authentication, revision (LOW–MEDIUM)
- Notes/syllabus: `notes.py` serves `/subjects/{id}/notes`, `/classes`, `/questions/{id}/topic-video`; syllabus coverage gaps remain (earlier audit: ~344 subjects without safe public syllabus match). Source labeling is present in DB (`SourceDocument.document_type`, `verification_status`).
- Auth: signed `itsdangerous` cookie with `httponly`, `secure=is_production`, `samesite=lax`; `require_admin` checks `role == 'admin'` server-side. No auth weakening observed.
- Revision scheduling: `RevisionSchedule` unique `(user_id, question_id)` with SM-2-like fields; endpoints in `questions.py`.
- **Severity:** LOW–MEDIUM.

## 3. Prioritized Implementation Plan

### Phase 1 — Critical academic data fixes (do first)
1. **Schema migration (reversible):** add optional `Question.bbox` (JSON), `ocr_confidence` (Float), `marks_source` (String: extracted|inferred|verified), `extraction_version` (String), and `ExaminationPaper.structure_verified` (Boolean) via Alembic or documented reversible SQL. No destructive backfill.
2. **Unified extraction pipeline:** replace ad-hoc OCR row creation with layout-aware parser that uses printed question-number markers, left-margin x-bands, part/module headings, and bounded nearest-marker assignment; reject uncertain rows to `ContentReviewJob` with exact PDF/page/bbox reason. Never silently invent numbers/marks.
3. **Targeted repair:** CST402 May 2024 (`1960`) and Sept 2026 (`19`) using page-level OCR geometry + manual verification against PDF images; preserve original PDFs and snippets. Add regression fixtures for both.
4. **Marks extraction:** derive from `(marks)` tokens and section instructions (`each carries 3 marks`, `each carries 11 marks`), set `marks_source`, create review jobs for conflicts; scheme-aware total-marks validation.
5. **Metadata normalization:** fix `paper 800` year/month from authoritative source or review queue; normalize subject names only where proven spacing artifacts exist.
6. **Central metrics service:** `backend/app/services/metrics.py` with explicit definitions — raw questions, validated questions, unique concepts (`semantic_cluster_id` or stable hash fallback), semantic clusters, repeated concepts, completed/bookmarked/revision counts. Both `me.py` and `study.py` consume it; frontend progress uses `subject_progress`. Add unit + integration tests.

### Phase 2 — AI answer quality and reliability
7. Verifier stage and statuses (`ai_generated_unverified`, `auto_checked`, `needs_review`, `human_verified`) as separate columns/rows; source-grounded prompt using syllabus/modules/notes; answer presentation modes stored as structured sections rather than three separate LLM calls per load.
8. Bounded retry admin queue for missing/failed answers; cost estimate before bulk runs; student issue-report categories.

### Phase 3–5 — Study resources, UI/UX, Content Quality Monitor
9. Video ID dedup + module relevance scoring + broken-link checks; notes/syllabus availability indicators.
10. Subject workspace tabs (Overview/Syllabus/Notes/Video Classes/PYQs/Progress) and PYQ sticky nav/filters; mobile layout regression tests.
11. Protected `/admin/quality-monitor` backed by server-side `require_admin`, with filters and audit-logged corrections.

### Phase 6 — Testing and verification
12. Extend pytest suite with parser, metrics, auth, admin authorization, and API integration tests using isolated test DB/users; end-to-end browser checks for the listed pages.

## 4. Immediate Next Action
Start Phase 1 task 1–2 via OpenCode CLI: implement reversible schema fields + unified layout-aware question parser with regression fixtures for CST402 May 2024 and Sept 2026, without touching live production data or running bulk AI regeneration.
