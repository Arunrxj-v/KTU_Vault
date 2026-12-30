# Snippet defect fixes applied — 2026-12-30

Source report: audit/snippet_gpu_report.json  
Applied: 2026-12-30T09:08:13.786521+00:00  
Questions targeted: **9037**  
Snippet figures hidden: **9028**  
Questions with no snippet figure: **9**  

## Rule
Hidden (`kind=page_fallback`, `verification_status=fallback_needs_manual_crop`) when the GPU audit reported any of:
- POSSIBLE_MULTIPLE_QUESTIONS_IN_IMAGE
- ANOTHER_QUESTION_TEXT_IN_SNIPPET
- EXAM_HEADER_IN_IMAGE
- PAGE_FOOTER_IN_IMAGE
- HEADER_FOOTER_IN_OCR

These snippets no longer render; the page falls back to the question text. Original figure rows keep their file paths and the change is reversible via audit/snippet_fix_backup_20261230.json.

Remaining audit flags not auto-hidden: POSSIBLE_QUESTION_NUMBER_MISMATCH, IMAGE_OCR_TEXT_MISMATCH, SHORT_OR_FRAGMENTED_OCR, cosmetic crop-edge/margin flags; those are mostly OCR/signal candidates and need review before hiding.
