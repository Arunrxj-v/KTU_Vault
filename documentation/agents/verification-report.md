# Verification Report - KTU SupplyPrep answer corpus

Independent read-only audit. No answers or database rows were modified.
Method: PostgreSQL via `SessionLocal` (read-only SELECTs), batch files under
`data/generated-answers/`, `scripts/load_authored_answers.validate` for
length/marks checks, seeded random sample (`random.seed(20261218)`) for the
manual answer review.

## 1. Totals

| Entity | Count |
|---|---|
| Questions | **27,217** |
| Answers (rows in `answers`) | **3,121** |
| Answer versions | 8 |
| Predicted questions | 921 |
| Predicted questions linked to an answer | 496 |

Coverage: **3,121 / 27,217 = 11.5%** of questions have an answer.
Per scheme: 2016 - 2,589/16,506 (15.7%); 2019 - 524/10,518 (5.0%);
2024 - 8/193 (4.1%). Answers cover 184 of 721 subjects.

## 2. Unanswered questions

**Exact count: 24,096 of 27,217 (88.5%).**

By scheme: 2016 - 13,917; 2019 - 9,994; 2024 - 185.

By branch (a question belongs to every branch its subject is mapped to, so
these overlap and do not add up): ME 5,079/5,527; ECE 4,942/5,326;
CSE 4,682/6,412; CE 4,618/4,986; EEE 4,598/5,434; MTR 3,511/3,769;
AID 1,796/1,862; RA 1,332/1,339; CSEC 647/712.

Top 10 subjects by unanswered count, with a readability call
(sample of all 24,096: 22,678 OK, 773 fragment, 519 very short, 126 garbage):

| # | Subject | Unanswered | Verdict |
|---|---|---|---|
| 1 | MAT256 Probability And Statistical Modelling | 145/146 | **Partly unanswerable** - ~20% of rows are OCR garbage (`'31'`, `'75'`, `'Page S¥of'`, `'.¥i%¥rsRIRERIng'`, `'yy-^\_jr-,.'`), plus fragments; answer only clean rows |
| 2 | CS472 Principles Of Information Security | 143/143 | Answerable - median 52 chars, no garbage, readable text |
| 3 | ME206 Fluid Machinery(Me) | 140/142 | Answerable - median 127 chars; some split continuation lines |
| 4 | CS407 Distributed Computing | 137/142 | Answerable - median 72 chars, 1 garbage row |
| 5 | CS206 Object Oriented Design And Programming(Cs) | 135/139 | Answerable - median 77 chars, 1 garbage row |
| 6 | MA202 Probability Distributions | 133/133 | Answerable - median 108 chars, 2 garbage rows, 5 texts refer to missing figures |
| 7 | ME200 Fluid Mechanics And Machinery | 133/134 | Answerable - median 105 chars |
| 8 | CS401 Computer Graphics | 132/135 | Answerable - median 72 chars |
| 9 | EST200 Design & Engineering | 129/129 | Answerable - median 89 chars |
| 10 | CS409 Cryptography And Network Security | 128/128 | Answerable - median 63 chars, 2 garbage rows |

Systemic note: `has_figure` is false for every question and `question_figures`
is empty, while 344 unanswered question texts explicitly refer to a
figure/table/diagram that is not stored - those rows are effectively
unanswerable without the figure.

## 3. Answer quality (empty / placeholder / too short / numerical steps)

**Empty:** 0 (in the DB and in all 2,927 batch entries).

**Literal placeholder text:** 0. However 346 answers are meta-notes ("question
text lost/unreadable, not answered") rather than answers; 265 answers are
attached to questions whose entire stored text is `"Marks"`/`"Marks ."`, and
307 to questions shorter than 20 characters. Effective substantive answers:
**at most 2,775** of 3,121.

**Too short for marks** (`validate` from `scripts/load_authored_answers`):
- Stored answers: 0 fail against their stored marks (minimum is 31 words, and the loader enforced the threshold). This is vacuous for the 1,576 answers whose question has `marks = NULL`.
- Against marks inferred from question text for those NULL-marks answers (549 have an inferable mark): **12 fail**, e.g. answers 994, 1027, 965, 1392, 1394, 1273, 1307, 1379, 1432, 1434.
- Batch files: **73 entries fail** - 71 `too_brief_for_marks`, 1 `too_short` (q4722), 1 `unbalanced_math_delimiters` (q3720). 8 of these questions have no answer in the DB at all (e.g. q3716, q1902, q1777, q14012, q191, q516, q524, q347).

**Missing numerical steps:** of 63 answers to `numerical` questions,
**16 explicitly say the calculation cannot be completed** because the
figure/table/values were lost in OCR, and only **19** contain an explicit
result marker. Sampled examples: a1392 (entropy - formulas only, no values),
a1044 (recurrence - parameterised because `a_2` missing), a403 (Prim - graph
missing, illustrates with invented weights), a410 (circuit matrix - assumed K4
edges). a1579 (rectifier) and a2497 (disk scheduling) were checked and are
numerically correct.

## 4. Duplicate answers on different questions

**Materially different question texts sharing the same `content_md`: 0.**

29 content groups contain 314 answers. Every pair in every group has
identical normalised question text (minimum similarity 1.0), so reuse is
legitimate. Largest groups (105, 65, 28, 26, 18 answers) are all the
`"Marks"`-only question rows, whose shared content is an honest
"unreadable, not answered" note - see section 3.

## 5. Marks metadata mismatches

The `answers` table has no marks column, so there is no per-answer marks
field to compare. The closest checks:

- **1,576 / 3,121 answers (50.5%)** are on questions with `marks = NULL` - the depth cannot be verified.
- **Predicted questions: 449 of 496** linked answers have `predicted_questions.marks` different from the source question's marks (e.g. predicted 3 vs source 7, predicted 7 vs source 6); 241 have a NULL source mark.
- 1,452 of 1,579 papers have `max_marks` different from the sum of their question marks (largely OCR-split/NULL marks, but it shows marks are unreliable).
- 132 questions carry implausible marks (> 30, e.g. 70, 75, 90); 3 of them are answered.

## 6. Predicted questions with no linked answer

**425 of 921 (46%).**

Reason breakdown: all 425 have `related_question_ids`, those questions exist,
but **none of them has an answer** ("source concept has no answer"). No case
was found where a related question is answered but the link is missing.
16 related ids are dangling (question id no longer exists). Top subjects:
CST401 66, CST304 63, CST413 57, CST205 57, CST201 51, CST204 42, CST306 36,
CST302 35.

## 7. Random sample of 20 stored answers

Seeded sample; each answer compared with its question text.

| # | Answer / question | Subject | Class | Justification |
|---|---|---|---|---|
| 1 | a935 / q7485 | HS200 | OK | Covers EMV, expected utility, decision trees, risk measures, diversification, maximin under risk/uncertainty. |
| 2 | a167 / q39 | CST301 | OK | Correct CNF steps (epsilon removal, unit productions) matching the grammar. |
| 3 | a1308 / q12798 | EC401 | **Suspicious** | Question gives no probability data; answer silently assumes 0.4, 0.19, 0.16, 0.15, 0.1 and reports efficiency - input was lost, result unverifiable. |
| 4 | a768 / q4589 | HS200 | OK | TFC/TVC comparison table plus cost-curve sketch. |
| 5 | a1094 / q4813 | CS208 | OK | Merged OCR row; answers readable ER/relational-algebra parts and explicitly marks the garbled division query unreadable. |
| 6 | a66 / q171 | CST305 | OK | Covers SIC vs SIC/XE multiprogramming, USE/CSECT directives and the absolute loader algorithm. |
| 7 | a1046 / q4862 | CS201 | OK | Correct submonoid proof (identity, closure using commutativity). |
| 8 | a1257 / q9203 | CS404 | **Suspicious** | Question is only "Give an example."; answer guesses a structured/semi/unstructured context and an alternate weak-entity reading - cannot be verified. |
| 9 | a834 / q14734 | HS200 | OK | Addresses all five sub-parts (economics role, PPC, marginal utility, demand factors, equilibrium price) with diagrams. |
| 10 | a2958 / q9999 | EE203 | OK | Derives non-inverting gain and explains crystal oscillator with Barkhausen criterion. |
| 11 | a1685 / q15794 | CS404 | OK | On-topic purpose and tools of reverse engineering in embedded products. |
| 12 | a320 / q767 | CST402 | OK | Clear whole-file serving vs whole-file caching comparison. |
| 13 | a630 / q4231 | CS205 | OK | Correct singly vs doubly linked list comparison. |
| 14 | a2943 / q7629 | EE203 | OK | Correct inverting amplifier derivation (virtual ground, KCL, -Rf/R1). |
| 15 | a1409 / q10112 | EC401 | OK | Block vs convolutional code comparison table is accurate. |
| 16 | a3029 / q8464 | CS402 | **Suspicious** | Question fragment "Give examples for each."; answer assumes a data-cube terms/dimensions context without acknowledging the guess. |
| 17 | a2061 / q2752 | CE206 | OK | Correct backwater vs drawdown curve explanation. |
| 18 | a1579 / q11542 | EE305 | OK | Arithmetic checked: alpha = 60 deg, Vrms = 215.3 V, half-wave = 81.0 V. |
| 19 | a154 / q99 | CST301 | OK | DFA state table and diagram are correct for strings ending in 'abb'. |
| 20 | a431 / q336 | CST206 | OK | FCFS 410, SSTF 262 and SCAN 280 cylinders all recomputed correctly. |

Result: **17 OK, 3 suspicious, 0 wrong.** The suspicious ones stem from
garbled/missing question text, not wrong mathematics.

## 8. Verdict and issues

**FAIL.** The stored answers that were checked are largely correct and there
is no evidence of fabricated duplicate reuse, but the corpus is far from
complete and its metadata is unreliable.

Issue list (8):
1. Coverage: 24,096/27,217 questions unanswered (11.5% answered; 2024 scheme 8/193).
2. Non-answers counted as answers: 346 meta-notes, 265 on `"Marks"`-only questions, 307 on <20-char questions.
3. Marks metadata: 1,576/3,121 answers on NULL-marks questions; 12 too brief once marks are inferred; 132 questions with implausible marks.
4. Corrupt question text: 126 garbage + 519 very short + 773 fragment rows (MAT256 worst at ~20-25% unreadable), and no stored figures for 344 figure-referencing questions.
5. Numerical completeness: 16/63 numerical answers explicitly incomplete; only 19 with a result marker.
6. Predicted-question metadata: 449/496 linked marks mismatches, 425/921 unlinked, 16 dangling related ids.
7. Batch-file hygiene: 42 stale question ids, 60 duplicate question ids, 73 entries failing `validate()`, 8 without a DB answer.
8. Paper marks inconsistency: 1,452/1,579 papers where question marks do not sum to `max_marks`.

Top 5 concrete fixes:
1. Continue authoring for the readable top subjects (CS472, ME206, CS407, CS206, MA202, ME200, CS401, EST200, CS409) and clean MAT256 OCR first.
2. Backfill question marks (and fix implausible ones) before judging answer depth.
3. Flag `"Marks"`-only / <20-char questions as unanswerable and stop counting meta-notes as answered.
4. Fix predicted-question marks and answer links (or drop them) and prune dangling related ids.
5. Reject batch entries with stale/duplicate question ids; rebuild figure/table data for the 344 figure-referencing and 16 incomplete numerical questions.

VERDICT: FAIL (8 issues)
