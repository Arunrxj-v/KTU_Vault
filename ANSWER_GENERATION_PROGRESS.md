# Answer Generation Progress

Updated: 2026-12-18 07:20 UTC

Answers are authored during content preparation and stored permanently in
PostgreSQL. The running application never calls an AI model: "See Answer"
only reveals stored content.

## Overall

| Metric | Value |
|---|---|
| Total eligible questions | 776 |
| Questions with stored answers | 366 |
| Answer coverage | **47.2%** |
| Answers requiring review | 0 |
| Human-reviewed answers | 0 |
| Remaining unanswered | 410 |
| Predicted questions answered | 414 / 921 (45.0%) |
| Open review jobs | 61 |

## Scheme coverage

| Scheme | Answered | Eligible | Coverage |
|---|---|---|---|
| 2019 | 371 | 776 | 47.8% |

## Branch coverage

| Branch | Answered | Eligible | Coverage |
|---|---|---|---|
| Computer Science and Engineering | 371 | 776 | 47.8% |

## Subject coverage

| Subject | Answered | Eligible | Coverage |
|---|---|---|---|
| CST201 Data Structures | 0 | 45 | 0.0% |
| CST202 Computerorganis Ation And Architecture | 71 | 71 | 100.0% |
| CST203 Logic System Design | 0 | 3 | 0.0% |
| CST204 Database Management Systems | 0 | 58 | 0.0% |
| CST205 Objectoriented Programming Using Java | 0 | 32 | 0.0% |
| CST206 Operating Systems | 0 | 67 | 0.0% |
| CST301 Formal Languages And Automata Theory | 42 | 40 | 105.0% |
| CST302 Compiler Design | 0 | 33 | 0.0% |
| CST303 Computer Networks | 57 | 57 | 100.0% |
| CST304 Computer Graphics And Image Processing | 0 | 48 | 0.0% |
| CST305 System Software | 11 | 11 | 100.0% |
| CST306 Algorithm Analysis And Design | 0 | 30 | 0.0% |
| CST307 Microprocessors And Microcontrollers | 34 | 51 | 66.7% |
| CST309 M A N A G E M E N T O F Software Systems | 31 | 30 | 103.3% |
| CST401 Artificial Intelligence | 0 | 52 | 0.0% |
| CST402 Distributed Computing | 67 | 65 | 103.1% |
| CST413 Machine Learning | 0 | 24 | 0.0% |
| MAT206 Graph Theory | 58 | 59 | 98.3% |

## Paper coverage

| Paper | Answered | Eligible | Coverage |
|---|---|---|---|
| CST201 · December 2023 (Supplementary) | 0 | 2 | 0.0% |
| CST201 · December 2025 (Supplementary) | 0 | 12 | 0.0% |
| CST201 · June 2026 (Supplementary) | 0 | 13 | 0.0% |
| CST201 · May 2025 (Supplementary) | 0 | 18 | 0.0% |
| CST202 · January 2024 (Supplementary) | 24 | 24 | 100.0% |
| CST202 · January 2026 (Supplementary) | 20 | 20 | 100.0% |
| CST202 · June 2023 (Supplementary) | 21 | 21 | 100.0% |
| CST202 · May 2026 (Supplementary) | 6 | 6 | 100.0% |
| CST203 · June 2026 (Supplementary) | 0 | 3 | 0.0% |
| CST204 · December 2025 (Supplementary) | 0 | 9 | 0.0% |
| CST204 · January 2024 (Supplementary) | 0 | 21 | 0.0% |
| CST204 · June 2023 (Supplementary) | 0 | 26 | 0.0% |
| CST204 · May 2026 (Supplementary) | 0 | 2 | 0.0% |
| CST205 · December 2023 (Supplementary) | 0 | 5 | 0.0% |
| CST205 · December 2025 (Supplementary) | 0 | 23 | 0.0% |
| CST205 · June 2026 (Supplementary) | 0 | 4 | 0.0% |
| CST206 · January 2024 (Supplementary) | 0 | 24 | 0.0% |
| CST206 · January 2026 (Supplementary) | 0 | 22 | 0.0% |
| CST206 · June 2023 (Supplementary) | 0 | 21 | 0.0% |
| CST301 · June 2024 (Supplementary) | 8 | 8 | 100.0% |
| CST301 · June 2026 (Supplementary) | 12 | 10 | 120.0% |
| CST301 · May 2025 (Supplementary) | 22 | 22 | 100.0% |
| CST302 · January 2024 (Supplementary) | 0 | 9 | 0.0% |
| CST302 · May 2023 (Supplementary) | 0 | 24 | 0.0% |
| CST303 · June 2024 (Supplementary) | 9 | 9 | 100.0% |
| CST303 · June 2026 (Supplementary) | 18 | 18 | 100.0% |
| CST303 · May 2025 (Supplementary) | 30 | 30 | 100.0% |
| CST304 · December 2025 (Supplementary) | 0 | 21 | 0.0% |
| CST304 · January 2024 (Supplementary) | 0 | 9 | 0.0% |
| CST304 · May 2023 (Supplementary) | 0 | 18 | 0.0% |
| CST305 · June 2024 (Supplementary) | 2 | 2 | 100.0% |
| CST305 · June 2026 (Supplementary) | 9 | 9 | 100.0% |
| CST306 · December 2025 (Supplementary) | 0 | 2 | 0.0% |
| CST306 · January 2024 (Supplementary) | 0 | 10 | 0.0% |
| CST306 · May 2023 (Supplementary) | 0 | 18 | 0.0% |
| CST307 · June 2024 (Supplementary) | 4 | 11 | 36.4% |
| CST307 · June 2026 (Supplementary) | 4 | 10 | 40.0% |
| CST307 · May 2025 (Supplementary) | 26 | 30 | 86.7% |
| CST309 · June 2024 (Supplementary) | 8 | 8 | 100.0% |
| CST309 · June 2026 (Supplementary) | 23 | 22 | 104.5% |
| CST401 · May 2023 (Supplementary) | 0 | 22 | 0.0% |
| CST401 · May 2024 (Supplementary) | 0 | 17 | 0.0% |
| CST401 · May 2026 (Supplementary) | 0 | 13 | 0.0% |
| CST402 · August 2024 (Supplementary) | 18 | 17 | 105.9% |
| CST402 · October 2023 (Supplementary) | 12 | 12 | 100.0% |
| CST402 · September 2025 (Supplementary) | 29 | 28 | 103.6% |
| CST402 · September 2026 (Supplementary) | 8 | 8 | 100.0% |
| CST413 · May 2023 (Supplementary) | 0 | 23 | 0.0% |
| CST413 · May 2024 (Supplementary) | 0 | 1 | 0.0% |
| MAT206 · January 2024 (Supplementary) | 18 | 18 | 100.0% |
| MAT206 · June 2023 (Supplementary) | 15 | 15 | 100.0% |
| MAT206 · May 2026 (Supplementary) | 25 | 26 | 96.2% |

## Checkpoint

- Last processed batch: mat206-0007
- Last batch file: batch-mat206-0007.json
- Updated at: 2026-12-18T07:20:55.534965+00:00
- Generator: SubQ Savant 1.4 (OpenCode)

## Notes

- Only schemes/branches with verified curriculum and papers can be answered;
  2016 and 2024 scheme papers are not yet in the dataset.
- Answers are AI-assisted model answers, not official KTU answer keys.
- Coverage is never rounded up: unanswered questions keep the percentage below 100.
