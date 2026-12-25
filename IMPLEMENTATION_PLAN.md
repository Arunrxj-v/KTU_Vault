# KTU Vault — Implementation Plan

Priority order: Phase 1 (academic data correctness) → Phase 2 (answer reliability) → Phase 3–5 (resource quality, UX, admin monitor) → Phase 6 (tests & E2E verification).

## Phase 1 — Critical academic data fixes
| Task | Acceptance criteria | Status |
|---|---|---|
| 1.1 Reversible schema fields for extraction provenance | Question gets nullable `bbox`, `ocr_confidence`, `marks_source`, `extraction_version`; migration has downgrade; no data loss | DONE (`9d0a4b4`) |
| 1.2 Unified layout-aware question parser | Printed number markers + left-margin geometry + part/module headings; uncertain rows -> ContentReviewJob; no silent invention | DONE (layout-v1) |
| 1.3 CST402 May 2024 (`1960`) regression repair | Part A numbered 1–10, Part B 11–20, marks extracted, original PDF/snippets preserved; pytest fixture passes | DONE |
| 1.4 CST402 Sept 2026 (`19`) regression repair | Image-only PDF rows separated by actual printed numbers/marks; no merged multi-question cards; pytest fixture passes | DONE |
| 1.5 Marks extraction + validation | `marks_source` = extracted/inferred/verified; conflicts to review queue; scheme-aware totals | DONE (reusable pure validators in `ingestion/marks_validation.py`; no live DB writes) |
| 1.6 Metadata normalization | `paper 800` year/month corrected or documented in review queue; duplicate/invalid metadata checks in admin review | DONE (`ingestion/metadata_normalization.py`; paper 800 documented as review reason, not guessed) |
| 1.7 Centralized metrics service | Dashboard, subject workspace, `me.subject_progress`, `study.subject_analysis` return consistent definitions; CST402 unique concepts/progress agree; 0/0 impossible | DONE (`9d0a4b4` backend; frontend wired in this phase) |
| 1.8 Phase 1 tests | Unit + integration tests pass; live CST402 pages verified | DONE for unit/integration + read-only live CST402 metrics (`63 passed`); browser E2E deferred to 6.2 |

## Phase 2 — AI answer quality and reliability
| Task | Acceptance criteria | Status |
|---|---|---|
| 2.1 Answer verification stage & statuses | Separate `answer_verifications` or status columns; never labels auto-check as human-verified | DONE (`0002`, pure `answer_verification.evaluate_answer`; admin-only `human_verified`) |
| 2.2 Source-grounded answer workflow & modes | Stored structured Exam Answer / Detailed Explanation / Quick Revision; no 3x LLM calls per page load | PENDING |
| 2.3 Missing-answer admin queue & retry limits | Bounded retries, duplicate-job guard, failure reasons, cost estimate before bulk | PENDING |
| 2.4 Student issue reporting categories | Categories stored in `ErrorReport.category`; admin review UI | DONE (backend schema/API/filter; admin review UI deferred to Phase 5) |

## Phase 3 — Study resource quality
| Task | Acceptance criteria | Status |
|---|---|---|
| 3.1 Video dedup and relevance | Dedup by YouTube ID, module/topic relevance, no unrelated-module repeats | PENDING |
| 3.2 Notes and syllabus availability | Honest coverage indicators, duplicate/broken detection, clear source attribution | PENDING |

## Phase 4 — UI/UX
| Task | Acceptance criteria | Status |
|---|---|---|
| 4.1 Subject workspace tabs | Overview/Syllabus/Notes/Video Classes/PYQs/Progress; PYQs reachable without long scroll | PENDING |
| 4.2 PYQ page improvements | Sticky nav, Part A/B filter, module filter, search, marks badges, modes, video, bookmark, report, PDF | PENDING |
| 4.3 Mobile/performance | No horizontal overflow; responsive tables/equations; pagination/caching of non-personal data | PENDING |

## Phase 5 — Administrative quality monitor
| Task | Acceptance criteria | Status |
|---|---|---|
| 5.1 Protected content quality monitor | `require_admin`; all requested metrics/filters; audit-logged corrections; original image side-by-side | PENDING |

## Phase 6 — Testing and verification
| Task | Acceptance criteria | Status |
|---|---|---|
| 6.1 Test suite extension | Auth, filters, parser, numbering, marks, clustering, progress, bookmarks, revision, admin auth, mobile | PENDING |
| 6.2 E2E browser verification | Regular/supplementary dashboards, catalogue, subject workspace, CST402 May 2024 & Sept 2026, answer rendering, filters, mobile, progress consistency | PENDING |

## Guardrails
- Small phases, verify each, commit meaningful messages, update PROGRESS.md and TEST_REPORT.md.
- No bulk AI regeneration without cost estimate + user approval.
- No destructive DB ops; reversible migrations and backups first.
- OpenCode CLI for implementation; independent review of diffs/tests/app behavior.
