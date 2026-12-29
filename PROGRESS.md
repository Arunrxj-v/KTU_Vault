# KTU Vault — Progress Tracker

Updated: 2026-12-25 12:20 UTC

## Completed
- Safe Git checkpoint committed (`5657790`) and code archive `backups/checkpoints/pre-audit-20261225T102236Z.tar.gz`.
- Full repository + live DB audit written to `PROJECT_AUDIT.md`.
- Prioritized phase plan written to `IMPLEMENTATION_PLAN.md`.
- Phase 1.1: reversible extraction-provenance fields added to `Question` (`bbox`, `ocr_confidence`, `marks_source`, `extraction_version`) with idempotent reversible migration under `database/migrations/`.
- Phase 1.7: centralized `backend/app/services/metrics.py::subject_metrics`; `study.subject_analysis` and `me.subject_progress` consume it; frontend dashboard + subject workspace wired to `unique_concepts` / `total_unique` via `frontend/lib/metrics.ts` (no `0 of 0` when data exists, `0.0%` not NaN); CST402 unique concepts now equals semantic clusters (42).
- Phase 1.2-1.4: added `ingestion/layout_question_parser.py` (layout-aware parser with PyMuPDF geometry + OCR fallback, marks extraction, bbox/ocr_confidence/extraction_version/marks_source/needs_review) and `tests/test_layout_question_parser.py` (9 tests). Existing parsers remain intact. Verified on CST402 May 2024 and Sept 2026 PDFs.
- Phase 1.5: added `ingestion/marks_validation.py` (pure `(N)` token / subquestion / section-instruction validation, `marks_source` provenance, scheme-aware `max_marks` + Part A/B structure total checks, structured warning/review reasons, no fabricated marks on conflict).
- Phase 1.6: added `ingestion/metadata_normalization.py` (pure `exam_year`/`exam_month`/subject-name/code normalization, `ContentReviewJob` reason mapping, duplicate `ExaminationPaper` key detection, invalid semester/scheme association checks; impossible years like 1202 are rejected, never guessed).
- Added `tests/test_marks_and_metadata.py`: 21 synthetic/isolated + read-only live-DB anomaly tests (paper 800 year=1202/month='Decembe'; CST402 May 2024 marks).
- Phase 1.8 (frontend): shared metric formatters (`frontend/lib/metrics.ts`), `npm run check:metrics`, responsive/mobile layout guards (`tests/test_frontend_mobile_layout.py`), explicit mobile viewport, overflow-safe metric cards; `npm run typecheck`, `npm run build`, `.venv/bin/pytest -q` all pass (63 passed).
- Ongoing Beam contributor answer generation (separate background worker pool) preserved; 51,586 answers at audit time.
- Phase 2.1: added `Answer.verification_status` (default `ai_generated_unverified`) and nullable `Answer.verified_at`; pure structural checker `backend/app/services/answer_verification.py::evaluate_answer` (empty/placeholder, too-short-for-marks, unbalanced code/math delimiters, low topic-word overlap; never claims `human_verified` or technical correctness); exposed both fields in question/answer serialization; `PATCH /api/admin/answers/{id}` now allows admin to set `human_verified` (sets `verified_at`, invalidates on content edit) with detailed `AdminAuditLog`.
- Phase 2.4: added nullable `ErrorReport.category`; `POST /api/error-reports` validates against the 7 allowed categories while keeping `description` required, and `GET /api/admin/error-reports` includes and filters by `category`.
- Reversible idempotent migration `database/migrations/0002_answer_verification_status.py` (verified upgrade/downgrade on an isolated test DB only; not applied to production).

## In Progress
- Phase 1.8: live browser E2E verification deferred to Phase 6.2 (no headless browser installed in this environment).

## Pending
- Phase 2.2–2.3 and Phase 3–6 (see IMPLEMENTATION_PLAN.md); include `category` selector in admin review UI when Phase 5 UI is built.

## Blocked
- Docker socket permission denied for `docker exec` DB dump; `pg_dump` binary not on PATH. Alternative safe DB backup method still needed before risky DB writes.
- Backend Beam answer workers are concurrently writing `answers`; avoid overlapping schema writes until coordinated.
