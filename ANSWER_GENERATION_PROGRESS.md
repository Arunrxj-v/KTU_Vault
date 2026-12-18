# Answer Generation Progress

Updated: 2026-12-18 06:03 UTC

Answers are authored during content preparation and stored permanently in
PostgreSQL. The running application never calls an AI model: "See Answer"
only reveals stored content.

## Overall

| Metric | Value |
|---|---|
| Total eligible questions | 180 |
| Questions with stored answers | 107 |
| Answer coverage | **59.4%** |
| Answers requiring review | 4 |
| Human-reviewed answers | 0 |
| Remaining unanswered | 73 |
| Predicted questions answered | 175 / 330 (53.0%) |
| Open review jobs | 18 |

## Scheme coverage

| Scheme | Answered | Eligible | Coverage |
|---|---|---|---|
| 2019 | 108 | 180 | 60.0% |

## Branch coverage

| Branch | Answered | Eligible | Coverage |
|---|---|---|---|
| Computer Science and Engineering | 108 | 180 | 60.0% |

## Subject coverage

| Subject | Answered | Eligible | Coverage |
|---|---|---|---|
| CST301 Formal Languages And Automata Theory | 6 | 40 | 15.0% |
| CST303 Computer Networks | 57 | 57 | 100.0% |
| CST305 System Software | 11 | 11 | 100.0% |
| CST307 Microprocessors And Microcontrollers | 4 | 42 | 9.5% |
| CST309 M A N A G E M E N T O F Software Systems | 30 | 30 | 100.0% |

## Paper coverage

| Paper | Answered | Eligible | Coverage |
|---|---|---|---|
| CST301 · June 2024 (Supplementary) | 6 | 8 | 75.0% |
| CST301 · June 2026 (Supplementary) | 0 | 10 | 0.0% |
| CST301 · May 2025 (Supplementary) | 0 | 22 | 0.0% |
| CST303 · June 2024 (Supplementary) | 9 | 9 | 100.0% |
| CST303 · June 2026 (Supplementary) | 18 | 18 | 100.0% |
| CST303 · May 2025 (Supplementary) | 30 | 30 | 100.0% |
| CST305 · June 2024 (Supplementary) | 2 | 2 | 100.0% |
| CST305 · June 2026 (Supplementary) | 9 | 9 | 100.0% |
| CST307 · June 2024 (Supplementary) | 0 | 7 | 0.0% |
| CST307 · June 2026 (Supplementary) | 1 | 8 | 12.5% |
| CST307 · May 2025 (Supplementary) | 3 | 27 | 11.1% |
| CST309 · June 2024 (Supplementary) | 8 | 8 | 100.0% |
| CST309 · June 2026 (Supplementary) | 22 | 22 | 100.0% |

## Checkpoint

- Last processed batch: 11
- Last batch file: batch-0011.json
- Updated at: 2026-12-18T06:03:09.394608+00:00
- Generator: SubQ Savant 1.4 (OpenCode)

## Notes

- Only schemes/branches with verified curriculum and papers can be answered;
  2016 and 2024 scheme papers are not yet in the dataset.
- Answers are AI-assisted model answers, not official KTU answer keys.
- Coverage is never rounded up: unanswered questions keep the percentage below 100.
