# Extraction repair v2 — Resume notes

Last turn (2026-12-28 ~08:55 UTC):

- Implemented PDF-driven engine `audit/extraction_engine_v2.py` + transactional repair driver `audit/repair_extraction_v2.py`.
- Added regression tests `tests/test_extraction_repair_v2.py` (9 tests; 56 relevant tests pass).
- Backup taken: `backups/supplyprep-before-extraction-repair-v2-20261228-080833.dump`.
- Paper 19 (CST402 Sep 2026) and 2789 (HUT300 Dec 2021) repaired + verified:
  - 30 questions each (Part A Q1–Q10, Part B Q11–Q20 a/b), correct marks/modules/OR groups.
  - Fresh tight snippets rendered/verified; answer splits + review queues recorded.
- Also verified/repaired papers 1–10, 14, 24, 26 and some others (35 state files total at checkpoint):
  - state counts: verified=15, manual_review=12, processing=8 (killed between batches; safe to resume).
- `COMPLETE` not created. Remaining ~3322 papers unfinished.
- Killed background workers cleanly; no worker processes running at turn end.

Resume:

```bash
# OCR-needed papers are listed in audit/extraction_repair/ocr_plan.json (491 papers / 976 pages).
# Native-only batch (faster, 8 workers):
.venv/bin/python audit/repair_extraction_v2.py --all --native-only --workers 8 --batch-size 100
# OCR batch after native:
.venv/bin/python audit/repair_extraction_v2.py --all --ocr-only --workers 6 --batch-size 25
# Re-run papers currently manual_review after parser improvements where appropriate:
.venv/bin/python audit/repair_extraction_v2.py --all --force --workers 6 --batch-size 25
# Final verification / COMPLETE only after every paper is verified or explicitly manual_review:
.venv/bin/python audit/repair_extraction_v2.py --verify-all --write-complete
```

Known parser follow-ups for manual_review papers:
- `part_a_number_sequence` / `part_b_number_gap` / `duplicate_keys` on a few older/noisy OCR-layer papers
  (papers 17, 20, etc.): improve OCR digit / subpart boundary recovery; do NOT force-apply invalid extractions.
- `module_order` (e.g. paper 21) and stray OCR header fragments (papers 15/18): check page header / module heading OCR.
- Native-only batch is CPU-heavy because `parse_and_validate` retries digit fallback on invalid native papers; already optimized `_recognize_margin_crop` (1–2 variants).
- Paper 8 had two junk old question rows (107/108) with fragment answers; repair now retires/archives such answers to `retired_answers.jsonl` + review queue and removes the junk rows.

Durable artifacts:
- Per-paper state: `audit/extraction_repair/state/<paper_id>.json`
- ID maps: `audit/extraction_repair/id_mappings.jsonl`
- Answer review queue: `audit/extraction_repair/answer_review_queue.jsonl`
- Video revalidation queue: `audit/extraction_repair/video_revalidation_queue.jsonl`
- Retired answers archive: `audit/extraction_repair/retired_answers.jsonl`
- Per-paper backups: `audit/extraction_repair/backups/paper-<id>-<stamp>.json`
- OCR cache: `audit/extraction_repair/ocr_cache/`
- Progress log: `audit/extraction_repair/PROGRESS.md`
