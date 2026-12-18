# OCR Paper Rebuild Report

Date: 2026-12-18 · Project: KTU SupplyPrep · Archive source: PrepKTU (community archive)

## Scope

The rebuild targeted **258 noisy/unreadable archive papers** discovered from a
1,215-subject PrepKTU inventory. Original PDFs were never modified and no archive
was re-downloaded.

## Before (start of this verification pass)

| Metric | Value |
|---|---|
| Papers targeted | 258 |
| Recovered in earlier passes | 220 |
| Questions recovered earlier | 4,751 |
| Papers with 0 questions | 38 |
| DB papers | 1,645 |
| DB questions | 26,733 |

These counts were reproduced directly from PostgreSQL before any change.

## Root cause found

The 38 "unreadable" papers were not blank. Their PDFs contain **mirrored/upside-down
OCR text layers** (e.g. `Zjo| est2d`, `®InpoIN`): plenty of letter tokens but no
English function words. The pipeline previously skipped OCR because the page
"had text". OCR on the normally rendered page recovers readable questions.

## Parser improvements (generalizable, with tests)

1. **Mirrored-text detection** (`_looks_unusable`): a page whose English-word ratio is
   below 5% is treated as unusable and OCR'd. Test: `test_mirrored_text_layer_detected_as_unusable`.
2. **Tolerant part headings** (`resolve_part`): supports `PART` split from its letter,
   OCR `PART 8` = Part B, and non-standard `Part C/D/E` papers. Test:
   `test_part_heading_variants_resolved`.

Existing fixes retained: question numbers on their own line, marks in parentheses,
merged OCR lines, bare-number question starts, marks-only lines.

## After

| Metric | Value |
|---|---|
| Retried papers | 38 |
| Recovered in this job | 26 (22 + 4 in a second pass) |
| Questions recovered | 484 (458 + 26) |
| Still unreadable | 12 |
| DB papers | **1,671** (+26) |
| DB questions | **27,217** (+484) |

The archive loader reported `loaded_papers: 26, loaded_questions: 484` across the two passes (first pass 22/458, second 4/26) - no duplicate papers were created (identity: subject + exam
year + month + type; documents deduplicated by SHA-256).

## Remaining unreadable (12)

Listed with per-paper flags in
`/home/arun/.local/share/ktu-supplyprep/audit/archive_clean_unreadable.tsv`.
Observed causes from the source text:

- Most of the 12 have no `PART A/B` heading at all in either the native layer or the
  OCR retry (degraded scans or non-standard layout).
- Others use `PART C/D/E` sections or have a heading split from its letter.

Each remains flagged `needs_review`; nothing was invented to fill them.

## Structural spot-check of the 220 earlier-recovered papers

Reproduced from the stored payloads: 133 papers have exactly 10 Part A questions;
Part A counts cluster at 8-11 for most; Part B counts are spread 5-20.
310 structural anomalies were counted (duplicate question numbers across pages,
marks sums far below the paper maximum). These are OCR-level defects, not silent
data loss: the affected papers are stored with `needs_review` status and per-question
review flags. They were **not** auto-rewritten, because renaming or merging would
risk inventing numbering that is not printed on the paper.

## Reproducing the counts

```bash
.venv/bin/python - <<'EOF'
import sys; sys.path[:0]=['.','backend']
from app.db import SessionLocal
from app.models import ExaminationPaper, Question
from sqlalchemy import select, func
with SessionLocal() as db:
    print(db.scalar(select(func.count(ExaminationPaper.id))),
          db.scalar(select(func.count(Question.id))))
EOF
```

## Files

- Audit artifacts: `/home/arun/.local/share/ktu-supplyprep/audit/`
- Clean payloads: `data/processed/archive-clean/`
- Retry script: `scripts/retry_unreadable_papers.py`
- Loader: `load_archive_papers.py` (idempotent)

## Residual loader skips

In the final pass the loader also reported `missing_subject_or_scheme: 8` and
`missing_exam_date: 5` payloads. These are other archive payloads whose header
metadata could not be resolved; they are not counted as recovered and need manual
metadata review.
