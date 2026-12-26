# KTU Vault — Token-Efficient Exhaustive Academic Content Audit

Model: `opencode-go/hy4-flash` (HY4.1 Flash) via OpenCode CLI. No fallback to premium models. No Ollama/local models.
Production DB: **read-only during the initial audit**. Proposed corrections go only into `audit/PROPOSED_FIXES.jsonl`.

## Stages
- Stage 0: deterministic inventory (`audit/INVENTORY.json`).
- Stage A: deterministic validation across all records (`audit/QUESTION_RESULTS.jsonl`, `ANSWER_RESULTS.jsonl`, `VIDEO_RESULTS.jsonl`, `PROPOSED_FIXES.jsonl`).
- Pilot: ~30 question-answer-video associations, measure HY4.1 Flash token usage (`audit/USAGE_REPORT.json`), determine safe batch size, stop before scaling if no reliable budget.
- Stage B: original question verification (PDF text/OCR/coordinates first; AI only for ambiguous).
- Stage C: answer verification (dedup by normalized content hash + semantic cluster representative; batch AI only for non-deterministic reasoning).
- Stage D: YouTube validation (fetch unique video metadata once into `VIDEO_CACHE.jsonl`, reuse topic summary; never claim watched when only metadata inspected).

## Statuses
- Answer: CORRECT, MOSTLY_CORRECT, PARTIALLY_CORRECT, INCORRECT, INCOMPLETE, IRRELEVANT, MARKS_MISMATCH, MISSING_ANSWER, UNVERIFIABLE, NEEDS_HUMAN_REVIEW.
- Video: EXCELLENT_MATCH, RELEVANT, PARTIALLY_RELEVANT, WEAK_MATCH, IRRELEVANT, UNAVAILABLE, UNVERIFIABLE, NEEDS_VIDEO.
- Evidence level stored separately (transcript_verified, chapter_verified, metadata_only, insufficient_evidence). Auto checks must never be labeled human_verified.

## Budget guard
Prefer deterministic checks; cache by content hash; bounded batch AI; stop cleanly before exceeding 10% of remaining monthly metered allowance; report projected usage before scaling up.
