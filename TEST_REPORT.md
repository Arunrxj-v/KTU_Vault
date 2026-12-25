# KTU Vault — Test Report

Updated: 2026-12-25 12:15 UTC

## Baseline (before implementation)
- Audit method: source inspection + read-only PostgreSQL queries + PDF text extraction.
- Reproduced defects:
  - CST402 May 2024 regular (`paper 1960`): DB Part A numbers `7..16`, duplicate Part B numbers, Part B marks `None`; source PDF has Part A 1–10 and Part B 11–19.
  - CST402 Sept 2026 supplementary (`paper 19`): image-only PDF; DB merged independent questions into 8 rows with duplicate `16` and `marks=None`.
  - Metrics: `me.subject_progress` = 92 unique for CST402 vs `study.subject_analysis` = 42 distinct clusters vs dashboard progress 0/0.
  - Metadata: `paper 800` (`ECT312`) has `exam_year=1202`, `exam_month='Decembe'`.
  - 2,548/3,357 papers have duplicate `(section, question_number)` pairs.

## Phase 1.1 + 1.7 (commit `9d0a4b4`)
- Independently reviewed diff: reversible migration, centralized `subject_metrics`, no destructive DB writes.
- `.venv/bin/pytest -q` → **28 passed, 3 warnings** (62.41s).
- Live CST402 metrics: `raw_questions=117`, `semantic_clusters=42`, `unique_concepts=42`, `repeated_concepts=14`, `total_unique=42`, `percentage=0.0` (no divide-by-zero / 0-of-0).
- Reversible migration `database/migrations/0001_question_extraction_provenance.py` verified both upgrade and downgrade on isolated DB by OpenCode; not yet applied to production DB (no risky DB writes without backup).

## Phase 1.2–1.4 (layout parser + regression tests)
- New module `ingestion/layout_question_parser.py` (layout-aware parser, PyMuPDF geometry + OCR fallback, marks extraction, bbox/ocr_confidence/extraction_version/marks_source/needs_review).
- `tests/test_layout_question_parser.py`: 9 passed.
- Verified on CST402 May 2024: Part A 1–10, Part B 11–20, marks present, no duplicate `(section, question_number, subquestion)`.
- Verified on CST402 Sept 2026: Part A 1–10, Part B 12–20, uncertain rows flagged (marks_missing), no duplicate 16 rows.
- `.venv/bin/pytest -q tests/test_layout_question_parser.py` → **9 passed, 2 warnings** (38.18s).
- `.venv/bin/pytest -q` → **37 passed, 3 warnings** (139.37s).

## Phase 1.5 + 1.6 (marks validation + metadata normalization)
- New modules: `ingestion/marks_validation.py`, `ingestion/metadata_normalization.py` (pure functions; no live DB writes, no deletions, no AI regeneration).
- New tests: `tests/test_marks_and_metadata.py` (21 tests; synthetic/isolated + read-only live DB checks).
- Verified live anomalies read-only:
  - `paper 800` (`ECT312`): `exam_year=1202`, `exam_month='Decembe'`; year rejected with `invalid_exam_year` review reason (source URL year hint 2025 recorded as reviewer evidence only, not auto-applied); 'Decembe' → 'December' unambiguous spelling correction.
  - CST402 May 2024 (`paper 1960`): all 14 Part B rows have `marks=None` in production; validator recovers only token-backed `(N)` values or single-unknown subquestion inference, leaving ambiguous rows `None` with `marks_missing` and paper-level `total_marks_incomplete` review reasons.
  - No duplicate `ExaminationPaper` keys; no subject-name spacing artifacts in live DB.
- `.venv/bin/pytest -q tests/test_marks_and_metadata.py` → **21 passed, 2 warnings** (2.87s).
- `.venv/bin/pytest -q` → **58 passed, 3 warnings** (52.97s).

## Pending
- Phase 1.8 remaining checks, Phase 2–6 tests.
