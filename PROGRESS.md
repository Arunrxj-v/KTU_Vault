# KTU Vault — Progress Tracker

Updated: 2026-12-25 11:30 UTC

## Completed
- Safe Git checkpoint committed (`5657790`) and code archive `backups/checkpoints/pre-audit-20261225T102236Z.tar.gz`.
- Full repository + live DB audit written to `PROJECT_AUDIT.md`.
- Prioritized phase plan written to `IMPLEMENTATION_PLAN.md`.
- Phase 1.1: reversible extraction-provenance fields added to `Question` (`bbox`, `ocr_confidence`, `marks_source`, `extraction_version`) with idempotent reversible migration under `database/migrations/`.
- Phase 1.7: centralized `backend/app/services/metrics.py::subject_metrics`; `study.subject_analysis` and `me.subject_progress` consume it; CST402 unique concepts now equals semantic clusters (42).
- Phase 1.2-1.4: added `ingestion/layout_question_parser.py` (layout-aware parser with PyMuPDF geometry + OCR fallback, marks extraction, bbox/ocr_confidence/extraction_version/marks_source/needs_review) and `tests/test_layout_question_parser.py` (9 tests). Existing parsers remain intact. Verified on CST402 May 2024 and Sept 2026 PDFs.
- Ongoing Beam contributor answer generation (separate background worker pool) preserved; 51,586 answers at audit time.

## In Progress
- Phase 1.5–1.6, 1.8: marks validation, metadata normalization, remaining Phase 1 tests.

## Pending
- Phase 2–6 (see IMPLEMENTATION_PLAN.md).

## Blocked
- Docker socket permission denied for `docker exec` DB dump; `pg_dump` binary not on PATH. Alternative safe DB backup method still needed before risky DB writes.
- Backend Beam answer workers are concurrently writing `answers`; avoid overlapping schema writes until coordinated.
