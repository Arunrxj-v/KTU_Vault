# KTU Mate — GPU snippet audit summary

Generated: 2026-12-30T08:56:16.727037+00:00  
Scope: all catalog schemes / branches / subjects / papers / snippet images  
Production records and snippet images: **unchanged**

## Coverage
- schemes: **['2016', '2019', '2024']**
- scheme_branch_combinations: **26**
- subjects_enumerated: **721**
- subjects_with_papers: **615**
- papers_with_questions: **3357**
- questions_enumerated: **62459**
- metadata_checked: **62459**
- images_checked: **59617**
- images_ocr_on_gpu_this_run: **54460**
- images_from_gpu_cache: **5157**
- image_errors: **0**
- source_pdfs_checked: **3357**
- complete_inventory: **True**; all_available_assets_processed: **True**

## GPU / performance
- EasyOCR 1.7.2 on NVIDIA GeForce GTX 1050 (4032 MiB), torch 2.4.1+cu121 / CUDA 12.1, compute [6, 1]
- CUDA snippet OCR calls: **54460**; source-page OCR calls: **696**; CUDA OCR wall: **3.95 h**
- CPU fallback: **false**

## Results (raw candidate flags)
- Question-level flags: **131588** across **57710** unique questions
- High-severity flags: **31798** across **23593** questions
- Paper-level issues: **7208**
- Audit errors: **0**; all available assets processed: **True**

### Question-level flags by type
- SOURCE_REVIEW_FLAG: 46137
- INK_TOUCHES_CROP_EDGE: 30309
- MARKS_MISSING: 21831
- POSSIBLE_QUESTION_NUMBER_MISMATCH: 11088
- ANOTHER_QUESTION_TEXT_IN_SNIPPET: 5169
- IMAGE_OCR_TEXT_MISMATCH: 4699
- PAGE_FOOTER_IN_IMAGE: 3582
- MISSING_SNIPPET_REFERENCE: 2842
- POSSIBLE_MULTIPLE_QUESTIONS_IN_IMAGE: 1984
- SHORT_OR_FRAGMENTED_OCR: 1849
- EXCESS_BLANK_MARGIN: 1513
- POSSIBLY_TRUNCATED_SNIPPET: 386
- EXAM_HEADER_IN_IMAGE: 174
- HEADER_FOOTER_IN_OCR: 19
- EMPTY_OCR_TEXT: 5
- BLANK_OR_NEAR_BLANK_IMAGE: 1

### Paper-level issues by type
- DUPLICATE_QUESTION_LABEL: 2623
- QUESTION_NUMBER_GAP: 1897
- POSSIBLE_SOURCE_QUESTION_MISSING: 1616
- IDENTICAL_SNIPPET_BYTES: 1011
- SHARED_SNIPPET_PATH: 53
- OTHER_QUESTION_TEXT_EMBEDDED_IN_OCR: 8

## Prioritized defects
1. **Multi-question snippets**: 1984 `POSSIBLE_MULTIPLE_QUESTIONS_IN_IMAGE` flags across 1984 unique questions and 1131 papers.
2. **Another question text in snippet**: 5169 flags (`ANOTHER_QUESTION_TEXT_IN_SNIPPET`), 4087 unique questions.
3. **OCR text mismatch**: 4699 flags (`IMAGE_OCR_TEXT_MISMATCH`).
4. **Question number mismatch**: 11088 flags (`POSSIBLE_QUESTION_NUMBER_MISMATCH`).
5. **Header/footer in image**: 3582 page-footer + 174 exam-header flags.
6. **Missing snippets**: 2842 metadata-confirmed missing snippet references; 5 empty OCR; 1849 short/fragmented OCR.

## Notes
- `POSSIBLE_MULTIPLE_QUESTIONS_IN_IMAGE` is OCR-based; confirm against the original paper before hiding/re-rendering.
- The benchmark report for paper 2622 is `audit/snippet_benchmark.json`.
- Full structured report: `audit/snippet_gpu_report.json`; coverage: `audit/snippet_gpu_coverage.json`.
