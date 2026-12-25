# KTU Vault — Test Report

Updated: 2026-12-25 11:30 UTC

## Baseline (before implementation)
- Audit method: source inspection + read-only PostgreSQL queries + PDF text extraction.
- Existing test files: `tests/test_api.py`, `tests/test_question_parser.py` (pytest).
- Reproduced defects:
  - CST402 May 2024 regular (`paper 1960`): DB Part A numbers `7..16`, duplicate Part B numbers, Part B marks `None`; source PDF has Part A 1–10 and Part B 11–19.
  - CST402 Sept 2026 supplementary (`paper 19`): image-only PDF; DB merged independent questions into 8 rows with duplicate `16` and `marks=None`.
  - Metrics: `me.subject_progress` = 92 unique for CST402 vs `study.subject_analysis` = 42 distinct clusters vs dashboard progress 0/0.
  - Metadata: `paper 800` (`ECT312`) has `exam_year=1202`, `exam_month='Decembe'`.
  - 2,548/3,357 papers have duplicate `(section, question_number)` pairs.

## Phase 1.1 + 1.7 test results
- Command: `.venv/bin/pytest -q tests/test_metrics.py` → 4 passed.
- Command: `.venv/bin/pytest -q` → 28 passed.
- `tests/test_metrics.py` covers: 0/0 divide-by-zero, repeated questions not inflating unique concepts, user progress/completion, user-specific counts, CST402 consistency (unique_concepts == semantic_clusters == 42) when DB available.
- Reversible migration verified: upgrade/downgrade/upgrade on isolated test DB succeeded.
