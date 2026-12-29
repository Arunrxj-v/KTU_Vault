# KTU Vault — Autonomous Question Extraction and Repair (persistent mission)

You are continuing an existing project. Work in `/home/arun/projects/KTU_Supply_Assist/KTU-SupplyPrep`.
Your model is `opencode-go/deepseek-v4.1-flash` — do not switch models.

## Non-negotiable outcome
Every available KTU question paper must be re-checked against its source PDF, and every detected extraction defect must be actually repaired in the database and in the stored question snippets. This is a repair task, not an audit. Do not stop at reports, dry runs, plans, or a single batch.

Known concrete examples that must be correct at the end (verify with SQL and by inspecting the PDF):
- CST402, subject_id 68, paper_id 19 (September 2026), route `/subjects/68/papers/19`: Part A must contain 10 individual Q1–Q10 records with their own text/marks; Part B must contain Q11–Q20 with proper a)/b) subquestions (Q11 a/b, 12 a/b, ... 20 a/b), marks 6/8 etc per printed paper, and module assignments I–V. Currently Part A Q1/Q2 are compound merges of many questions and later questions are missing/merged.
- HUT300, subject_id 61, paper_id 2789 (December 2021): no `Marks` or header/junk question; Part A Q1–Q10 and Part B Q11–Q20 (a/b) must match the printed paper, marks and numbering, with nothing shifted (currently there are duplicate/missing numbers and wrong marks).

## Constraints
- Database: PostgreSQL in podman container `ktu-supplyprep-db-1`, user `supplyprep`, database `supplyprep`. Use the project's SQLAlchemy models/`app.db.SessionLocal` or `podman exec ... psql`.
- Source PDFs: `source_documents.file_path` (under `data/raw/...`). PDFs are the primary source of truth. Some are native text, some have noisy OCR text layers, some are image-only (use existing `ingestion/ocr.py` RapidOCR; `audit/generate_question_snippets.py` has a cached OCR page reader).
- Preserve student data: bookmarks, user_question_progress, revision_schedules, answers. Never blindly mark split questions done. Provide reversible migrations and an explicit old→new question id map. Do not delete or modify original PDFs. Take a `pg_dump` backup before any destructive/mass change; prefer per-paper transactions.
- Preserve prior project work: there are uncommitted files (frontend/backend notes fixes, audit video recommendation scripts). Do not revert/delete them. Do not modify unrelated services or Tailscale.
- One refinement to prior local helpers: `audit/fix_thin_snippets.py` carries layout-aware crop fixes (sub-part markers, PART/Module/OR boundaries, baseline anchoring for text-layer bbox inflation). Reuse it for snippet generation where appropriate; don't regress it.
- Do not use any AI model other than `opencode-go/deepseek-v4.1-flash`. No Ollama.

## Engineering requirements
1. Inspect current state first: DB counts, existing extraction code (`ingestion/question_parser.py`, `ingestion/layout_question_parser.py`, `ingestion/paper_loader.py`), existing audit scripts (`audit/repair_question_extraction.py`, `audit/repair_question_numbering.py`, `audit/dry_run_question_extraction.py`, `audit/fix_thin_snippets.py`, `audit/generate_question_snippets.py`), and checkpoints. Do not overwrite prior repair reports/backups.
2. Build a robust, general extraction/repair engine (new module/script in `audit/`, e.g. `audit/repair_extraction_v2.py`) driven by the PDF, not by current DB text:
   - Use printed question numbers in the left margin and their y-coordinates, subquestion a)/b) markers and indentation, marks column tokens like (3)/(6)/(8), PART A/B and Module headings, OR lines, page geometry, line grouping, vertical spacing, continuation across pages, and the original paper's logical structure. Use OCR when no text layer. Do not assume every paper has the same number of questions.
   - Distinguish legitimate multi-line / multipart / multi-page questions from multiple independent questions. Preserve tables, diagrams, code, math; do not truncate content.
   - Detect and repair per paper: compound DB rows, missing rows, blank/junk/header rows, shifted/duplicate numbering, wrong marks, wrong part/module/subquestion, wrong reading order, mismatched snippets.
   - Validate extracted structure (e.g. Part A Q1..10, Part B Q11..20 with subparts as printed; no duplicates; numbers sequential; totals) and reject/queue ambiguous papers for manual review rather than silently corrupting.
3. For every repaired paper, update DB records in a reversible transaction. When splitting a compound row: create new question rows with correct question_number/subquestion/section/marks/module/page/bbox/text and a versioned snippet; record old_id → new_ids in a JSONL mapping; copy bookmarks/progress/revision only to the single logically-correct child or preserve with explicit review flag; never duplicate student completion across unrelated split questions. Reassign answers appropriately: do not share one merged answer across independent questions. If an existing answer covers the whole compound question, either split the answer legitimately where possible or queue for answer regeneration/review.
4. Regenerate snippets for all changed/new questions with tight single-question crops using the corrected boundaries; update `question_figures` (kind='snippet', file_path with fresh `?v=<timestamp>`), and verify the image files open and contain the question. Preserve existing correct snippets for untouched questions.
5. Revalidate dependent content: for each repaired question, check the existing answer's alignment; fix/regenerate missing answers only when there is sufficient evidence in the question; queue invalid associations (answers/videos) for review; never fabricate. Revalidate module assignment. Avoid touching YouTube recommendation engine unless invalid links belong to changed questions; queue those for discovery.
6. Regression tests: add tests under `tests/` for the two known papers and extraction failure classes (compound, blank/header, missing/multiple numbers, marks, multipage, multipart, OR, clipping, diagram/table preservation). Run the relevant test suite; do not weaken tests to pass.
7. Persistence: keep a durable JSON state file per paper in `audit/extraction_repair/state/<paper_id>.json` with statuses (pending|processing|defect_detected|repair_generated|validated|applied|verified|manual_review|failed), defect list, mappings, timestamps. Checkpoint frequently so a restart resumes unfinished papers without duplicating work. Process papers in batches (e.g. 20–50) but continue automatically; never stop at the first batch. Report progress in `audit/extraction_repair/PROGRESS.md` (append-only summary with actual counts queried from DB, not guesses).
8. Only create `audit/extraction_repair/COMPLETE` when a verification script confirms every paper is either verified-clean or explicitly queued in `manual_review`, with counts and example checks. If a hard retry-resistant blocker prevents progress, write `audit/extraction_repair/BLOCKED.md` explaining the exact blocker and evidence.

## First actions required in this run
- Re-verify the OpenCode environment and the DB connection.
- Inspect current paper 19 and 2789 questions (done in prior context; re-check) and the PDFs.
- Implement the extractor engine and repair those two papers end-to-end first (DB + snippets + tests + state), verifying with SQL and image inspection.
- Then run the batch loop on all defect-detected papers, checkpointing, and keep going.

Return concise progress: actual repaired paper/question counts, verification evidence, remaining work, and checkpoint path. Do not claim completion unless COMPLETE exists and is verified.
