# Stage A — Deterministic Validation Summary (KTU Vault Audit)

- **Model / runner:** `opencode-go/hy4-flash` (HY4.1 Flash), `audit/audit_engine.py` + `audit/deterministic_checks.py`
- **Stage:** A (deterministic validation + resumable audit engine)
- **Execution:** `SET TRANSACTION READ ONLY` on `localhost:5433/supplyprep`, local JSON/files read-only.
- **LLM calls:** `0` · **YouTube/network calls:** `0` · **Auto-applied fixes:** `0` · **human_verified labels:** `0`
- **Evidence level for every emitted record:** `insufficient_evidence` (deterministic pre-screen only)

## Exact reconciliation with `audit/INVENTORY.json`

| Entity / record | INVENTORY.json (Stage 0) | Stage A observed | Exact match |
|---|---:|---:|:---:|
| Subjects | 721 | 721 | ✅ |
| Papers | 3,357 | 3,357 | ✅ |
| Questions | 58,355 | 58,355 (question result lines) | ✅ |
| Answers | 52,811 | 52,811 | ✅ |
| Missing answers (`MISSING_ANSWER`) | 5,544 | 5,544 | ✅ |
| Answer result lines (answers + missing) | — | 58,355 (`52,811 + 5,544`) | ✅ |
| Question-video associations | 29,071 | 29,071 (video result lines) | ✅ |
| Unique YouTube IDs in associations | 17,992 | 17,992 | ✅ |
| Missing question images | 330 | 330 | ✅ |
| Missing source PDFs | 0 | 0 | ✅ |
| Questions with OCR warnings | 5,908 | 5,908 | ✅ |

All 12 reconciliation checks in `audit/CHECKPOINT.json` (`reconciliation.all_passed = true`) pass, including per-subject completion for all 721 subjects.

## Outputs

| File | Lines / entries | Description |
|---|---:|---|
| `audit/QUESTION_RESULTS.jsonl` | 58,355 | One status per question, stable `id` (`q:<id>`), `content_hash`, deterministic flags, DB verification status |
| `audit/ANSWER_RESULTS.jsonl` | 58,355 | One status per answer row + explicit `MISSING_ANSWER` per unanswered question |
| `audit/VIDEO_RESULTS.jsonl` | 29,071 | One status per association, canonical video ID, URL validity, duplicate-ID flag, deterministic pre-screen |
| `audit/PROPOSED_FIXES.jsonl` | 103,436 | Concrete suggested actions (severity: 24,269 high / 39,869 medium / 39,298 low); **never auto-applied** |
| `audit/CHECKPOINT.json` | 1 | Stage status `COMPLETED`, counters, batch config, catalog validation, flag counts, reconciliation, 721-subject progress |
| `audit/RESULT_CACHE.jsonl`, `audit/ERRORS.jsonl`, `audit/USAGE_LOG.jsonl` | engine artifacts | Content-hash cache (gitignored), structured errors (0 lines), usage skeleton (0 LLM calls) |

## Question flags (58,355 questions; 51,314 FLAGGED, 7,041 PASS)

| Flag | Count | Deterministic signal |
|---|---:|---|
| `MISSING_MARKS` | 26,827 | `marks` NULL or `<= 0` (26,741 NULL + 86 zero) |
| `UNCERTAIN_MARKS` | 19,837 | `marks_inferred_from_instructions`, `marks_inferred_from_total`, `marks_position_uncertain` in `review_flags` |
| `DUPLICATE_QUESTION_NUMBER` | 10,290 | Repeated `(paper_id, question_number, subquestion, choice_group)` in 3,528 groups |
| `OCR_ARTIFACT` | 8,308 | Union of DB OCR warning signals (5,908) and text-level OCR corruption heuristics |
| `MISSING_ANSWER` | 5,544 | Zero rows in `answers` |
| `MULTI_QUESTION_MERGED` | 2,733 | ≥ 2 distinct `a)`–`d)` subquestion markers in one question text |
| `DUPLICATE_QUESTION_TEXT` | 1,607 | Repeated normalized text (≥ 20 chars) across questions |
| `INCOMPLETE_MATH_EXPRESSION` | 1,448 | Odd `$`, unbalanced LaTeX env/braces/`\left`-`\right`, or trailing operator |
| `MISSING_QUESTION_IMAGE` | 330 | No existing image file in `question_figures` (330 questions with no figure row; 0 missing files among 59,207 figure rows) |
| `INVALID_QUESTION_NUMBER` | 56 | Question number `0` (49) or `00` (7) |
| `INVALID_DB_RELATIONSHIP` | 0 | Broken FK chain from question → paper → subject → scheme or semantic cluster |

OCR warning sources (exactly reproducing the Stage 0 definition, overlapping across questions): `question_review_flags` 4,244 · `ocr_review_jobs` 1,526 · `paper_parser_flags` 413 · `low_ocr_confidence` 0. Additional text-level OCR reasons: `garbled_word` 1,557 · `replacement_or_glyph` 1,147.

## Answer findings (52,811 answer rows + 5,544 `MISSING_ANSWER`)

| Metric | Count |
|---|---:|
| `UNVERIFIABLE` (no deterministic defect; awaits Stage C) | 51,599 |
| `NEEDS_HUMAN_REVIEW` (deterministic defect) | 1,212 |
| `MISSING_ANSWER` | 5,544 |
| DB `verification_status` | `ai_generated_unverified`: 52,811; NULL for 5,544 missing answers |
| `DUPLICATE_ANSWER_TEXT` (normalized content hash groups) | 898 rows in 402 duplicate groups |
| Hash-based dedup groups overall | 52,315 groups (52,315 canonical representatives) |
| `PLACEHOLDER_ANSWER` | 306 |
| `TOO_SHORT_ANSWER` (`< 150` normalized chars) | 10 |
| `EMPTY_ANSWER` | 0 |

## Video findings (29,071 question-video associations)

| Metric | Count |
|---|---:|
| Canonical 11-char YouTube ID extracted | 29,071 / 29,071 |
| `url_valid` (HTTP(S) + YouTube host + 11-char ID) | 29,071 valid, 0 invalid |
| `duplicate_video_id` (same ID mapped to > 1 association) | 15,795 associations covering 4,716 distinct video IDs |
| Deterministic pre-screen `HIGH` | 4,898 |
| Deterministic pre-screen `MEDIUM` | 19,883 |
| Deterministic pre-screen `LOW` | 4,059 |
| Deterministic pre-screen `NONE` (`PRESCREEN_ZERO_OVERLAP`) | 231 |

**Pre-screen method (`lexical_content_word_overlap_v1`):** content-word overlap between the DB question text and *independent* video metadata (`title` + `channel` only), with coverage thresholds (`HIGH` ≥ 4 matches and ≥ 30% coverage; `MEDIUM` ≥ 2 and ≥ 15%; `LOW` ≥ 1; `NONE` 0). The `topic` field in `data/question-topic-videos.json` is a truncated copy of the question text, so it is reported separately as `topic_snippet_matches` and excluded from the score to avoid inflated relevance. All video records carry `status = UNVERIFIABLE` and `evidence_level = insufficient_evidence`; no YouTube metadata or transcript was fetched and no relevance verdict is claimed.

## Catalog / domain scan

| Domain | Exact counts |
|---|---|
| Schemes / branches / semesters / subjects | 3 / 12 / 8 / 721 (all 721 have curriculum mappings; 690 lack a syllabus record) |
| Syllabi / modules / topics / empty modules | 31 / 130 / 0 / 12 |
| Papers with source PDF on disk | 3,357 / 3,357 (0 missing); 2 papers reference a non-`question_paper` source document; 2,976 papers have `parser_flags` |
| Source documents with file on disk | 8,336 / 8,336 (0 missing) |
| Question figure rows with file on disk | 59,207 / 59,207 (0 missing files); 58,025 questions have a figure row, 330 have none |
| `question.has_figure = true` | 29 (semantic diagram flag, distinct from crop availability) |
| Semantic clusters / content review jobs | 675 / 8,009 |
| `data/youtube-classes.json` subjects | 721 |

## Proposed fixes breakdown (`audit/PROPOSED_FIXES.jsonl`, 103,436 records)

- **Question (76,980):** one per flagged question × flag, with concrete actions such as OCR correction, marks verification, merged-question splitting, math repair, re-cropping, and PDF relinking.
- **Video (16,026):** `DUPLICATE_VIDEO_ID` 15,795 + `PRESCREEN_ZERO_OVERLAP` 231 (prioritise in Stage D).
- **Answer (6,758):** `MISSING_ANSWER` 5,544 + `DUPLICATE_ANSWER_TEXT` 898 + `PLACEHOLDER_ANSWER` 306 + `TOO_SHORT_ANSWER` 10.
- **Catalog (3,672):** `PAPER_PARSER_FLAGS` 2,976 + `SUBJECT_NO_SYLLABUS` 690 + `PAPER_NON_Q_SOURCE_DOC` 2 + `SYLLABUS_EMPTY_MODULE` 4 (one concrete fix per syllabus covering all 12 empty modules).

Every record has `auto_applied: false`.

## Resumability and next stages

`audit/audit_engine.py` provides persistent checkpoints (atomic JSON replacement), resumable JSONL streams (completed IDs recovered from existing output), configurable `batch_size` / `concurrency` (default 1,000 / 1), content-hash caching + dedup, bounded retries (default 3) with structured `ERRORS.jsonl` logging, a usage-tracking skeleton (`USAGE_LOG.jsonl`) with a 10% monthly allowance budget guard (`can_call_llm`), and progress reporting / per-subject progress. Re-running `deterministic_checks.py` without `--reset` is idempotent; `--reset` recomputes from the content-hash cache without duplicating records.

Next: pilot (~30 associations) on `opencode-go/hy4-flash` to measure token usage (`audit/USAGE_REPORT.json`), then Stage B (original question verification), Stage C (dedup-first answer verification), and Stage D (unique video metadata cached once into `VIDEO_CACHE.jsonl`, never claiming transcript/chapter verification from metadata alone).
