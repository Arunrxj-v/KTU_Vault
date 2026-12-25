# KTU question / answer / snippet QA sweep

Recurring independent audit of every question row, its stored answer and its
original-paper image snippet.

- State: `documentation/agents/qa-sweep-state.json`
- Issue log: `documentation/agents/qa-sweep-issues.md`
- Batch size: 250 questions per run
- Read-only with respect to questions, answers and snippets


## 2026-12-19T14:08:09.345819+00:00 - questions 1-292

- Checked: 250
- New issues: 84
- Flags: {"junk_text": 1, "merged_text": 76, "missing_answer": 4, "missing_file": 0, "no_figure": 0, "page_fallback": 3, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 292

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q1-Q5, paper-1):
- Q1 MATCH - snippet shows "List any six uses of computer networks." (extracted text carries a stray "Marks" prefix).
- Q2 MATCH - Differential Manchester waveform question text matches.
- Q3 MATCH - Hamming code relationship/redundant-bits question text matches.
- Q4 MATCH - HDLC frame structure question text matches.
- Q5 MATCH - Optimality Principle / sink tree question text matches.

## 2026-12-19T14:16:54.477375+00:00 - questions 293-542

- Checked: 250
- New issues: 89
- Flags: {"junk_text": 0, "merged_text": 85, "missing_answer": 2, "missing_file": 0, "no_figure": 0, "page_fallback": 1, "placeholder_answer": 0, "short_answer": 1}
- Cursor: 542

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q293-Q297, paper-21):
- Q293 MULTIPLE - snippet holds two questions ("b) Explain Lamport's mutual exclusion algorithm in detail." and "17 a) Explain about Lamport's Bakery Algorithm.") merged into one row.
- Q294 MATCH - failure-recovery issues question text matches; trailing "OR" is the paper's separator.
- Q295 MATCH - uncoordinated vs coordinated checkpointing question text matches.
- Q296 MATCH - rollback-recovery message types question text matches; "Module V" is a section heading.
- Q297 MATCH - consensus-algorithm assumptions question text matches.

## 2026-12-19T14:47:01.355152+00:00 - questions 543-792

- Checked: 250
- New issues: 95
- Flags: {"junk_text": 6, "merged_text": 76, "missing_answer": 7, "missing_file": 0, "no_figure": 0, "page_fallback": 6, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 792

### Visual review

Visual verdicts (sampled Q543-Q547, paper-39):
- Q543 MATCH - PCA question with data table; the stored question_text flattens the table and drops its numeric values.
- Q544 MATCH - Euclidean/Manhattan distance question matches; snippet also shows the "Module V" heading.
- Q545 MATCH - classifier FPR/TPR question text matches.
- Q546 MATCH - confusion matrix / ROC question matches; trailing "OR" is the paper's separator.
- Q547 MATCH - high-bias/low-variance interpretation question text matches.

## 2026-12-19T15:17:13.220993+00:00 - questions 793-1042

- Checked: 250
- New issues: 53
- Flags: {"junk_text": 7, "merged_text": 31, "missing_answer": 5, "missing_file": 0, "no_figure": 0, "page_fallback": 7, "placeholder_answer": 0, "short_answer": 3}
- Cursor: 1042

### Visual review

Visual verdicts (sampled Q793-Q798):
- Q793 MATCH - snippet shows the full question "b) What are the different access methods of files? How are they implemented?"; remainder of the page is blank (last page of paper).
- Q795 MATCH - "Write any three differences between 8086 and 8088 microprocessors." matches.
- Q796 MATCH - 8086 signals question with i) RESET ii) HOLD iii) LOCK matches.
- Q797 MATCH - snippet shows the full factorial program question ending "stored at location 5000H."; the stored question_text is truncated after "location".
- Q798 MATCH - assembler directives question; snippet lists i) PROC ii) OFFSET iii) DB (stored text repeats "ii)" before DB).

## 2026-12-19T15:47:03.693726+00:00 - questions 1043-1292

- Checked: 250
- New issues: 62
- Flags: {"junk_text": 4, "merged_text": 47, "missing_answer": 2, "missing_file": 0, "no_figure": 0, "page_fallback": 5, "placeholder_answer": 0, "short_answer": 4}
- Cursor: 1292

### Visual review

Visual verdicts (sampled Q1043-Q1047, paper-65):
- Q1043 MULTIPLE - snippet holds two questions ("Define the integrity constraints in the given relation." and "State the assumptions used.") merged into one row.
- Q1044 MATCH - E-R diagram for the relational-database design question is present with its text.
- Q1045 MISMATCH - snippet is a bad crop; only "is round." is visible and the "What is Big Data?" question is not shown.
- Q1046 MISMATCH - snippet shows "17 a) What is Big Data:" (Q1045's question), not the significance-of-Big-Data question.
- Q1047 MISMATCH - snippet shows "b) What is the significance of Big Data in current data management scenarios?" (Q1046's question), not the traditional-data-sources question.

## 2026-12-19T16:17:05.534858+00:00 - questions 1293-1542

- Checked: 250
- New issues: 50
- Flags: {"junk_text": 3, "merged_text": 34, "missing_answer": 3, "missing_file": 0, "no_figure": 0, "page_fallback": 4, "placeholder_answer": 0, "short_answer": 6}
- Cursor: 1542

### Visual review

Visual verdicts (sampled Q1293-Q1297, paper-81/82):
- Q1293 MATCH - cable tensions under concentrated loads question text matches.
- Q1294 MATCH - cable length under uniformly distributed load expression matches (wrapped line).
- Q1295 MATCH - Eddy's Theorem sketch question matches; the stray quotes are OCR artifacts.
- Q1296 MATCH - position of UDL for maximum bending moment question fully present; snippet also shows the PART B heading and top of the next question.
- Q1297 MATCH - embodied carbon short-note question matches.

## 2026-12-19T16:47:05.189742+00:00 - questions 1543-1792

- Checked: 250
- New issues: 63
- Flags: {"junk_text": 5, "merged_text": 36, "missing_answer": 3, "missing_file": 0, "no_figure": 0, "page_fallback": 10, "placeholder_answer": 0, "short_answer": 9}
- Cursor: 1792

### Visual review

Visual verdicts (sampled Q1543-Q1547, paper-100):
- Q1543 MATCH - "Enlist the basic requirements for maintaining a healthy environment." matches.
- Q1544 PARTIAL - snippet shows only the suspended-particulates question; stored text also appends "What is photochemical smog?" from the next row.
- Q1545 PARTIAL - snippet shows the complete photochemical-smog question; stored text keeps only its second sentence ("How it is formed and what are its impacts?").
- Q1546 PARTIAL - snippet shows only the stack-gases question; stored text appends "What is an ecosystem?".
- Q1547 MULTIPLE - stored text merges "What are its components?" (tail of the ecosystem question) with the biogeochemical-cycling question; snippet shows only the latter plus the nitrogen-cycle part missing from the text.

## 2026-12-19T17:17:02.102292+00:00 - questions 1793-2042

- Checked: 250
- New issues: 59
- Flags: {"junk_text": 4, "merged_text": 47, "missing_answer": 1, "missing_file": 0, "no_figure": 0, "page_fallback": 4, "placeholder_answer": 0, "short_answer": 3}
- Cursor: 2042

### Visual review

Visual verdicts (sampled Q1793-Q1797, paper-114/115):
- Q1793 MATCH - snippet shows "b) Explain the concept of biological databases."; remainder is the page footer.
- Q1794 PARTIAL - snippet shows only the first half ("Let X be a discrete random variable with mean 10 and variance 25. Find the positive") cut mid-question; continuation stored as Q1795.
- Q1795 PARTIAL - snippet shows only the continuation ("values of α and β such that Y = αX − β has mean 0 and variance 1.") with no question number; same question split across Q1794/Q1795.
- Q1796 MATCH - "b) Derive the mean and variance of a Poisson Distribution."
- Q1797 MATCH - full question including the piecewise PDF f(x) matches; stored text is OCR-garbled.

## 2026-12-19T17:46:54.956004+00:00 - questions 2043-2292

- Checked: 250
- New issues: 98
- Flags: {"junk_text": 11, "merged_text": 53, "missing_answer": 9, "missing_file": 0, "no_figure": 0, "page_fallback": 15, "placeholder_answer": 0, "short_answer": 10}
- Cursor: 2292

### Visual review

Visual verdicts (sampled Q2043-Q2047, paper-129/130):
- Q2043 MATCH - Gauss quadrature question; snippet shows the full integral 1/(1+x^2) dx from 1 to 2 with n=3 Gauss points and weights, while the stored question_text is OCR-garbled and truncated.
- Q2044 MATCH - sound wave characteristics question text matches.
- Q2045 PARTIAL - snippet shows only b) inverse square law of sound / velocity in different media; stored text also includes "Explain pure tone." and "c) Explain sound intensity and its different units.".
- Q2046 MULTIPLE - snippet merges the tail of the previous question ("c) Explain sound intensity ... How do you relate the different units?") with 2 a) audibility range and b) free-field/reverberant-field graphs.
- Q2047 PARTIAL - snippet shows the Sabine unit line, c) reverberation time and measurement, and 3 a) auditorium acoustic design; the stored text's "b) Discuss Transmission loss." is cut off below the snippet.

## 2026-12-19T18:16:56.420879+00:00 - questions 2293-2542

- Checked: 250
- New issues: 78
- Flags: {"junk_text": 11, "merged_text": 44, "missing_answer": 7, "missing_file": 0, "no_figure": 0, "page_fallback": 13, "placeholder_answer": 0, "short_answer": 3}
- Cursor: 2542

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q2293-Q2297, paper-148/149):
- Q2293 MATCH - full traverse-survey question present; the stored text's "1000m (10)" is the OCR of the 10-mark annotation, not a missing phrase.
- Q2294 MATCH - "b) Explain consecutive co-ordinates and independent co-ordinates." matches; snippet also shows the PART B heading.
- Q2295 MULTIPLE - snippet holds several questions (1 a/b/c and 2 a/b) merged into one row.
- Q2296 MULTIPLE - snippet is the continuation of 2 b) plus 3 a) and the start of 3 b), merged into one row; 3 b) is cut off at the right edge.
- Q2297 MULTIPLE - snippet spans the tail of the previous question, "Find the correct bearings of lines.", and the start of the next.

## 2026-12-19T18:46:57.608031+00:00 - questions 2543-2792

- Checked: 250
- New issues: 89
- Flags: {"junk_text": 7, "merged_text": 64, "missing_answer": 7, "missing_file": 0, "no_figure": 0, "page_fallback": 9, "placeholder_answer": 0, "short_answer": 2}
- Cursor: 2792

### Visual review

Visual verdicts (sampled Q2543-Q2547, paper-165):
- Q2543 MATCH - full CPWD transport-rate question visible; stored question_text is OCR-garbled ("I tonne", "lkm", "Pts.7 .72", "Rs.l44.20l-").
- Q2544 MISMATCH - snippet is a blank white strip; the "cost of conveyance" factors question is not visible.
- Q2545 MATCH - "3 a) Work out the unit rate for the following work. (10)" matches.
- Q2546 MATCH - "Cement Concrete work, mix 1:5:10, using 40 mm broken stone." matches; stored "l:5:10" is an OCR artifact.
- Q2547 MATCH - table header "Sl.No | Material | Quantity | Rate" matches the stored text.

## 2026-12-19T19:16:57.726871+00:00 - questions 2793-3042

- Checked: 250
- New issues: 84
- Flags: {"junk_text": 10, "merged_text": 49, "missing_answer": 9, "missing_file": 0, "no_figure": 0, "page_fallback": 11, "placeholder_answer": 0, "short_answer": 5}
- Cursor: 3042

### Visual review

Visual verdicts (sampled Q2793-Q2797, paper-186):
- Q2793 MULTIPLE - stored question_text merges many separate questions (falling-head permeability, quick sand, direct shear, vane shear, ...) into one row; the snippet shows only "4 a) What are the factors affecting Coefficient of Permeability?".
- Q2794 MATCH - snippet shows "i) Normally consolidated clay" and "ii) Over consolidated clay"; stored text carries the same content OCR-garbled and in reversed order.
- Q2795 MATCH - snippet shows the clean optimum-moisture / maximum-dry-density Proctor question (18%, 1.67 g/cc, Gs 2.7); stored text is the same question heavily OCR-garbled.
- Q2796 PARTIAL - snippet shows only "9 a) What are the assumptions in Terzaghi's one dimensional consolidation theory?"; stored text also prepends "What is meant by control of compaction?".
- Q2797 MATCH - "b) Explain the Swedish circle method for the analysis of slopes for a c-Ø soil." matches; stored text is OCR-garbled.

## 2026-12-19T19:46:56.274320+00:00 - questions 3043-3292

- Checked: 250
- New issues: 88
- Flags: {"junk_text": 16, "merged_text": 53, "missing_answer": 4, "missing_file": 0, "no_figure": 0, "page_fallback": 13, "placeholder_answer": 0, "short_answer": 2}
- Cursor: 3292

### Visual review

Visual verdicts (sampled Q3043-Q3047, paper-207):
- Q3043 MULTIPLE - snippet shows two questions (9 "Write three properties of correlation coefficient." and 10 "Find the linear regression equation for the following data") merged into one row; stored text is OCR-garbled from both.
- Q3044 PARTIAL - snippet is only the x/y data table of question 10; no question text, and the stored text is junk ("yy-^\\_jr-,.").
- Q3045 MATCH - snippet shows the page footer "Page 1 of 4", matching the stored "Page S¥of"; not a question.
- Q3046 MULTIPLE - snippet holds 11 a) (binomial building-code probability) and the start of 11 b) (joint PDF f(x,y)=c(2x+3y)); stored text is a garbled merge of both.
- Q3047 MULTIPLE - snippet holds the tail of 11 b) ("Find (i) the value of c (ii) the marginal...") and 12 a) with its probability mass function table; stored text is a garbled fragment.

## 2026-12-19T20:16:56.409282+00:00 - questions 3293-3542

- Checked: 250
- New issues: 73
- Flags: {"junk_text": 6, "merged_text": 57, "missing_answer": 4, "missing_file": 0, "no_figure": 0, "page_fallback": 6, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 3542

### Visual review

Visual verdicts (sampled Q3293-Q3297, paper-219/220/221):
- Q3293 PARTIAL - snippet starts mid-line ("method used in field to determine workability."), missing "Explain in detail"; the rest shows the merged subquestions c), 3 a), b) from the stored text.
- Q3294 MULTIPLE - snippet contains the target "c) Write short notes on i) air entraining admixtures ii) plasticisers" plus the PART B heading and questions 4-6.
- Q3295 PARTIAL - stored text merges a whole page; snippet shows only 1 a) "Write a letter to the editor..." (the other merged items are not visible).
- Q3296 MATCH - "1 a) Illustrate the situation in which method of sections are preferred over method of joints? (6)" matches; stored "ofjoints" is OCR.
- Q3297 PARTIAL - snippet shows only the first line, cut after "perfect truss"; the b) cantilever-deflection part of the stored text is not visible.

## 2026-12-19T20:46:56.656034+00:00 - questions 3543-3792

- Checked: 250
- New issues: 64
- Flags: {"junk_text": 5, "merged_text": 45, "missing_answer": 5, "missing_file": 0, "no_figure": 0, "page_fallback": 8, "placeholder_answer": 0, "short_answer": 1}
- Cursor: 3792

### Visual review

Visual verdicts (sampled Q3543-Q3547, paper-237):
- Q3543 MATCH - snippet shows "Find the Jacobian of f(x, y) = xᵀy, x, y ∈ Rⁿ." matching the stored text.
- Q3544 PARTIAL - snippet shows the full question "If X is the number turns up when we roll a balanced dice. Find the expected value of g(X) = 3X² + 1."; stored text keeps only the first sentence.
- Q3545 PARTIAL - same snippet as Q3544 (question 7); stored text is only the fragment "Find the expected value".
- Q3546 PARTIAL - snippet shows "Given an experiment such that P(A) = 1/2, P(B) = 1/2, P(A ∩ B) = 1/4."; stored text is cut off at "P(A) =".
- Q3547 MATCH - snippet shows "Compute (i) P(Ā ∩ B̄) (ii) P(Ā ∩ B)", matching the stored text.

## 2026-12-19T21:16:55.266949+00:00 - questions 3793-4042

- Checked: 250
- New issues: 68
- Flags: {"junk_text": 7, "merged_text": 41, "missing_answer": 7, "missing_file": 0, "no_figure": 0, "page_fallback": 8, "placeholder_answer": 1, "short_answer": 4}
- Cursor: 4042

### Visual review

Visual verdicts (sampled Q3793-Q3797, paper-253):
- Q3793 MATCH - snippet shows "b) What are the effects for soil degradation?" plus the centered "Part C" header and the start of the section instructions; stored text matches the question line (plus "Part C").
- Q3794 MATCH - snippet shows "7 a) Explain different sources of surface water pollution. (10)".
- Q3795 MATCH - snippet shows "b) Discuss about various types of water pollutants".
- Q3796 MATCH - snippet shows "c) How does air pollution effects living organism? (5)"; stored text has an OCR typo ("liviry" for "living").
- Q3797 MATCH - snippet shows "8 a) Explain the stages of treatment of waste water. (9)".

## 2026-12-19T21:46:55.065675+00:00 - questions 4043-4292

- Checked: 250
- New issues: 78
- Flags: {"junk_text": 8, "merged_text": 48, "missing_answer": 8, "missing_file": 0, "no_figure": 0, "page_fallback": 10, "placeholder_answer": 0, "short_answer": 4}
- Cursor: 4292

### Visual review

Visual verdicts (sampled Q4043-Q4047, paper-272):
- Q4043 MATCH - stream-diversion irrigation question matches; snippet reads runoff loss "420 m³" where stored text has "470 m3" (OCR), and the trailing "Determine Water" belongs to Q4044.
- Q4044 PARTIAL - snippet shows only "conveyance efficiency and Water application efficiency."; stored text prepends "Determine Water" (from the previous snippet) and appends "What is Consumptive use of water?" (next question).
- Q4045 PARTIAL - snippet shows "c) What is Consumptive use of water? List the methods by which it is determined?"; stored text drops the first half and appends "What is Stream Gauging?" from the next row.
- Q4046 PARTIAL - snippet shows "6 a) What is Stream Gauging? What are the factors to be considered while selecting a"; stored text keeps only the second half and stops mid-question (continues in Q4047).
- Q4047 MATCH - "Stream gauging site?" matches.

## 2026-12-19T22:16:55.948413+00:00 - questions 4293-4542

- Checked: 250
- New issues: 73
- Flags: {"junk_text": 6, "merged_text": 59, "missing_answer": 4, "missing_file": 0, "no_figure": 0, "page_fallback": 3, "placeholder_answer": 0, "short_answer": 1}
- Cursor: 4542

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q4293-Q4297, paper-289):
- Q4293 PARTIAL - thin text strip clipped top and bottom; only the fragment "with respect to constructed Turing Machine.(assume q6 as initial state.)" is visible.
- Q4294 MULTIPLE - strip shows the tail of the previous question ("...what happens during execution if q0 is initial state?") above the target "10 a) Explain the significance of universal Turing machine", which is itself clipped.
- Q4295 PARTIAL - thin strip clipped; "b) Compare and contrast recursive and recursively enumerable languages" is only partly legible, with the a) line cut above it.
- Q4296 PARTIAL - thin strip clipped; "10 a) Prove that union of two recursive languages is recursive" is only partly legible, with the previous line's tail above it.
- Q4297 PARTIAL - thin strip clipped; "b) Explain the significance of halting problem" is only partly legible, with the previous line's tail above it.

## 2026-12-19T22:46:55.247628+00:00 - questions 4543-4792

- Checked: 250
- New issues: 64
- Flags: {"junk_text": 7, "merged_text": 42, "missing_answer": 5, "missing_file": 0, "no_figure": 0, "page_fallback": 10, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 4792

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q4543-Q4547, paper-307/308):
- Q4543 MATCH - 50 kg turbine on four parallel springs question; stored text is OCR-garbled ("x tOs" for "3 x 10^5 N/m", "tlre machire", "Compnrte") but the snippet shows the full question.
- Q4544 MATCH - "A random variable X has the following probability mass function" with its x/f(x) table; stored text flattens the table and carries a stray "Marks" prefix.
- Q4545 MATCH - "Find (i) the value of k (ii) P(0 < X < 5)." matches; stored text is OCR-garbled ("(f )", "(r,)", "S").
- Q4546 PARTIAL - snippet shows the full question ending "Find P(X = 1)."; stored text stops after "respectively." (and "g" is OCR of 8).
- Q4547 PARTIAL - snippet shows the uniform-distribution question ending "P(X > k) = 1/3."; stored text prepends the previous question's tail ("Find P(X - L).") and cuts off before the equation.

## 2026-12-19T23:16:55.897162+00:00 - questions 4793-5042

- Checked: 250
- New issues: 54
- Flags: {"junk_text": 4, "merged_text": 41, "missing_answer": 2, "missing_file": 0, "no_figure": 0, "page_fallback": 6, "placeholder_answer": 0, "short_answer": 1}
- Cursor: 5042

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q4793-Q4797, paper-325):
- Q4793 MISMATCH - snippet shows "2 a) Explain principle of resection with a sketch." plus the 2 b) level field-book table; the stored profile-levelling/contouring text is not present (contouring appears in Q4794).
- Q4794 PARTIAL - snippet shows "b) Explain any two methods of contouring? Illustrate with sketches."; stored text keeps only "Illustrate with sketches."
- Q4795 MATCH - "4 a) Explain methods to calculate area using i) latitude and meridian distance and ii) latitude and double meridian distance." matches.
- Q4796 MATCH - eccentric-station question matches in full; stored text drops the "12" before "m to the west" (snippet: "12 m to the west").
- Q4797 MATCH - "5 a) What are the uses of Mass haul diagram? How do you construct it?" matches.

## 2026-12-19T23:46:56.189396+00:00 - questions 5043-5292

- Checked: 250
- New issues: 46
- Flags: {"junk_text": 2, "merged_text": 42, "missing_answer": 0, "missing_file": 0, "no_figure": 0, "page_fallback": 2, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 5292

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q5043-Q5047, paper-341):
- Q5043 PARTIAL - snippet shows only "3) If the desired confidence level is .90, what will be the upper and lower limits of the confidence interval for the mean number of accidents per intersection per year?"; stored text merges several following questions (drug effectiveness, ozone measurements).
- Q5044 MATCH - retail merchant advertising/sales scatter-diagram question matches.
- Q5045 PARTIAL - snippet shows the regression-line equation, the cost/sales table and "Estimate the weekly sales when costs are $35"; stored text truncates "$35" to "$3" and flattens the table.
- Q5046 PARTIAL - snippet shows the correlation-coefficient / ρ=0 hypothesis test for 6 students; stored text appends the next question ("Observations on the yield of a chemical reaction...").
- Q5047 MATCH - "Does it appear from the plot as if the relationship is linear?" matches (numbered 2 in the paper).

## 2026-12-20T00:16:56.017498+00:00 - questions 5293-5542

- Checked: 250
- New issues: 70
- Flags: {"junk_text": 9, "merged_text": 48, "missing_answer": 4, "missing_file": 0, "no_figure": 0, "page_fallback": 9, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 5542

### Visual review

Visual verdicts (sampled Q5293-Q5297, paper-357):
- Q5293 MATCH - snippet shows "6 a) Explain the modes of failure and stability criteria of gravity dams (8)"; stored "the.rnodes" is OCR noise.
- Q5294 MULTIPLE - snippet holds two questions (6 b) "Differentiate curtain grouting and consolidation grouting" and 7 a) "Explain elementary profile of gravity dams. Obtain an expression for base width of elementary profile for no tension criteria") merged into one row.
- Q5295 MATCH - "b) Enlist the criteria for safe design of earth dams (5)" matches.
- Q5296 MATCH - "8 a) State the limitations of thin cylinder theory for the design of arch dams (5)" matches.
- Q5297 MATCH - "b) Describe Ogee spillway profile and state its discharge equation (5)" matches; snippet also carries the "Page 2 of 2" footer (stored text has it as "Page2ot2").

## 2026-12-20T00:46:57.286016+00:00 - questions 5543-5792

- Checked: 250
- New issues: 98
- Flags: {"junk_text": 9, "merged_text": 63, "missing_answer": 8, "missing_file": 0, "no_figure": 0, "page_fallback": 11, "placeholder_answer": 0, "short_answer": 7}
- Cursor: 5792

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q5543-Q5547, paper-377):
- Q5543 MATCH - snippet shows "Write two subclasses for the 'InputStream' and 'OutputStream' classes in Java and specify its uses."; the stored "(3)" is the marks annotation at the right edge.
- Q5544 PARTIAL - snippet shows only 12 a) "Can a class in Java implement more than one interfaces, if yes what is the syntax used?"; the stored text's b) BaseClass/DerivedClass part is not visible.
- Q5545 MULTIPLE - stored question_text merges many separate questions (method overriding, file program, abstract class, thread synchronization, user-defined exceptions) into one row; the snippet shows only the overriding fragment.
- Q5546 MATCH - snippet shows "Write a Java class which has a method which checks whether a given number if even or not. The method throws 'EvenNumberException' or 'OddNumberException' if the number is even or odd respectively." (leading "'OddNumberException'." is the previous question's tail).
- Q5547 PARTIAL - snippet is a clipped strip showing only "Illustrate the handling of the exception with suitable sequence of"; the stored b) byte-stream-classes part is not visible.

## 2026-12-20T01:16:56.078802+00:00 - questions 5793-6042

- Checked: 250
- New issues: 82
- Flags: {"junk_text": 11, "merged_text": 48, "missing_answer": 4, "missing_file": 0, "no_figure": 0, "page_fallback": 12, "placeholder_answer": 0, "short_answer": 7}
- Cursor: 6042

### Visual review

Visual verdicts (sampled Q5793-Q5797, paper-392):
- Q5793 MATCH - snippet shows the intersection-layout details paragraph plus 2 a) road-enforcement regulations and b) one-way street advantages; stored "\\I/hat" is OCR noise.
- Q5794 PARTIAL - snippet is cut after "intersection of two"; "streets having 2-lane 2-way traffic." is missing.
- Q5795 MULTIPLE - snippet spans the previous question's tail ("streets having 2-lane 2-way traffic."), the points-of-conflict conversion question and 3 a) traffic calming; stored text merges them.
- Q5796 MULTIPLE - snippet is a full page with 1 a/b, 2 a/b, the points-of-conflicts question and 3 a); the stored ITS functional-areas part is not visible.
- Q5797 MULTIPLE - snippet shows "Explain any two of them in detail." plus the PART B heading and 4 a) capacity definitions; stored text is only the fragment.

## 2026-12-20T01:46:55.873273+00:00 - questions 6043-6292

- Checked: 250
- New issues: 56
- Flags: {"junk_text": 3, "merged_text": 44, "missing_answer": 2, "missing_file": 0, "no_figure": 0, "page_fallback": 2, "placeholder_answer": 0, "short_answer": 5}
- Cursor: 6292

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q6043-Q6047, paper-410/411):
- Q6043 MATCH - "b) List the chemical composition, cleavage, hardness, streak of biotite and gypsum." matches; stored text drops the "b)" prefix and the marks annotation.
- Q6044 MATCH - both parts present ("What are the megascopic diagnostic characters of granite?" and "Appraise a. hardness of minerals, b. lineation in rocks"); snippet also shows the question number, marks and the "Module -5" heading.
- Q6045 MATCH - "Discuss the geological factors (any three) to be considered during construction of tunnels." matches; stored "conshuction" is OCR.
- Q6046 PARTIAL - snippet shows only "b) Explain strike, dip and apparent dip."; the stored text's "Discuss joints." part is not visible, and the crop is mostly blank page ("Page 2 of 2").
- Q6047 MATCH - "Distinguish between point source and line source of air pollution" matches; stored "rine"/"poilution" are OCR errors.

## 2026-12-20T02:16:56.053421+00:00 - questions 6293-6542

- Checked: 250
- New issues: 64
- Flags: {"junk_text": 3, "merged_text": 57, "missing_answer": 0, "missing_file": 0, "no_figure": 0, "page_fallback": 3, "placeholder_answer": 1, "short_answer": 0}
- Cursor: 6542

### Visual review

Visual verdicts (sampled Q6293-Q6297, paper-426):
- Q6293 MATCH - snippet shows "What is short circuit evaluation? Give an example." matching the stored text.
- Q6294 MATCH - "Differentiate between enumeration and subrange datatypes." matches.
- Q6295 MATCH - "Differentiate between strongly typed and statically typed language." matches.
- Q6296 MATCH - "What is a subroutine calling sequence?" matches.
- Q6297 MATCH - "What is the principle purpose of generics?" matches.

## 2026-12-20T02:46:56.917541+00:00 - questions 6543-6792

- Checked: 250
- New issues: 53
- Flags: {"junk_text": 4, "merged_text": 45, "missing_answer": 0, "missing_file": 0, "no_figure": 0, "page_fallback": 4, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 6792

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q6543-Q6547, paper-440):
- Q6543 MATCH - snippet shows "15 a) Write a short note on online UPS (5)".
- Q6544 MATCH - snippet shows "b) Explain the operation of SMPS with a block diagram. (5)".
- Q6545 MATCH - snippet shows "c) Draw the functional block diagram of 555 timer IC. (5)"; the crop also carries the "Page 1 of 2" footer and the stored text has OCR noise after the question.
- Q6546 MATCH - snippet shows "16 a) Describe the operation of a monostable multivibrator using 555 timer IC (8)"; stored "Dcccrib\u20ac"/"timcr" are OCR errors.
- Q6547 MATCH - snippet shows "b) Explain various building blocks of PLL (7)".

## 2026-12-20T03:16:55.313635+00:00 - questions 6793-7042

- Checked: 250
- New issues: 65
- Flags: {"junk_text": 6, "merged_text": 47, "missing_answer": 4, "missing_file": 0, "no_figure": 0, "page_fallback": 8, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 7042

### Visual review

Visual verdicts (sampled Q6793-Q6797, paper-454):
- Q6793 PARTIAL - the question line is fully shown but the continuation "surface removal of an image." is clipped at the bottom edge.
- Q6794 MATCH - "Describe the basic concepts of sampling and quantization with a neat sketch." matches (the "(4)" at the right edge is the marks annotation).
- Q6795 MULTIPLE - snippet holds the target question, the PART B heading and 11 a) "Generate the points between the end points of a line viz.(2,2) and (9,6) by using Bresenham's line drawing algorithm".
- Q6796 MATCH - "16 a) Briefly explain the steps involved in clipping a line using Mid point (5) Subdivision algorithm." matches.
- Q6797 MATCH - "b) Explain how polygon meshes are used for 3D modelling. (4)" matches; the stored "PART D" is the heading visible below it.

## 2026-12-20T03:46:56.577456+00:00 - questions 7043-7292

- Checked: 250
- New issues: 51
- Flags: {"junk_text": 3, "merged_text": 40, "missing_answer": 0, "missing_file": 0, "no_figure": 0, "page_fallback": 2, "placeholder_answer": 0, "short_answer": 6}
- Cursor: 7292

### Visual review

Visual verdicts (sampled Q7043-Q7047, paper-471/472):
- Q7043 MATCH - snippet shows "9 a) Explain how lines can be detected using Hough transform. (10)".
- Q7044 MATCH - snippet shows "b) Construct Huffman coding to encode and decode the word \"IMAGE\". (10)"; stored "Huffinan" and the trailing "rt* rttt" are OCR noise.
- Q7045 MATCH - snippet shows "1 Using star delta conversion, calculate the effective resistance between A and B of the following figure. (5)" with the resistor-network diagram.
- Q7046 MATCH - snippet shows "2 State and explain Norton's theorem. (5)".
- Q7047 MATCH - snippet shows "3 Define the terms Q factor and bandwidth with necessary equations. (5)".

## 2026-12-20T04:17:09.283272+00:00 - questions 7293-7542

- Checked: 250
- New issues: 59
- Flags: {"junk_text": 5, "merged_text": 41, "missing_answer": 3, "missing_file": 0, "no_figure": 0, "page_fallback": 8, "placeholder_answer": 0, "short_answer": 2}
- Cursor: 7542

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q7293-Q7297, paper-487/488):
- Q7293 PARTIAL - snippet shows only 14 a) circular loop at x²+y²=16, z=0, 10 A along a_φ, field at (0,0,5); stored text also prepends "Explain displacement current density." (the next question).
- Q7294 MATCH - snippet shows b) electric polarization / dielectric classification, the PART D heading and 15 "Derive wave equations from Maxwell's equations"; stored text is the same, OCR-garbled.
- Q7295 MATCH - uniform plane wave E = 10.4×10⁻⁶ e^{j(2π×10⁹t−βx)} a_y V/m with (i) direction of propagation (ii) wave velocity (iii) phase constant β; stored expression is OCR noise.
- Q7296 PARTIAL - snippet shows only 17 "Derive the transmission line equations for a two wire transmission line supporting transverse electromagnetic waves"; stored text also prepends "What is electromagnetic compatibility?" (16 b).
- Q7297 PARTIAL - snippet is a thin header sliver ("...questions; each question carries 3 marks)"); only the marks line of the stored header text is visible.

## 2026-12-20T04:47:07.459545+00:00 - questions 7543-7792

- Checked: 250
- New issues: 58
- Flags: {"junk_text": 6, "merged_text": 41, "missing_answer": 4, "missing_file": 0, "no_figure": 0, "page_fallback": 6, "placeholder_answer": 0, "short_answer": 1}
- Cursor: 7792

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q7543-Q7547, paper-503):
- Q7543 PARTIAL - snippet shows only "3 a) Discuss axial and transverse modes in laser (5)"; stored text also prepends "Explain its constructional features" and appends "b) Explain working principle of DFB laser with the aid of suitable diagram".
- Q7544 MATCH - snippet shows "4 a) What is the basic principle of white LED (5)".
- Q7545 MATCH - snippet shows "b) Describe the structure and working of InGaN/GaN laser diodes (10)"; stored text is OCR-garbled (InGaTt{/Ga}.{).
- Q7546 MATCH - snippet shows "5 a) Discuss the principle of optical memory (5)".
- Q7547 MATCH - snippet shows "b) Explain the working principle of electro-optic modulators with suitable diagrams (10)".

## 2026-12-20T05:16:58.800976+00:00 - questions 7793-8042

- Checked: 250
- New issues: 65
- Flags: {"junk_text": 5, "merged_text": 50, "missing_answer": 3, "missing_file": 0, "no_figure": 0, "page_fallback": 7, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 8042

### Visual review

Visual verdicts (sampled Q7793-Q7797, paper-517):
- Q7793 PARTIAL - snippet shows the klystron parameter line ("Gap spacing in either cavity d=1mm, spacing between the two cavities L=5cm and shunt impedance Rsh=30kΩ"); the stored text's leading "Klystron with the" is not visible.
- Q7794 MATCH - "1. Input gap voltage to give maximum voltage V2" matches (line clipped at the bottom edge).
- Q7795 MATCH - "2. Voltage gain, neglecting the beam loading in the output cavity" matches.
- Q7796 MATCH - "3. Efficiency of the amplifier, neglecting beam loading." matches (clipped at the bottom edge).
- Q7797 PARTIAL - snippet shows only "4. Beam loading conductance and show that it can be neglected"; the stored b) cylindrical-magnetron part is not visible.

## 2026-12-20T05:47:00.705100+00:00 - questions 8043-8292

- Checked: 250
- New issues: 67
- Flags: {"junk_text": 9, "merged_text": 41, "missing_answer": 8, "missing_file": 0, "no_figure": 0, "page_fallback": 9, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 8292

### Visual review

Visual verdicts (sampled Q8043-Q8047, paper-531):
- Q8043 MULTIPLE - snippet holds "i) I²C Bus. ii) Field bus." plus the PART B heading and full Q11 a)/b) (challenges of embedded system design; design process steps).
- Q8044 MATCH - "17 a) Discuss any two different approaches of Interrupt handling in RTOS (6) Environment with neat diagram and discuss merits and demerits of each."; stored "lnterrupt" is OCR.
- Q8045 MULTIPLE - snippet holds both 17 b) functional requirements for RTOS selection and 18 a) EDLC phases, the two questions merged into this row.
- Q8046 MATCH - "b) List out the factors that lead to the disposal of an embedded product? (4)"; stored "embtdded" is OCR noise.
- Q8047 MATCH - "19 a) Describe any three Task Scheduling models used in RTOS with suitable (6) diagram."

## 2026-12-20T06:17:02.365854+00:00 - questions 8293-8542

- Checked: 250
- New issues: 109
- Flags: {"junk_text": 17, "merged_text": 49, "missing_answer": 20, "missing_file": 0, "no_figure": 0, "page_fallback": 23, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 8542

### Visual review

Visual verdicts (sampled Q8293-Q8297, paper-548):
- Q8293 PARTIAL - snippet shows only the H(s) = 1/((s+0.1)²+9) transfer-function question with "determine H(z) using approximation of derivatives technique"; the stored text also appends "What are the desirable features of a window function?".
- Q8294 PARTIAL - snippet shows only the fragment "window and Blackman window with required equations."; the stored text also has the "Compare rectangular window..." lead-in and "Explain overflow limit cycle.".
- Q8295 MISMATCH - snippet is a blank white strip; "How to prevent this?" is not visible.
- Q8296 MISMATCH - snippet is a blank white strip; the finite-word-length-effects question is not visible.
- Q8297 MISMATCH - snippet is a blank white strip; the TMS320C24x internal bus structure question is not visible.

## 2026-12-20T06:47:02.928203+00:00 - questions 8543-8792

- Checked: 250
- New issues: 71
- Flags: {"junk_text": 8, "merged_text": 31, "missing_answer": 10, "missing_file": 0, "no_figure": 0, "page_fallback": 10, "placeholder_answer": 0, "short_answer": 12}
- Cursor: 8792

### Visual review

Visual verdicts (sampled Q8544-Q8549, paper-560):
- Q8544 MULTIPLE - snippet is a page fragment holding questions 45-50 (plus the page footer); stored text merges the "Flash memory" option of Q44 with the Q45 and Q46 stems.
- Q8545 PARTIAL - snippet is only the option row (a) Context Sensitive grammar b) Context Free grammar c) Unrestricted grammar d) Regular grammar); stored text is the garbled fragment "Context Free gfhammar" with no question stem.
- Q8546 MULTIPLE - snippet holds the Q46 options row (stored text is just the "Short-term scheduler" option) plus questions 47-50.
- Q8548 MULTIPLE - snippet holds the Q43 options (User / Kernel / Real / All of the above, the stored text being the last one) and the Q44 stem.
- Q8549 MULTIPLE - snippet holds the Q44 options (SRAM / DRAM / Flash memory / All of the above, the stored text being the last one) plus questions 45-46.

## 2026-12-20T07:16:57.148494+00:00 - questions 8793-9042

- Checked: 250
- New issues: 47
- Flags: {"junk_text": 3, "merged_text": 38, "missing_answer": 1, "missing_file": 0, "no_figure": 0, "page_fallback": 3, "placeholder_answer": 0, "short_answer": 2}
- Cursor: 9042

### Visual review

Visual verdicts (sampled Q8793-Q8797, paper-574):
- Q8793 MATCH - snippet shows "Obtain complex exponential Fourier series of the signal x(t) shown in Figure 3." together with the square-wave figure x(t).
- Q8794 PARTIAL - snippet shows only "Give any five properties of nonlinear systems."; the stored text also merges "ii) Gr(s) = ..." and "PART C ..." from another question.
- Q8795 PARTIAL - snippet shows only "Find the Fourier transform of e^-a|t|"; the stored text also appends "State and prove sampling theorem." from another question.
- Q8796 MATCH - impulse response h(n) = [2 3 1] and the convolution input x(n) = u(n-1) - u(n-5) are present; stored "1231]" is OCR and the crop is clipped at the right edge.
- Q8797 MATCH - "Explain energy spectral density and power spectral density." matches; the "PART D" heading follows it.

## 2026-12-20T07:46:54.848672+00:00 - questions 9043-9292

- Checked: 250
- New issues: 45
- Flags: {"junk_text": 5, "merged_text": 37, "missing_answer": 0, "missing_file": 0, "no_figure": 0, "page_fallback": 3, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 9292

### Visual review

Visual verdicts (sampled Q9043-Q9047, paper-589/590):
- Q9043 MATCH - snippet shows "b) Describe flash ADC and integrating type ADC".
- Q9044 MATCH - snippet shows "17 a) Design and implement a half adder and a full adder using VHDL".
- Q9045 MATCH - snippet shows "b) Explain FPGA and what are the advantages of FPGA over other types of PLD"; the stored text's trailing "5 5 5 5" is the marks column.
- Q9046 MATCH - snippet shows "c) Find the value of dependent voltage source (5)" with its circuit diagram; stored text carries a stray "Marks" prefix.
- Q9047 MATCH - snippet shows "2 a) Find the power loss in 1 Ω resistor by Thevinin's theorem (8)" with its circuit diagram; stored "I Cl" is OCR for "1 Ω".

## 2026-12-20T08:16:56.604447+00:00 - questions 9293-9542

- Checked: 250
- New issues: 62
- Flags: {"junk_text": 5, "merged_text": 45, "missing_answer": 2, "missing_file": 0, "no_figure": 0, "page_fallback": 6, "placeholder_answer": 0, "short_answer": 4}
- Cursor: 9542

### Visual review

Visual verdicts (sampled Q9293-Q9297, paper-606):
- Q9293 PARTIAL - snippet shows only "b) What is slew rate? Derive an equation for it. (4)"; the stored text also has the "Derive the expression for its gain." lead-in.
- Q9294 PARTIAL - snippet is the same slew-rate line "b) What is slew rate? Derive an equation for it. (4)"; the stored text is a merged blob continuing with the op-amp equivalent circuit, closed-loop gain, block schematic and summing-amp questions.
- Q9295 MATCH - Schmitt trigger design question (UTP = 5 V, LTP = -2 V, ±14 V saturation), transfer characteristics and noise-voltage-tolerance part are all visible.
- Q9296 MATCH - full-wave precision rectifier question matches, including the inline "(7)".
- Q9297 PARTIAL - snippet shows only "5 a) Draw a circuit using Op-amp for generating a square wave of 50% duty cycle. (8)"; the principle-of-operation/waveforms discussion and output-frequency derivation are cut off (page footer follows).

## 2026-12-20T08:46:55.472940+00:00 - questions 9543-9792

- Checked: 250
- New issues: 61
- Flags: {"junk_text": 5, "merged_text": 45, "missing_answer": 3, "missing_file": 0, "no_figure": 0, "page_fallback": 8, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 9792

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q9543-Q9548, paper-621/622):
- Q9543 MATCH - snippet shows "12 a) Determine the energy of the signal x(t) = cos(10πt)u(t)u(t − 2)"; stored text is OCR-garbled ("cos(l0nt)", "u(t - Z)").
- Q9544 MATCH - snippet shows "b) Test whether the system described by the equation F[x(n)] = n[x(n)]² is linear and time-invariant." plus the page footer; stored text carries trailing OCR junk after the question.
- Q9545 MULTIPLE - stored question_text merges many separate questions (DTFT, Laplace/ROC, transfer function, sampling, ...) into one row; the snippet shows only 13 a) "Obtain the Fourier transform of a periodic gate function of amplitude B, period To and width τ assuming that the function is centered on the origin." with the gate waveform.
- Q9546 MATCH - snippet shows the section header "Answer all questions, each carries 5 marks." ("Marks" column at the right edge); stored text is its OCR-garbled version ("Ansnter", "eoch", "S marks").
- Q9548 MATCH - snippet shows "1 State and prove maximum power transfer theorem for DC circuits (5)".

## 2026-12-20T09:16:55.552666+00:00 - questions 9793-10042

- Checked: 250
- New issues: 59
- Flags: {"junk_text": 4, "merged_text": 46, "missing_answer": 2, "missing_file": 0, "no_figure": 0, "page_fallback": 7, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 10042

### Visual review

Visual verdicts (sampled Q9793-Q9797, paper-637):
- Q9793 MATCH - snippet shows "12 a) Compare the characteristics of typical RISC and CISC architectures. (6)".
- Q9794 MATCH - snippet shows "b) Explain the inclusion, coherence and locality of reference properties of memory hierarchy. (3)".
- Q9795 PARTIAL - snippet holds the clean speedup question (10x floating point unit, 40% floating point operations), but the stored question_text is OCR-garbled ("operztions", "l0 times", "40o/o") with the "(4)" marks inline.
- Q9796 MATCH - snippet shows "b) With a neat diagram, explain about VLIW architecture. (5)" followed by the "PART C" heading, as in the stored text.
- Q9797 MATCH - snippet shows "14 a) Describe how multiport memories used in a multistage network. (3)".

## 2026-12-20T09:46:57.456049+00:00 - questions 10043-10292

- Checked: 250
- New issues: 59
- Flags: {"junk_text": 5, "merged_text": 44, "missing_answer": 3, "missing_file": 0, "no_figure": 0, "page_fallback": 7, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 10292

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q10043-Q10047, paper-651):
- Q10043 MATCH - snippet shows "b) With the help of block diagrams describe RF power meter. (6)".
- Q10044 MATCH - snippet shows "c) Explain the digital measurement technique of time, phase and frequency (8)"; stored "fuquency" is an OCR typo.
- Q10045 MATCH - snippet shows "9 a) Explain with necessary diagrams how capacitive transducers can be used to measure liquid level. (6)".
- Q10046 MATCH - snippet shows "b) With the help of block diagram describe digital voltmeter. (6)"; stored "blockdiagram" is an OCR merge.
- Q10047 MATCH - snippet shows "c) List out the application of digital storage oscilloscope (4)".

## 2026-12-20T10:16:55.214778+00:00 - questions 10293-10542

- Checked: 250
- New issues: 52
- Flags: {"junk_text": 3, "merged_text": 37, "missing_answer": 4, "missing_file": 0, "no_figure": 0, "page_fallback": 5, "placeholder_answer": 0, "short_answer": 3}
- Cursor: 10542

### Visual review

Visual verdicts (sampled Q10293-Q10297, paper-665/666):
- Q10293 MULTIPLE - snippet holds the b) instruction-pipeline mechanisms question and 18 a) latency-hiding techniques merged into one row; stored text is the OCR of both.
- Q10294 MATCH - "b) Differentiate between static and dynamic data flow computers." matches.
- Q10295 MATCH - "19 a) Explain various branch prediction techniques" matches.
- Q10296 PARTIAL - snippet shows the full "1 a) How the instructions are classified in 8085? Explain each type with suitable examples."; stored text has a "Marks" prefix and drops the second sentence.
- Q10297 PARTIAL - snippet shows only the 1 a) line ("Explain each type with suitable examples"); the stored text's b) control-signals and 2 a) STA 2000H timing-diagram parts are not visible.

## 2026-12-20T10:46:57.305364+00:00 - questions 10543-10792

- Checked: 250
- New issues: 66
- Flags: {"junk_text": 4, "merged_text": 58, "missing_answer": 0, "missing_file": 0, "no_figure": 0, "page_fallback": 4, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 10792

### Visual review

Visual verdicts (sampled Q10543-Q10547, paper-678):
- Q10543 MATCH - snippet shows "17 a) Design static CMOS full adder cell with not more than 28 transistors using logic level optimisation (8)".
- Q10544 MATCH - snippet shows "b) Explain the working of 16-bit carry bypass adder with a neat block diagram (6)" followed by "OR"; stored "Fxplain"/"l6-bit" are OCR typos.
- Q10545 MATCH - snippet shows "18 a) With a diagram illustrate the principle of operation of an 4X4 array multiplier. (8) Show the critical path and also estimate the delay of the multiplier"; stored "deray" is an OCR typo.
- Q10546 MATCH - snippet shows "b) Explain the working of 16-bit linear carry adder with a neat block diagram (6)" followed by the "Module V" heading.
- Q10547 MATCH - snippet shows "19 a) With necessary diagrams explain Twin Tub process" (marks cropped at the right edge).

## 2026-12-20T11:16:57.716356+00:00 - questions 10793-11042

- Checked: 250
- New issues: 65
- Flags: {"junk_text": 5, "merged_text": 48, "missing_answer": 6, "missing_file": 0, "no_figure": 0, "page_fallback": 6, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 11042

### Visual review

Visual verdicts (sampled Q10793-Q10798, paper-691/692):
- Q10793 MATCH - snippet shows "b) A 30m-long lossless transmission line with characteristic impedance 50 ohm operating at frequency of 2 MHz is terminated with a load of 60 + j40 ohm"; stored text is the same question OCR-garbled.
- Q10794 PARTIAL - snippet is the page tail ("reflection coefficient and standing wave ratio of the line." plus "***" and "Page 3 of 3"); only the continuation of the question is visible, with no stem.
- Q10796 MATCH - "1 Explain Raster Scan display with diagram (4)" matches.
- Q10797 MATCH - "2 Find out the Aspect Ratio of the raster system using 8 * 10 inches screen and 100 pixels/inch. (4)" matches; stored "l0" is OCR.
- Q10798 MATCH - "3 Write the disadvantage of DDA Line drawing algorithm." matches.

## 2026-12-20T11:46:55.662079+00:00 - questions 11043-11292

- Checked: 250
- New issues: 72
- Flags: {"junk_text": 8, "merged_text": 51, "missing_answer": 3, "missing_file": 0, "no_figure": 0, "page_fallback": 9, "placeholder_answer": 0, "short_answer": 1}
- Cursor: 11292

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q11043-Q11047, paper-706):
- Q11043 MULTIPLE - snippet holds the b) duo-binary encoder question and 3 a)/b)/c) (SSS random process, modified duo binary encoding, LTI mean) merged into one row; the "Eye patterns" part is not visible.
- Q11044 MATCH - snippet shows "4 a) Using Gram Schmidt orthogonalization procedure, find the orthonormal basis (15) functions for the following set of signals." plus the page footer; stored text carries trailing OCR junk ("03000Ec302052LoL ...") and the signal set itself is not in the crop.
- Q11045 MATCH - "With block diagrams explain the coherent and non coherent detection of BFSK signal." matches; stored marks "(g)" vs printed (8).
- Q11046 MATCH - "b) Derive an expression for probability of error for BPSK ..." visible (bottom line clipped); stored "BpsK" is OCR.
- Q11047 PARTIAL - snippet shows "6 a) Define likelihood function. Compare maximum likelihood decoding with MAP (7) rule for detection."; stored text drops "with MAP".

## 2026-12-20T12:16:55.921400+00:00 - questions 11293-11542

- Checked: 250
- New issues: 67
- Flags: {"junk_text": 4, "merged_text": 50, "missing_answer": 3, "missing_file": 0, "no_figure": 0, "page_fallback": 4, "placeholder_answer": 0, "short_answer": 6}
- Cursor: 11542

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q11293-Q11297, paper-724):
- Q11293 MISMATCH - snippet is a blank white strip; neither the FNBW linear-array question nor the cavity-resonator question is visible.
- Q11294 MISMATCH - snippet is a blank white strip; the "practical use of cavity resonator" question is not visible.
- Q11295 MATCH - snippet shows "With the help of an example, explain the significance of slow wave structures used in microwave circuits (3)".
- Q11296 MISMATCH - snippet is a blank white strip; the ferrite-isolator question is not visible.
- Q11297 MULTIPLE - snippet holds the target "Explain Scattering parameters for an N port network." plus the PART B heading and question 11 a) (antenna radiation intensity), merged into one crop.

## 2026-12-20T12:46:57.066489+00:00 - questions 11543-11792

- Checked: 250
- New issues: 56
- Flags: {"junk_text": 4, "merged_text": 47, "missing_answer": 0, "missing_file": 0, "no_figure": 0, "page_fallback": 5, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 11792

### Visual review

Visual verdicts (sampled Q11543-Q11547, paper-738/739):
- Q11543 MATCH - snippet shows "12 a) Draw a neat labelled circuit diagram of a single-phase dual-converter. What are (5) the different types of dual converter?"; stored "ofdual" is OCR.
- Q11544 PARTIAL - stored question_text merges several EE305 questions (RLC-load THD, three-phase battery rectifier, THD significance); snippet shows only the RLC full-bridge inverter THD question b) plus the page footer.
- Q11545 PARTIAL - stored text merges several questions (single-PWM full-bridge inverter, boost converter design, critical inductance, AC voltage controller); snippet shows only the 25 mH / 200 V / 50 Hz single-PWM inverter question.
- Q11546 MATCH - snippet shows "How does x++ differ from ++x? Explain with suitable example."; stored "x+" and "#x" are OCR artifacts.
- Q11547 MATCH - "Explain go to and label statements with an example." matches.

## 2026-12-20T13:16:56.371603+00:00 - questions 11793-12042

- Checked: 250
- New issues: 74
- Flags: {"junk_text": 9, "merged_text": 48, "missing_answer": 3, "missing_file": 0, "no_figure": 0, "page_fallback": 10, "placeholder_answer": 0, "short_answer": 4}
- Cursor: 12042

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q11793-Q11797, paper-754):
- Q11793 MATCH - snippet shows "5 Explain the operation of a Colpitts oscillator with the help of a diagram."
- Q11794 MATCH - snippet shows "6 Describe the operation of a monostable multivibrator using transistors."
- Q11795 MATCH - snippet shows "7 Draw the functional diagram of 555 timer IC."
- Q11796 MULTIPLE - snippet holds the target "8 Discuss the working of a UJT as an oscillator." plus the PART B heading and questions 9-11.
- Q11797 MATCH - snippet shows "14 a) With the help of a circuit diagram derive the frequency of oscillation for Hartley (7) oscillator."; stored "d-qrive" is OCR noise.

## 2026-12-20T13:46:56.856497+00:00 - questions 12043-12292

- Checked: 250
- New issues: 60
- Flags: {"junk_text": 2, "merged_text": 48, "missing_answer": 6, "missing_file": 0, "no_figure": 0, "page_fallback": 4, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 12292

### Visual review

Visual verdicts (sampled Q12043-Q12047, paper-768):
- Q12043 MATCH - snippet shows "b) Draw the circuit diagram of a class AB push pull amplifier and explain its working"; stored text is OCR-garbled.
- Q12044 MATCH - snippet shows "c) What is cross over distortion in amplifiers? How it is solved"; stored text is OCR-garbled.
- Q12045 MATCH - snippet shows "9 a) Draw the circuit diagram of a transistor shunt voltage regulator and explain its working"; stored text is OCR-garbled.
- Q12046 MATCH - snippet shows "b) Differentiate between line and load regulations"; stored text is OCR-garbled.
- Q12047 MATCH - snippet shows "c) Draw and explain the working of a Schmitt trigger."; the crop is mostly blank page with the "Page 3 of 3" footer.

## 2026-12-20T14:16:57.665391+00:00 - questions 12293-12542

- Checked: 250
- New issues: 71
- Flags: {"junk_text": 6, "merged_text": 56, "missing_answer": 1, "missing_file": 0, "no_figure": 0, "page_fallback": 7, "placeholder_answer": 1, "short_answer": 0}
- Cursor: 12542

### Visual review

Visual verdicts (sampled Q12293-Q12297, paper-782/783):
- Q12293 MATCH - snippet shows "c) What is the difference between rule-based anomaly detection and rule-based (6) penetration identification?" matching the stored text.
- Q12294 MATCH - snippet shows "9 a) What are audit records? Discuss two types of audit records" (marks at the right edge).
- Q12295 MATCH - snippet shows "b) What metrics are useful for profile-based intrusion detection? (6)".
- Q12296 MATCH - snippet shows "c) List and briefly define four techniques used to avoid guessable passwords. (8)"; the rest of the crop is blank page.
- Q12297 MATCH - snippet shows "Write notes on SIC machine architecture. (3)" (bottom edge slightly clipped).

## 2026-12-20T14:46:55.912473+00:00 - questions 12543-12792

- Checked: 250
- New issues: 63
- Flags: {"junk_text": 3, "merged_text": 53, "missing_answer": 1, "missing_file": 0, "no_figure": 0, "page_fallback": 6, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 12792

### Visual review

Visual verdicts (sampled Q12543-Q12547, paper-797):
- Q12543 MATCH - bioelectric potential of muscle cells / voltage transition question is fully present; "Module II" and "Page 1 of 2" are the paper headings (stored text OCRs them as "Module ll 6 7 8 9 Page lof2" plus a junk code).
- Q12544 MATCH - "13 a) Explain Ultrasonic method of blood pressure measurement." matches.
- Q12545 MATCH - chest-pain / ECG machine question matches; stored "thest" is an OCR typo for "chest".
- Q12546 MATCH - "14 a) Explain blood flow measurement using electromagnetic blood flow meter." matches.
- Q12547 MULTIPLE - snippet holds b) photoelectric plethysmograph and 15 a) machine to record bioelectric potentials of muscles merged into one row; stored text merges both.

## 2026-12-20T15:16:59.176275+00:00 - questions 12793-13042

- Checked: 250
- New issues: 57
- Flags: {"junk_text": 7, "merged_text": 44, "missing_answer": 1, "missing_file": 0, "no_figure": 0, "page_fallback": 5, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 13042

### Visual review

Visual verdicts (sampled Q12793-Q12798, paper-815/816):
- Q12793 MATCH - snippet shows "b) Determine the convolution of the sequence using DTFT." with x1[n] = x2[n] = {1,1,1}; stored text is OCR-garbled ("xtfnl=xzfnl=.|1,1,1[").
- Q12794 MATCH - full z-transform response question present with difference equation y[n]+y[n-1]-2y[n-2]=u[n-1]+2u[n-2] and initial conditions y(-1)=0.5, y(-2)=0.25.
- Q12796 MATCH - "1 a) Explain Source Coding theorem and Kraft's inequality. (5)".
- Q12797 PARTIAL - snippet shows "b) A DMS X having five symbols x1, x2, x3, x4, and x5 with respective probabilities (5)"; the probability values in the stored text are cut off (they appear in Q12798's snippet).
- Q12798 MATCH - snippet shows "0.4, 0.19, 0.16, 0.15, 0.1. Construct Shannon-Fano code and calculate the efficiency and redundancy."; the leading probability list is the tail of Q12797.

## 2026-12-20T15:47:01.527260+00:00 - questions 13043-13292

- Checked: 250
- New issues: 51
- Flags: {"junk_text": 4, "merged_text": 42, "missing_answer": 1, "missing_file": 0, "no_figure": 0, "page_fallback": 4, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 13292

### Visual review

Visual verdicts (sampled Q13043-Q13047, paper-829/830):
- Q13043 PARTIAL - thin crop on the question boundary: the previous "What is state transition diagram? Explain with an example." is fully visible and the LTL line is clipped at the bottom edge.
- Q13044 MULTIPLE - snippet holds two questions: "a) What is linear temporal logic (LTL)? Give some equivalent formulas in LTL" above the target "b) Write an algorithm for constructing a semantic tableau of an LTL formula."
- Q13045 MATCH - "17 a) Define the deductive system L for linear temporal logic and write the derived (5) rules in L."; stored "X" is OCR for the script L.
- Q13046 PARTIAL - stored text merges many CS367 questions (institution theorem, correct formula, modal-logic axioms/rules, total correctness, program verification); snippet shows only "b) Prove the following:".
- Q13047 PARTIAL - snippet shows "1 Illustrate the working of centre tapped full wave rectifier circuit (5)"; the stored text also merges "Briefly explain about frequency response of amplifier.", which is not in the snippet.

## 2026-12-20T16:16:56.223184+00:00 - questions 13293-13542

- Checked: 250
- New issues: 65
- Flags: {"junk_text": 7, "merged_text": 43, "missing_answer": 2, "missing_file": 0, "no_figure": 0, "page_fallback": 8, "placeholder_answer": 0, "short_answer": 5}
- Cursor: 13542

### Visual review

Visual verdicts (sampled Q13293-Q13297, paper-844/845):
- Q13293 MATCH - snippet shows "14 a) What are the advantages of functions? Explain how it is implemented in C Language. (4)"; stored text has OCR typos ("Wbat", "tangoage").
- Q13294 MULTIPLE - snippet is paper page 2 holding 14 b) and PART D questions 15-17; stored question_text merges all of them into one row.
- Q13295 MATCH - "Explain the operation of following instructions. a) LXI H,16bit b)LDAX B c)STAX B d) RAR" matches.
- Q13296 MATCH - "Explain the terms Machine cycle and Instruction Cycle." matches.
- Q13297 MATCH - "Draw the control word format for the I/O mode of 8255." matches.

## 2026-12-20T16:46:55.411124+00:00 - questions 13543-13792

- Checked: 250
- New issues: 48
- Flags: {"junk_text": 3, "merged_text": 36, "missing_answer": 1, "missing_file": 0, "no_figure": 0, "page_fallback": 4, "placeholder_answer": 0, "short_answer": 4}
- Cursor: 13792

### Visual review

Visual verdicts (sampled Q13543-Q13547, paper-860):
- Q13543 MATCH - snippet shows "8. Explain the concept of stability in the sense of Liapunov."; "8." is the question number.
- Q13544 MATCH - snippet shows the clean state-space system (x-dot = [[1,1],[1,2]]x + [[1],[0]]u, y = [1 0]x) and "Find the Eigen values of the system matrix. Is the system stable?"; the stored text is OCR-garbled.
- Q13545 MATCH - snippet shows "b) Design a state feedback controller so that the closed loop poles are at -5 and -6 (7)" with the PART D heading below; the stored trailing "PART I)" is the heading OCR.
- Q13546 MATCH - snippet shows the relay-nonlinearity describing-function question in full; stored text has a junk suffix ("offiotr8s{052fi}s") and the referenced block diagram is not in the crop.
- Q13547 MATCH - snippet shows "16 a) With the help of figures, explain 4 different types of singular points (4)"; stored text drops "4" and has the "typps" typo.

## 2026-12-20T17:16:56.210647+00:00 - questions 13793-14042

- Checked: 250
- New issues: 54
- Flags: {"junk_text": 4, "merged_text": 45, "missing_answer": 1, "missing_file": 0, "no_figure": 0, "page_fallback": 4, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 14042

### Visual review

Visual verdicts (sampled Q13793-Q13797, paper-877):
- Q13793 MATCH - ARP request/reply encapsulated in Ethernet frames question is fully shown; stored text has OCR variants ("82:34" for B2:34, "A4:68" for A4:6E, "130-23.43.25").
- Q13794 MULTIPLE - snippet holds b) protocol mapping physical to logical address plus 17 a) "Describe TCP transmission policy"; stored text merges both.
- Q13795 MATCH - "b) List any 5 uses of UDP." matches ("anv" is OCR).
- Q13796 MATCH - "18 a) Draw the IPv6 header format." matches.
- Q13797 MULTIPLE - snippet holds b) "Compare IPv4 and IPv6 packet headers." and 19 a) "What is the function of SMTP?"; stored text merges both.

## 2026-12-20T17:46:55.952374+00:00 - questions 14043-14292

- Checked: 250
- New issues: 64
- Flags: {"junk_text": 4, "merged_text": 53, "missing_answer": 3, "missing_file": 0, "no_figure": 0, "page_fallback": 4, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 14292

### Visual review

Visual verdicts (sampled Q14043-Q14047, paper-892):
- Q14043 PARTIAL - snippet shows the tail of the question ("schedule and load demand if the cost of received power is Rs 24/MWh.") with the two-bus figure and incremental-cost equations; the opening "Determine the generation" is cut off at the left edge.
- Q14044 PARTIAL - stored question_text is a garbled merge ("Marks alr t o..osP\" + dt'z"); the snippet shows the clean question 7 "What is swing equation? Derive the expression for swing equation."
- Q14045 MATCH - snippet shows question 7 including "Derive the expression for swing equation." (same snippet as Q14044).
- Q14046 MATCH - snippet shows "8 Define steady state, dynamic and transient stability of power system." plus the PART B heading.
- Q14047 PARTIAL - stored question_text merges many EE306 questions; the snippet shows only 9 a) transformer rating/leakage reactance, cut before "Calculate the per unit reactance of the transformer."

## 2026-12-20T18:16:57.762674+00:00 - questions 14293-14542

- Checked: 250
- New issues: 74
- Flags: {"junk_text": 4, "merged_text": 58, "missing_answer": 3, "missing_file": 0, "no_figure": 0, "page_fallback": 9, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 14542

### Visual review

Visual verdicts (sampled Q14293-Q14297, paper-905/906):
- Q14293 MATCH - snippet shows "b) Explain steps to develop a simple android application program. (10)" plus the "Page 2 of 2" footer; the rest of the page is blank.
- Q14294 MATCH - sign-magnitude / 1's complement / 2's complement representation of -7 & +6 matches; stored text carries the "Marks" prefix and "I's" OCR.
- Q14295 MATCH - "What is the significance of stack pointer in processor architecture?" matches.
- Q14296 MATCH - default register bank in 8051 and how it is changed when needed matches ("Speciff" is OCR for "Specify").
- Q14297 MATCH - difference between MOV and MOVC and between ADD and ADDC instructions matches.

## 2026-12-20T18:46:56.644062+00:00 - questions 14543-14792

- Checked: 250
- New issues: 44
- Flags: {"junk_text": 3, "merged_text": 34, "missing_answer": 2, "missing_file": 0, "no_figure": 0, "page_fallback": 5, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 14792

### Visual review

Visual verdicts (sampled Q14544-Q14548, paper-924):
- Q14544 MATCH - "What will be the address value assigned to the symbol NEW during pass 1?" matches (stored "pass l" is OCR); snippet also shows the PART B heading and top of the next line.
- Q14545 MATCH - LDA #5 vs LDA FIVE question, including "Explain how each instruction is executed", is fully present; the line above is a cropped section header.
- Q14546 MATCH - "Design an algorithm for pass 1 operations of a two pass assembler for SIC architecture." matches.
- Q14547 MATCH - "Compare the following with reference to SIC and SIC/XE machines: i. Memory ii. Instruction format" matches; stored text flattens the sub-items and OCRs "SIC/XE" as "SICXE".
- Q14548 MATCH - the full SIC/XE STL RETADR question matches, including the Location/Label/Opcode/Operand table (0000 FIRST STL RETADR); stored text flattens the table.

## 2026-12-20T19:16:58.150630+00:00 - questions 14793-15042

- Checked: 250
- New issues: 63
- Flags: {"junk_text": 7, "merged_text": 43, "missing_answer": 4, "missing_file": 0, "no_figure": 0, "page_fallback": 8, "placeholder_answer": 0, "short_answer": 1}
- Cursor: 15042

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q14793-Q14797, paper-937/938):
- Q14793 MATCH - snippet shows "20 a) Explain the effect of roundoff errors in FFT algorithms."; stored question_text is OCR-garbled.
- Q14794 MATCH - snippet shows "b) Define IEEE floating-point number representation. Illustrate floating point addition and multiplication operations."
- Q14795 MULTIPLE - stored question_text merges several EC368 questions (robotics milestones, robot specifications, tachometer/strain-gauge sensors, hydraulic vs pneumatic drives, ...) into one row; the snippet shows only 1 a) "List any three important milestones in the development of the field of robotics."
- Q14796 MATCH - snippet shows "4 a) What are the functions of a robotic vision system? List two applications where vision systems can be employed in robots."
- Q14797 MATCH - snippet shows "b) A homogenous transformation matrix can be used to represent rigid motion. Explain."

## 2026-12-20T19:46:56.525754+00:00 - questions 15043-15292

- Checked: 250
- New issues: 60
- Flags: {"junk_text": 7, "merged_text": 42, "missing_answer": 3, "missing_file": 0, "no_figure": 0, "page_fallback": 8, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 15292

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q15043-Q15047, paper-953):
- Q15043 PARTIAL - snippet shows "2 Determine the step response of the system whose impulse response is given by h(t) = u(t + 3) + u(t − 3)."; the stored text also appends "Explain Dirichlet's conditions for existence of Fourier transform.", which is not in the snippet.
- Q15044 PARTIAL - snippet shows only "trigonometric form of Fourier series"; the stored "Define" lead-in and "State Nyquist criterion for sampling." are not visible.
- Q15045 PARTIAL - snippet shows "frequency and sampled version of analog signal. The analog signal is given by xa(t) = 5cos50πt + 2sin200πt"; the stored "Determine the minimum sampling" opening is cut off at the left edge (stored text also OCR-garbled).
- Q15046 MATCH - "List the properties of region of convergence of Z transform." matches.
- Q15047 MATCH - snippet shows "Prove that Z transform does not exists for x(n) = (1/2)^n u(n) + (1/2)^n u(-n − 1)"; the stored text is the same question OCR-garbled.

## 2026-12-20T20:16:57.733412+00:00 - questions 15293-15542

- Checked: 250
- New issues: 65
- Flags: {"junk_text": 7, "merged_text": 44, "missing_answer": 5, "missing_file": 0, "no_figure": 0, "page_fallback": 7, "placeholder_answer": 0, "short_answer": 2}
- Cursor: 15542

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q15293-Q15297, paper-968):
- Q15293 PARTIAL - stored question_text merges a whole EC404 page (several questions); the snippet shows only 1 a) "Explain how the diversity is enhancing the performance of radio wave propagation? With necessary diagrams explain space diversity and frequency diversity in communication system."
- Q15294 PARTIAL - snippet is cropped to "with LED and LCD display systems." plus the PART B heading; the stored "Compare it" lead-in is cut off at the left edge.
- Q15295 MATCH - snippet shows "4 a) Explain the block diagram of a satellite repeater. (8)".
- Q15296 MATCH - snippet shows "b) Compare the features of mobile standards from 1G to 4G. (7)"; stored text is OCR-garbled ("Cornpare the f6atures").
- Q15297 MATCH - snippet shows "5 a) Explain with block diagram Direct to Home Satellite Systems. (7)".

## 2026-12-20T20:46:59.158637+00:00 - questions 15543-15792

- Checked: 250
- New issues: 56
- Flags: {"junk_text": 5, "merged_text": 41, "missing_answer": 5, "missing_file": 0, "no_figure": 0, "page_fallback": 5, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 15792

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q15543-Q15547, paper-981):
- Q15543 PARTIAL - snippet shows "1 Using the first principles, explain the operation of a Van de Graff generator. (5)"; stored text has a junk "Marks" prefix and OCR truncates "Graff" to "Gra".
- Q15544 MATCH - "Outline the principle of operation of a resonant transformer?" matches (stored text lacks the question mark).
- Q15545 MATCH - "4 Explain two methods of measuring impulse current." matches.
- Q15546 MATCH - "5 Explain the method of measuring the RIV in a power apparatus." matches.
- Q15547 MATCH - "6 Define the following terms:- Partial discharge, Discharge inception voltage, Discharge extinction voltage, Discharge magnitude, Quadratic rate." matches (wraps two lines).

## 2026-12-20T21:16:56.315812+00:00 - questions 15793-16042

- Checked: 250
- New issues: 56
- Flags: {"junk_text": 5, "merged_text": 39, "missing_answer": 3, "missing_file": 0, "no_figure": 0, "page_fallback": 9, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 16042

### Visual review

Visual verdicts (sampled Q15793-Q15797, paper-996):
- Q15793 MATCH - snippet shows "Programming (IAP)." matching the stored text.
- Q15794 MISMATCH - snippet is a blank white strip; the reverse-engineering question is not visible.
- Q15795 MISMATCH - snippet is a blank white strip; the seat-belt sequential-model question is not visible.
- Q15796 MISMATCH - snippet is a blank white strip; the MicroC/OS-II interrupt-handling question is not visible.
- Q15797 MISMATCH - snippet is a blank white strip; the embedded-OS trends question is not visible.

## 2026-12-20T21:46:56.354542+00:00 - questions 16043-16292

- Checked: 250
- New issues: 62
- Flags: {"junk_text": 3, "merged_text": 50, "missing_answer": 2, "missing_file": 0, "no_figure": 0, "page_fallback": 3, "placeholder_answer": 0, "short_answer": 4}
- Cursor: 16292

### Visual review

Visual verdicts (sampled Q16043-Q16047, paper-1010):
- Q16043 MULTIPLE - snippet holds the target Lyapunov-stability question plus the PART B and Module -1 headings and 11 a) block-diagram-reduction question with its figure.
- Q16044 MATCH - full root-locus question with G(s)=K/(s(s+2)(s+4)); stored question_text is OCR-garbled.
- Q16045 MATCH - "b) Differentiate between phase margin and gain margin." matches.
- Q16046 MATCH - full Bode-plot question with G(s)=Ks²/((1+0.2s)(1+0.02s)) and gain crossover frequency 5 rad/sec; stored text is OCR-garbled.
- Q16047 MATCH - characteristic equation s³+3s²+9s+K=0 and "Find the values of K for the system to be stable." match.

## 2026-12-20T22:16:58.492337+00:00 - questions 16293-16542

- Checked: 250
- New issues: 65
- Flags: {"junk_text": 9, "merged_text": 42, "missing_answer": 4, "missing_file": 0, "no_figure": 0, "page_fallback": 10, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 16542

### Visual review

Visual verdicts (sampled Q16293-Q16297, paper-1028):
- Q16293 MATCH - snippet shows "1. To raise the valve through 50 mm during 120° rotation of the cam;"; stored "l20o" is OCR for 120° and "6 10" is the marks column.
- Q16294 MATCH - snippet shows "2. To keep the valve fully raised through next 30°;"; stored "valverfully" is OCR.
- Q16295 MULTIPLE - snippet merges cam-problem parts 3-4 ("To lower the valve during next 60°..." / "To keep the valve closed during rest of the revolution i.e. 150°...") with the next question ("A symmetrical circular cam operates a flat faced follower...").
- Q16296 MATCH - snippet shows "a) When it contacts with the flank of the cam,".
- Q16297 MULTIPLE - snippet holds "b) When it rests on the nose of the cam." plus the next question ("A 20° involute pinion with 20 teeth drives a gear having 60 teeth. Module is 8 mm and addendum of each gear is 10 mm."); stored text drops the module/addendum values.

## 2026-12-20T22:46:57.743720+00:00 - questions 16543-16792

- Checked: 250
- New issues: 73
- Flags: {"junk_text": 4, "merged_text": 60, "missing_answer": 2, "missing_file": 0, "no_figure": 0, "page_fallback": 7, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 16792

### Visual review

Visual verdicts (sampled Q16543-Q16547, paper-1045):
- Q16543 MATCH - snippet shows "b) Explain the forging defects with neat sketches." plus the "Module -5" heading.
- Q16544 MATCH - snippet shows "19 a) Describe 3-2-1 principle of location with neat sketches." (stored text has OCR "3-2-I" and "principl.e").
- Q16545 MATCH - snippet shows "b) Explain the locating methods based on locating surfaces."
- Q16546 MATCH - snippet shows "20 a) Explain the principles of clamping and discuss any two clamping methods." (stored text merges "anytwo").
- Q16547 MATCH - snippet shows "b) Describe the different types of shearing dies with neat sketches."; the page footer "Page 2 of 2" is also in the crop.

## 2026-12-20T23:16:56.541866+00:00 - questions 16793-17042

- Checked: 250
- New issues: 75
- Flags: {"junk_text": 6, "merged_text": 58, "missing_answer": 4, "missing_file": 0, "no_figure": 0, "page_fallback": 6, "placeholder_answer": 0, "short_answer": 1}
- Cursor: 17042

### Visual review

Visual verdicts (sampled Q16793-Q16797, paper-1060):
- Q16793 PARTIAL - thin strip clipped top and bottom; only "The natural frequency of damped vibration" is partly legible.
- Q16794 PARTIAL - thin strip clipped top and bottom; only "Logarithmic decrement" is partly legible.
- Q16795 PARTIAL - stored text merges several ME304 questions; snippet shows only the "The ratio of two consecutive amplitudes" line and the 4 kg viscous-medium machine-part question.
- Q16796 PARTIAL - thin strip clipped top and bottom; the previous question's tail ("...force transmitted to the foundation at resonance") sits above the clipped start of "12 a) What is ...".
- Q16797 PARTIAL - snippet shows the a) tail "What is the whirling speed of a shaft? Explain (4)" and b) "Calculate the whirling speed of a shaft 20 mm diameter..." cut at "short bearings"; the stored text's merged IC-engine, torsional-vibration and vibration-isolation questions are not visible.

## 2026-12-20T23:46:56.591029+00:00 - questions 17043-17292

- Checked: 250
- New issues: 67
- Flags: {"junk_text": 9, "merged_text": 44, "missing_answer": 3, "missing_file": 0, "no_figure": 0, "page_fallback": 11, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 17292

### Visual review

Visual verdicts (sampled Q17043-Q17047, paper-1079):
- Q17043 MATCH - snippet shows "8 a) List any four types of cranes. (2)".
- Q17044 MATCH - snippet shows "b) Explain conveyor system with suitable sketches and examples. List the industries where they are typically used? (8)"; stored text carries an OCR junk tail (";otsR'; f$u;-'*r:$;z Page lof2 0dn0ME47605200r").
- Q17045 MATCH - snippet shows "9 a) List the key factors influencing the selection of material handling system in a plant. (2)".
- Q17046 MULTIPLE - snippet holds 9 b) "Explain function-oriented material handling system." and 10 a) "List the equipment related factors relevant for efficient material handling operations in a plant." merged into one row.
- Q17047 MATCH - snippet shows "10 b) Justify the selection of a material handling system and equipment for a coal mining plant. (8)"; stored "Justifu" and "(S)" are OCR.

## 2026-12-21T00:16:56.280227+00:00 - questions 17293-17542

- Checked: 250
- New issues: 65
- Flags: {"junk_text": 6, "merged_text": 51, "missing_answer": 2, "missing_file": 0, "no_figure": 0, "page_fallback": 6, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 17542

### Visual review

Visual verdicts (sampled Q17293-Q17297, paper-1096):
- Q17293 PARTIAL - snippet shows only "6 Explain the condition for the existence of DTFT"; the stored question_text appends "What is zero padding?" from the next question.
- Q17294 PARTIAL - snippet shows "7 What is zero padding? Why is it used?"; the stored question_text keeps only the second sentence.
- Q17295 MATCH - "List out the properties of DFT" matches.
- Q17296 MATCH - "Explain the differences and similarities between DIT and DIF algorithms" matches.
- Q17297 MATCH - "Compute 4-point DFT of a sequence x(n) = {0,1,2,3} using DIT algorithm (3)" matches; the crop also shows the PART B heading and Module I.

## 2026-12-21T00:46:56.917197+00:00 - questions 17543-17792

- Checked: 250
- New issues: 55
- Flags: {"junk_text": 6, "merged_text": 38, "missing_answer": 3, "missing_file": 0, "no_figure": 0, "page_fallback": 8, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 17792

### Visual review

Visual verdicts (sampled Q17543-Q17547, paper-1116):
- Q17543 MULTIPLE - stored question_text merges a whole HS200 page (break-even sales, shutdown point, oligopoly, monopoly vs monopolistic demand curves, inflation policy, circular flow, NDP/NNP) into one row; the snippet shows only the break-even question, cut at the top.
- Q17544 MATCH - payback question with the Project A/B cashflow tables is fully visible; stored text flattens the tables and drops the cashflow values.
- Q17545 MATCH - snippet shows "b) Point out any four merits of NPV method." (bottom edge clipped); stored "NpV" is OCR.
- Q17546 MATCH - "10 a) Examine the four principles by which decisions are taken under uncertainty. (6)" matches (bottom edge clipped).
- Q17547 PARTIAL - thin strip clipped at the bottom; only "b) What is a decision tree? Explain the..." is visible, so the procedure part of the stored question is cut off.

## 2026-12-21T01:16:57.125832+00:00 - questions 17793-18042

- Checked: 250
- New issues: 50
- Flags: {"junk_text": 6, "merged_text": 34, "missing_answer": 3, "missing_file": 0, "no_figure": 0, "page_fallback": 6, "placeholder_answer": 0, "short_answer": 1}
- Cursor: 18042

### Visual review

Visual verdicts (sampled Q17793-Q17797, paper-1132):
- Q17793 MATCH - snippet shows "b) Explain any three combustion chamber designs of CI engines with neat sketches."; stored "ofcl" is OCR for "of CI".
- Q17794 MATCH - snippet shows "19 a) Compare air refrigeration and vapour compression refrigeration systems with P-V or T-S diagrams."; stored "reffigeration" is OCR.
- Q17795 MATCH - snippet shows "b) Identify and describe six factors that influence human comfort."
- Q17796 MATCH - snippet shows "20 a) Clarify the concept of winter air conditioning and explain how it functions to provide comfort in cold conditions."
- Q17797 MATCH - full air-conditioning plant question (40 m3/min, DBT 21 C, 55% RH; outside 28 C, 60% RH) is visible; stored text is OCR-garbled ("m3", "55%/o RII"); the crop also carries the "Page 3 of 3" footer.

## 2026-12-21T01:46:55.661866+00:00 - questions 18043-18292

- Checked: 250
- New issues: 56
- Flags: {"junk_text": 5, "merged_text": 42, "missing_answer": 3, "missing_file": 0, "no_figure": 0, "page_fallback": 5, "placeholder_answer": 0, "short_answer": 1}
- Cursor: 18292

### Visual review

Visual verdicts (sampled Q18043-Q18047, paper-1150):
- Q18043 MATCH - snippet shows "3 What is the sequence of operation of Liquid Penetrant Testing?" matching the stored text.
- Q18044 MATCH - snippet shows "4 Explain the properties of liquid penetrant?" matching the stored text.
- Q18045 MATCH - snippet shows "5 List down the procedure for a Magnetic Particle Inspection?" matching the stored text.
- Q18046 MATCH - snippet shows "6 Explain the application of Magnetic Particle Inspection?" matching the stored text.
- Q18047 MATCH - snippet shows "7 Describe the basic principle for Ultrasonic Testing?" matching the stored text.

## 2026-12-21T02:16:56.433917+00:00 - questions 18293-18542

- Checked: 250
- New issues: 56
- Flags: {"junk_text": 6, "merged_text": 43, "missing_answer": 1, "missing_file": 0, "no_figure": 0, "page_fallback": 6, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 18542

### Visual review

Visual verdicts (sampled Q18293-Q18297, paper-1164):
- Q18293 MATCH - snippet shows "b) Explain how greenhouse effect has been used for our advantage in various (4) solar power generation units?" matching the stored text.
- Q18294 PARTIAL - snippet shows only "c) Explain with diagrams the various concentrating solar power collectors? (6)"; the stored text also appends the flat-plate collector question.
- Q18295 PARTIAL - snippet shows only "merits and demerits of the above collector system?"; the stored "What are the (7)" lead-in is cut off.
- Q18296 MATCH - snippet shows "b) Explain and compare the various conventional and non-conventional sources (4) of energy." matching the stored text.
- Q18297 MATCH - snippet shows "c) Hydroelectric power plants have been significant in electricity generation in (4)"; stored text is OCR-garbled ("bees'significant", "generation'in").

## 2026-12-21T02:47:01.421624+00:00 - questions 18543-18792

- Checked: 250
- New issues: 75
- Flags: {"junk_text": 6, "merged_text": 56, "missing_answer": 5, "missing_file": 0, "no_figure": 0, "page_fallback": 8, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 18792

### Visual review

Visual verdicts (sampled Q18543-Q18547, paper-1184):
- Q18543 MATCH - snippet shows "b) Explain the construction and principle of CMM. (4)".
- Q18544 MATCH - snippet shows "c) Mention the disadvantages of CMM. (2)" plus the page footer; stored text carries header junk ("3 Hours Marks PART C").
- Q18545 MATCH - snippet shows 9 a) "With suitable example explain the elements of generalized measurement system (6)" (wrapped), with the section instruction line above.
- Q18546 MULTIPLE - snippet holds two questions ("b) Write short notes on accuracy and precision with examples." and "10 a) Explain first-order system with suitable examples") merged into one row.
- Q18547 MATCH - snippet shows "b) Write short notes on signal conditioning stage. (3)".

## 2026-12-21T03:16:56.054975+00:00 - questions 18793-19042

- Checked: 250
- New issues: 63
- Flags: {"junk_text": 6, "merged_text": 46, "missing_answer": 4, "missing_file": 0, "no_figure": 0, "page_fallback": 7, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 19042

### Visual review

Visual verdicts (sampled Q18793-Q18797, paper-1199):
- Q18793 MATCH - snippet shows "17 a) With a neat sketch explain the working of an open cycle OTEC system"; stored "orEC" is OCR for OTEC.
- Q18794 MULTIPLE - snippet holds two questions ("b) Explain any two methods to harness wave energy from ocean with neat sketch" and "18 a) With a neat sketch explain the Anderson cycle OTEC plant") merged into one row.
- Q18795 MATCH - snippet shows "b) Explain with a neat sketch the working of liquid dominated Flashed steam Hydrothermal system" with its marks.
- Q18796 MATCH - snippet shows "19 a) What are the different gasifiers used in the conversion of biomass to energy?" with its marks.
- Q18797 MATCH - snippet shows "b) What are the different environmental challenges in biomass processing technologies?"; stored text has the marks inline and a trailing OCR junk "oji".

## 2026-12-21T03:46:56.377179+00:00 - questions 19043-19292

- Checked: 250
- New issues: 64
- Flags: {"junk_text": 6, "merged_text": 48, "missing_answer": 4, "missing_file": 0, "no_figure": 0, "page_fallback": 6, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 19292

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q19043-Q19047, paper-1216/1217):
- Q19043 MATCH - snippet shows "b) Obtain the expressions for volumetric efficiency of an air Compressor in terms of clearance ratio, index of compression and pressure ratio." (line wraps, text matches).
- Q19044 MATCH - snippet shows "11 a) What are the advantages and disadvantages of multistage compression?" with the 4-mark annotation.
- Q19045 MATCH - snippet shows the full geometric-mean proof question; stored "cornpressor" is OCR noise.
- Q19046 PARTIAL - snippet shows only "12 a) Define slip factor and pressure coefficient in centrifugal compressors" plus the "Page 2 of 3" footer; stored question_text merges several following axial/centrifugal compressor questions into one row.
- Q19047 MATCH - snippet shows "1 Suggest three applications of Hall effect sensor in mechatronic systems. (3)"; the stored "Marks" prefix is the marks column.

## 2026-12-21T04:16:55.807215+00:00 - questions 19293-19542

- Checked: 250
- New issues: 62
- Flags: {"junk_text": 4, "merged_text": 47, "missing_answer": 4, "missing_file": 0, "no_figure": 0, "page_fallback": 7, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 19542

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q19293-Q19297, paper-1229):
- Q19293 MATCH - snippet shows the full 16 a) double-pipe counter-flow heat exchanger question (65 kg/min, 50-75 C water, oil 115-70 C, U = 340 W/m2K); stored question_text is heavily OCR-garbled ("aJ", "ratqof", "dpuble", "lrgat", "I l5oC").
- Q19294 MULTIPLE - snippet holds two questions (b) film vs dropwise condensation and 17 a) glass-plate furnace radiation) merged into one row; stored text is the OCR of both.
- Q19295 MULTIPLE - snippet holds two questions (b) Planck's distribution law and 18 a) parallel-plate radiation shield) merged into one row; stored text is the OCR of both.
- Q19296 MATCH - snippet shows "b) Define radiation shape factor. Discuss any five properties of radiation shape factor." (7 marks at the edge); stored text matches.
- Q19297 MATCH - snippet shows "19 a) Explain the dimensionless numbers for forced convection mass transfer" (7 marks); stored text matches.

## 2026-12-21T04:46:55.858347+00:00 - questions 19543-19792

- Checked: 250
- New issues: 75
- Flags: {"junk_text": 7, "merged_text": 50, "missing_answer": 5, "missing_file": 0, "no_figure": 0, "page_fallback": 8, "placeholder_answer": 0, "short_answer": 5}
- Cursor: 19792

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q19543-Q19547, paper-1248):
- Q19543 UNVERIFIED - snippet loaded via view_image but no image content is viewable in this text-only model context; no MATCH/PARTIAL/MULTIPLE/MISMATCH call possible.
- Q19544 UNVERIFIED - same limitation (text-only context).
- Q19545 UNVERIFIED - same limitation (text-only context).
- Q19546 UNVERIFIED - same limitation (text-only context).
- Q19547 UNVERIFIED - same limitation (text-only context).

## 2026-12-21T05:16:56.995273+00:00 - questions 19793-20042

- Checked: 250
- New issues: 64
- Flags: {"junk_text": 11, "merged_text": 34, "missing_answer": 8, "missing_file": 0, "no_figure": 0, "page_fallback": 10, "placeholder_answer": 0, "short_answer": 1}
- Cursor: 20042

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q19794-Q19798, paper-1268):
- Q19794 MULTIPLE - snippet holds both "Define energy management." and "Discuss the significance of electrical load management." merged into one row.
- Q19795 MULTIPLE - same merged snippet; the load-management question shares the crop with the energy-management question.
- Q19796 MISMATCH - snippet is a blank white strip; the energy-efficient-motor features question is not visible.
- Q19797 MATCH - snippet shows "3 Illustrate blow down process in boilers. (5)".
- Q19798 MISMATCH - snippet is a blank white strip; the waste-heat-recovery question is not visible.

## 2026-12-21T05:46:56.907258+00:00 - questions 20043-20292

- Checked: 250
- New issues: 56
- Flags: {"junk_text": 7, "merged_text": 37, "missing_answer": 3, "missing_file": 0, "no_figure": 0, "page_fallback": 9, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 20292

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q20043-Q20047, paper-1282):
- Q20043 MISMATCH - snippet is a blank white strip; the process field bus / Modbus comparison question is not visible.
- Q20044 MISMATCH - snippet is a blank white strip; the DCS redundancy question is not visible.
- Q20045 MISMATCH - snippet is a blank white strip; the centralised vs decentralised control question is not visible.
- Q20046 MISMATCH - snippet is a blank white strip; the operator / engineering interface question is not visible.
- Q20047 MATCH - snippet shows "10 Distinguish the roles of distributed control systems, supervisory control and data acquisition systems and programmable logic controllers in industrial automation. (3)" with the PART B and Module I headings below.

## 2026-12-21T06:16:58.249258+00:00 - questions 20293-20542

- Checked: 250
- New issues: 46
- Flags: {"junk_text": 4, "merged_text": 37, "missing_answer": 1, "missing_file": 0, "no_figure": 0, "page_fallback": 4, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 20542

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q20293-Q20297, paper-1298):
- Q20293 MATCH - snippet shows exactly "Explain the energy management opportunities in electrolytic process?".
- Q20294 PARTIAL - snippet shows "Define boiler system and list down the opportunities to improve the operating"; stored text has OCR typos ("imprgve ihe") and is cut before "efficiency of boiler system", which continues in Q20295.
- Q20295 PARTIAL - snippet shows only the continuation "efficiency of boiler system"; stored text prepends junk ("Hours Marks").
- Q20296 MATCH - snippet shows the full waste-heat-recovery factors question; the stored "(5)" is the marks annotation displaced into the sentence.
- Q20297 PARTIAL - snippet shows the cogeneration principle/benefits question; stored text appends "Define energy audit." from the following row.

## 2026-12-21T06:46:55.984315+00:00 - questions 20543-20792

- Checked: 250
- New issues: 73
- Flags: {"junk_text": 7, "merged_text": 48, "missing_answer": 3, "missing_file": 0, "no_figure": 0, "page_fallback": 15, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 20792

### Visual review

Visual verdicts (sampled Q20543-Q20548, paper-1312):
- Q20543 PARTIAL - snippet shows "What is entropy? Prove that entropy is a property of a system"; stored text keeps only the proof part.
- Q20544 MATCH - snippet matches the degree-of-dryness/wetness question; stored text appends OCR garbage.
- Q20546 MATCH - snippet matches the real-gas equations-of-state question exactly.
- Q20547 PARTIAL - snippet ends at "What is Amagat's Laws of additive volumes?"; stored text adds "Define Gibbs and Helmholtz function." which is question 10's opening (visible in Q20548's snippet).
- Q20548 PARTIAL - stored text is only "Give its significance on chemical reaction."; snippet also shows "Define Gibbs and Helmholtz function."

## 2026-12-21T07:16:56.388488+00:00 - questions 20793-21042

- Checked: 250
- New issues: 55
- Flags: {"junk_text": 7, "merged_text": 38, "missing_answer": 2, "missing_file": 0, "no_figure": 0, "page_fallback": 7, "placeholder_answer": 0, "short_answer": 1}
- Cursor: 21042

### Visual review

Visual verdicts (sampled Q20793-Q20797, paper-1327):
- Q20793 PARTIAL - snippet shows only "weight of 192.2 gm/mol. Calculate its atomic radius"; stored text also prepends the crystallization sub-question from the next row.
- Q20794 PARTIAL - snippet shows "2 a) Explain the mechanism of crystallization in pure metals. What factors favour fine grain size? (6)"; stored text merges several other questions and omits the crystallization part.
- Q20795 MULTIPLE - snippet merges "b) Describe the procedure for metallographic specimen preparation?" with "Name any two etchants. (8)"; stored text keeps only the etchants question.
- Q20796 MATCH - snippet shows exactly "5 a) Justify the need of Heat treatment processes for metals. Explain with neat sketch TTT diagram for heat treatment of steel. (8)".
- Q20797 MATCH - snippet shows exactly "b) What is critical cooling rate? (2)".

## 2026-12-21T07:46:58.225116+00:00 - questions 21043-21292

- Checked: 250
- New issues: 59
- Flags: {"junk_text": 7, "merged_text": 44, "missing_answer": 0, "missing_file": 0, "no_figure": 0, "page_fallback": 7, "placeholder_answer": 0, "short_answer": 1}
- Cursor: 21292

### Visual review

Visual verdicts (sampled Q21043-Q21047, paper-1345):
- Q21043 PARTIAL - snippet shows "Define a thermodynamic system. Explain the significance of the state postulate."; stored text also appends "What is a quasi-static process?", which is the opening of Q21044's snippet.
- Q21044 MULTIPLE - snippet shows "What is a quasi-static process? Why it is considered to be important?"; stored text keeps only the second question.
- Q21045 PARTIAL - snippet shows only "Give the comparison between work and heat."; stored text also appends "Define a flow energy.", which is the opening of Q21046's snippet.
- Q21046 MULTIPLE - snippet shows "Define a flow energy. Write the equations for the total energy of a non-flowing fluid and a flowing fluid."; stored text keeps only the equations part.
- Q21047 MATCH - snippet shows the full Clausius statement / heat-work conversion question, matching stored text.

## 2026-12-21T08:16:56.959442+00:00 - questions 21293-21542

- Checked: 250
- New issues: 61
- Flags: {"junk_text": 8, "merged_text": 42, "missing_answer": 2, "missing_file": 0, "no_figure": 0, "page_fallback": 9, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 21542

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q21293-Q21297, paper-1363):
- Q21293 PARTIAL - snippet shows only "3 Bring out the difference between consensus and controversy."; the stored text's opening "Define courage." is not visible.
- Q21294 MATCH - snippet shows "4 List out different types of inquiries which can be adopted to resolve moral issues."; the stored question_text is truncated after "adopted issues.".
- Q21295 MATCH - snippet shows "5 How does learning from the past help an engineer to correct the mistakes in the process of designing? (3)".
- Q21296 MATCH - snippet shows "6 What are the advantages of codes of ethics? (3)".
- Q21297 MATCH - snippet shows "7 Explain conflicts of interests with an example. (3)".

## 2026-12-21T08:46:58.843406+00:00 - questions 21543-21792

- Checked: 250
- New issues: 46
- Flags: {"junk_text": 3, "merged_text": 39, "missing_answer": 1, "missing_file": 0, "no_figure": 0, "page_fallback": 3, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 21792

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q21543-Q21547, paper-1379):
- Q21543 MATCH - snippet shows "1 What types of stresses are induced in shafts?" matching the stored question_text.
- Q21544 MISMATCH - snippet is a blank white strip; the connecting-rod manufacturing-method question is not visible.
- Q21545 MATCH - snippet shows "3 Why are clutches usually designed on the basis of uniform wear?" matching the stored text.
- Q21546 MATCH - snippet shows "4 What is a differential band brake?" matching the stored text.
- Q21547 MISMATCH - snippet is a blank white strip; the desirable-lubricant-properties question is not visible.

## 2026-12-21T09:16:55.769377+00:00 - questions 21793-22042

- Checked: 250
- New issues: 43
- Flags: {"junk_text": 5, "merged_text": 31, "missing_answer": 1, "missing_file": 0, "no_figure": 0, "page_fallback": 6, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 22042

### Visual review

Visual verdicts (sampled Q21793-Q21797, paper-1393):
- Q21793 MATCH - snippet shows "b) The autocorrelation function of a random telegraph signal process ... R(t) = 9e^-2a|t|. Find the corresponding power spectral density function and power of the process. PART C"; stored text garbles the formula as "9e-2ofrl".
- Q21794 MULTIPLE - snippet merges "7 a) The tpm of a Markov chain ... (a) Probability distribution after one step (b) steady state distribution" with "b) The tpm of a Markov chain with states 1,2,3 ... Find (i) P(X2) = 3 (ii) P(X2 = 2, X3 = 3, X1 = 3, X0 = 2)"; stored text merges both with garbled matrices.
- Q21795 MATCH - snippet shows "c) Suppose that customers arrive ... Poisson process ... 2 minutes (a) exactly 4 customers arrive (b) more than 4 customers arrive"; stored text has OCR typos ("anive", missing "4" in part b).
- Q21796 MATCH - snippet shows "8 a) Evaluate integral 1 to 2 dx/x using Simpson's 1/3 rule. (Take h = 0.25)"; stored text is badly OCR-garbled ("Evaluate f, g uring Simpson's | rule").
- Q21797 MATCH - snippet shows "b) Use Runge-Kutta method of order 4 ... x = 0.2 for y' = x - y^2, y(0) = 1. (Take h = 0.2)"; stored text is OCR-degraded but the same question.

## 2026-12-21T09:46:56.671381+00:00 - questions 22043-22292

- Checked: 250
- New issues: 68
- Flags: {"junk_text": 6, "merged_text": 41, "missing_answer": 9, "missing_file": 0, "no_figure": 0, "page_fallback": 12, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 22292

### Visual review

Visual verdicts (sampled Q22043-Q22047, paper-1408/1409):
- Q22043 MATCH - compressible-flow visualisation techniques question matches; the snippet carries the "(10)" marks annotation.
- Q22044 MATCH - open-type and closed-type wind tunnel question matches ("14 a)", "(6)").
- Q22045 MATCH - hot-wire anemometer constant-current vs constant-temperature question matches; trailing "****" is the paper's end marker.
- Q22046 MATCH - junk entry: snippet is the page footer "Page 2 of 2" and the stored text is its OCR ("Page 2 ofZ"); not a real question.
- Q22047 MATCH - "Write any three uses of slotter machine." matches.

## 2026-12-21T10:16:57.595806+00:00 - questions 22293-22542

- Checked: 250
- New issues: 53
- Flags: {"junk_text": 4, "merged_text": 37, "missing_answer": 5, "missing_file": 0, "no_figure": 0, "page_fallback": 5, "placeholder_answer": 0, "short_answer": 2}
- Cursor: 22542

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q22293-Q22297, paper-1425/1426):
- Q22293 PARTIAL - snippet shows "b) What is the purpose of inline functions in C++? Write the syntax for creating an inline function. Also give any four reasons that the compiler may reject the request for inlining. (5)"; stored question_text drops the first sub-question.
- Q22294 MATCH - snippet shows "8 a) Write a C++ program to search a given number in an array (5)".
- Q22295 MULTIPLE - snippet holds "b) Discuss multiple inheritance giving its syntax and an example. (5)" plus PART C questions 9-12 (error terms, Gauss-Seidel, Aitken's method, parabola fit, correlation, Laplace mesh); stored question_text is the merged blob of them all.
- Q22296 MATCH - snippet shows "1 Define 'respect for others'. (3)".
- Q22297 MATCH - snippet shows "2 Describe 'Living peacefully'. (3)"; stored text has an OCR comma after "peacefully".

## 2026-12-21T10:46:56.493386+00:00 - questions 22543-22792

- Checked: 250
- New issues: 60
- Flags: {"junk_text": 4, "merged_text": 49, "missing_answer": 2, "missing_file": 0, "no_figure": 0, "page_fallback": 4, "placeholder_answer": 0, "short_answer": 1}
- Cursor: 22792

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q22543-Q22547, paper-1445):
- Q22543 MATCH - snippet shows "10 Explain the describing function analysis of non-linear systems." plus the PART B heading.
- Q22544 MATCH - Routh's stability criterion question with both polynomials i) S³+6S²+4S+100=0 ii) S⁵+S⁴+2S³+2S²+15=0; stored text is OCR-mangled ("|5" for 15).
- Q22545 PARTIAL - snippet shows only b) first-order time response with unit step input and the start of the unity-feedback 16/(S(S²+4S+13)) question; the stored text merges the root-locus and Bode/stability questions from later rows.
- Q22546 MATCH - snippet shows "17 a) Obtain the state space representation of d³y/dt³ + 6 d²y/dt² + 11 dy/dt + 10y = 8u(t)"; stored question_text is OCR junk.
- Q22547 MATCH - snippet shows "b) Which are the canonical forms for parallel decomposition? Using any one canonical form method, generate the state model for Y(S)/U(S) = (S+3)/(S²+3S+2)".

## 2026-12-21T11:16:57.220936+00:00 - questions 22793-23042

- Checked: 250
- New issues: 59
- Flags: {"junk_text": 3, "merged_text": 50, "missing_answer": 4, "missing_file": 0, "no_figure": 0, "page_fallback": 2, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 23042

### Visual review

Visual verdicts (sampled Q22793-Q22797, paper-1463):
- Q22793 MATCH - snippet shows "GF(2³). Represent it in power, polynomial and tuple form." and b) "Given the generator matrix of a systematic Linear Block Code as,"; stored "GF(23)" is OCR.
- Q22794 MATCH - snippet shows (i) error correction capability and (ii) standard array / decode r = [111110]; stored "Conistruct" is OCR.
- Q22795 MATCH - snippet shows both 16 a) modulo-7 field question and b) syndrome lookup table with the parity matrix; stored text flattens the matrix.
- Q22796 PARTIAL - snippet shows only 17 a) cyclic-code question; the stored "Write short note on BCH code..." part is not visible.
- Q22797 PARTIAL - snippet shows only 18 a) received-vector error correction / decoder circuit; the stored "Explain in detail..." encoding-procedure part is not visible.

## 2026-12-21T11:46:56.140144+00:00 - questions 23043-23292

- Checked: 250
- New issues: 78
- Flags: {"junk_text": 3, "merged_text": 64, "missing_answer": 4, "missing_file": 0, "no_figure": 0, "page_fallback": 7, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 23292

### Visual review

Visual verdicts (sampled Q23043-Q23047, paper-1475):
- Q23043 MATCH - snippet shows "With the help of an example point out the difference between assignment and equality operator in C" matching the stored text.
- Q23044 MATCH - snippet shows "Write a C program to find the sum of digits of a number".
- Q23045 MATCH - snippet shows "Point out the differences between structure and union".
- Q23046 MATCH - snippet shows "Write down a C program to find the length of a string without using string handling function".
- Q23047 MATCH - snippet shows "Explain the concept of recursion with an example".

## 2026-12-21T12:16:56.903534+00:00 - questions 23293-23542

- Checked: 250
- New issues: 70
- Flags: {"junk_text": 2, "merged_text": 63, "missing_answer": 2, "missing_file": 0, "no_figure": 0, "page_fallback": 3, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 23542

### Visual review

Visual verdicts (sampled Q23293-Q23297, paper-1485/1486):
- Q23293 MATCH - snippet shows "b. A solid shaft of 80mm diameter is transmitting 100kW power at 200rpm." with marks "10"; stored text matches.
- Q23294 MATCH - snippet shows the maximum shear stress / angle of twist question for 6m with modulus 8x10⁴ N/mm²; stored "8x10*N/mm?," is OCR garble.
- Q23295 MATCH - snippet shows "Define plane stress and plane strain? Give an example for both the conditions."
- Q23296 MATCH - snippet shows the direction cosines of a plane / Cauchy's stress equations question.
- Q23297 MATCH - snippet shows "Define the following terms (a) Longitudinal Strain, (b) Lateral Strain and (c)" matching the stored truncated text.

## 2026-12-21T12:46:56.660792+00:00 - questions 23543-23792

- Checked: 250
- New issues: 75
- Flags: {"junk_text": 3, "merged_text": 61, "missing_answer": 5, "missing_file": 0, "no_figure": 0, "page_fallback": 6, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 23792

### Visual review

Visual verdicts (sampled Q23543-Q23547, paper-1498):
- Q23543 PARTIAL - snippet shows only "11 a) Explain the anatomy of a robotic manipulator with a neat diagram. (7)"; the stored text's second half (types of end effectors and their selection) is not visible.
- Q23544 MATCH - "12 a) Explain how degrees of freedom influence the complexity of tasks a robotic manipulator can perform, with examples. (6)" matches.
- Q23545 MATCH - "b) Describe how PPP, RPP, RRP, and RRR robot configurations differ in structure and movement capabilities. (8)" matches; the crop also carries the "Module II" heading and "Page 1 of 2" footer.
- Q23546 MATCH - "13 a) Discuss position and velocity sensors used in robotics." matches.
- Q23547 PARTIAL - snippet shows only "b) Describe the working of a PID (Proportional-Integral-Derivative) control system. (6)" plus "OR"; the stored second half (important characteristics of sensors used in robotics) is not visible.

## 2026-12-21T13:16:57.947786+00:00 - questions 23793-24042

- Checked: 250
- New issues: 53
- Flags: {"junk_text": 3, "merged_text": 41, "missing_answer": 6, "missing_file": 0, "no_figure": 0, "page_fallback": 2, "placeholder_answer": 1, "short_answer": 0}
- Cursor: 24042

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q23793-Q23797, paper-1509):
- Q23793 MATCH - snippet shows "3 State three process parameters influencing material removal in abrasive jet micro machining." matching the stored question_text.
- Q23794 MATCH - snippet shows "4 Write any three advantages of micro moulding over traditional moulding. (3)".
- Q23795 MATCH - snippet shows "5 Describe the role of carbonyl iron particles in magnetorheological finishing. (3)".
- Q23796 MATCH - snippet shows "6 Differentiate elastic emission machining from conventional polishing methods. (3)".
- Q23797 MATCH - snippet shows "7 State the principle of chemical vapour deposition (CVD) for diamond films."

## 2026-12-21T13:46:57.746625+00:00 - questions 24043-24292

- Checked: 250
- New issues: 67
- Flags: {"junk_text": 0, "merged_text": 60, "missing_answer": 3, "missing_file": 0, "no_figure": 0, "page_fallback": 4, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 24292

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q24043-Q24047, paper-1520):
- Q24043 PARTIAL - snippet shows only "Explain the different types of linked list. Explain the advantages of linked list over arrays."; the stored text also includes the singly-linked-list algorithms and the stack push/pop question.
- Q24044 MATCH - infix-to-postfix expression question matches; the "Module III" heading follows it.
- Q24045 MATCH - inorder/preorder/postorder recursive traversal question matches.
- Q24046 MATCH - expression-tree definition and construction question matches; trailing "OR" is the paper's separator.
- Q24047 MATCH - graph-representation advantages/disadvantages question matches.

## 2026-12-21T14:16:56.777468+00:00 - questions 24293-24542

- Checked: 250
- New issues: 79
- Flags: {"junk_text": 0, "merged_text": 76, "missing_answer": 1, "missing_file": 0, "no_figure": 0, "page_fallback": 2, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 24542

### Visual review

Visual verdicts (sampled Q24293-Q24297, paper-1531/1532):
- Q24293 MATCH - snippet shows "20 a) Explain the terms dynamic range, resolution and linearity with reference to sensors." and "b) Explain the working of Heading sensors and vision sensors." with their marks; stored text combines the a)/b) parts.
- Q24294 MATCH - classical vs statistical thermodynamics comparison question matches.
- Q24295 MATCH - quasi-equilibrium process question matches.
- Q24296 MATCH - free-expansion zero-work-transfer question matches.
- Q24297 MATCH - isolated-system internal-energy proof question matches.

## 2026-12-21T14:46:57.157004+00:00 - questions 24543-24792

- Checked: 250
- New issues: 77
- Flags: {"junk_text": 1, "merged_text": 63, "missing_answer": 6, "missing_file": 0, "no_figure": 0, "page_fallback": 7, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 24792

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q24543-Q24548, paper-1543):
- Q24543 MATCH - snippet shows the full differential band brake question (225° angle of contact, 350 mm drum, 350 N-m torque, μ=0.3); stored "2250" is OCR for 225°.
- Q24544 MATCH - snippet shows "a) The necessary force F, for clockwise and anti-clockwise rotation of the drum."
- Q24545 MATCH - snippet shows "b) The value of OA for the brake to be self-locking, when the drum rotates clockwise." plus the brake figure.
- Q24547 MATCH - snippet shows the full bearing-selection question including "8 hours per day", which the stored text drops ("works for hours per day").
- Q24548 MATCH - snippet shows the complete hydrodynamic-bearing data question; the stored text repeats "(ii)" where the paper has "(iii)".

## 2026-12-21T15:16:56.681939+00:00 - questions 24793-25042

- Checked: 250
- New issues: 85
- Flags: {"junk_text": 2, "merged_text": 76, "missing_answer": 3, "missing_file": 0, "no_figure": 0, "page_fallback": 4, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 25042

### Visual review

Visual verdicts (sampled Q24793-Q24797, paper-1554):
- Q24793 MATCH - snippet shows "b) Discuss the suitable levels of training for construction workers." matching the stored question_text.
- Q24794 PARTIAL - snippet shows only the inventory-management question; the stored text also appends "Briefly explain Over manning and its effects.", which is not visible.
- Q24795 PARTIAL - snippet shows only 17 a) e-tendering and b) M Book; the stored text also merges the NPV/IRR and EMD/Security Deposit questions.
- Q24796 MATCH - snippet shows "19 a) What is financial statement analysis? Discuss the three main financial statements."
- Q24797 MATCH - snippet shows "b) Analyse the important benefits of the following: 1) Fund Flow Analysis 2) Financial Ratio Analysis"

## 2026-12-21T15:46:56.760184+00:00 - questions 25043-25292

- Checked: 250
- New issues: 71
- Flags: {"junk_text": 2, "merged_text": 60, "missing_answer": 5, "missing_file": 0, "no_figure": 0, "page_fallback": 4, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 25292

### Visual review

Visual verdicts (sampled Q25043-Q25047, paper-1566):
- Q25043 MATCH - differential amplifier common/difference mode gain question matches; V1/V2 subscripts render correctly.
- Q25044 MATCH - half-wave rectifier low-signal question matches.
- Q25045 MATCH - "Find the output voltage for the circuit shown in figure" matches, and the snippet includes the op-amp circuit with 2V/4V inputs and 1k/1k/4k/6k resistors.
- Q25046 MATCH - RC phase shift oscillator 2kHz design question matches.
- Q25047 MATCH - second-order Butterworth high-pass filter question matches; the snippet shows fL=2kHz while the stored text has a stray minus ("fL=-2kHz").

## 2026-12-21T16:16:57.055895+00:00 - questions 25293-25542

- Checked: 250
- New issues: 72
- Flags: {"junk_text": 1, "merged_text": 61, "missing_answer": 3, "missing_file": 0, "no_figure": 0, "page_fallback": 5, "placeholder_answer": 1, "short_answer": 1}
- Cursor: 25542

### Visual review

Visual verdicts (sampled Q25293-Q25297, paper-1577):
- Q25293 MATCH - snippet shows "State Bayes theorem and illustrate it with an example." with question number 4 and marks 3.
- Q25294 MATCH - PCA definition / largest-variance eigenvalue question text matches.
- Q25295 MATCH - kernel-trick motivation question matches.
- Q25296 MATCH - precision/recall/accuracy/f-measure balls question matches in full.
- Q25297 MATCH - "Difference between MLE & MAP." matches.

## 2026-12-21T16:46:58.481708+00:00 - questions 25543-25792

- Checked: 250
- New issues: 75
- Flags: {"junk_text": 6, "merged_text": 53, "missing_answer": 9, "missing_file": 0, "no_figure": 0, "page_fallback": 7, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 25792

### Visual review

Visual verdicts (sampled Q25543-Q25547, paper-1589):
- Q25543 MULTIPLE - snippet holds two separate items joined by OR: "b) Explain the process of synchronizing renewable energy systems with the grid." and "18 a) Discuss various power quality management strategies in renewable energy-based power systems"; stored question_text merges both.
- Q25544 MATCH - snippet shows the transient-response question for PV and WECS integration plus "Module V"; stored text only differs by OCR noise ("thie", "Moduie").
- Q25545 MATCH - "19 a) Describe the concept, operating principles, and models of smart-grid components."
- Q25546 MATCH - "b) Explain the hardware architecture and working principles of smart meters." (the snippet also shows the following OR marker).
- Q25547 MATCH - "20 a) Explain the working and importance of Supervisory Control and Data Acquisition (SCADA) in power distribution. (8)"; stored text has OCR artifacts but the same content.

## 2026-12-21T17:16:56.862888+00:00 - questions 25793-26042

- Checked: 250
- New issues: 73
- Flags: {"junk_text": 2, "merged_text": 62, "missing_answer": 5, "missing_file": 0, "no_figure": 0, "page_fallback": 4, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 26042

### Visual review

Visual verdicts (sampled Q25793-Q25797, paper-1600/1601):
- Q25793 PARTIAL - snippet shows only "17 a) Explain the assembler directives and data types in 8051 Microcontroller with suitable examples."; the stored text's square-wave ALP part (Port 1.5, XTAL 11.05 MHz) is not visible.
- Q25794 PARTIAL - snippet shows only "18 a) Explain the addressing modes of 8051 Microcontroller with suitable examples."; the stored 8-bit addition ALP question is not visible.
- Q25795 PARTIAL - snippet shows only "19 a) With XTAL = 11.0592 MHz, find the TH1 value needed to have the following baud rates. (a) 9600 (b) 2400 (c) 1200 (d)4800"; the stored serial letter-transfer program is merged in and not visible.
- Q25796 PARTIAL - snippet shows only "20 a) Write an 8051 C program to send values 00-FF to port P1."; the stored timer-control-logic question is not visible.
- Q25797 MATCH - snippet shows "What is Artificial Intelligence? What are the foundations of AI." matching the stored text (stored "Al" is OCR for AI; leading "I" is the question number).

## 2026-12-21T17:46:56.555809+00:00 - questions 26043-26292

- Checked: 250
- New issues: 57
- Flags: {"junk_text": 0, "merged_text": 53, "missing_answer": 3, "missing_file": 0, "no_figure": 0, "page_fallback": 1, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 26292

### Visual review

Visual verdicts (sampled Q26043-Q26047, paper-1612):
- Q26043 MATCH - snippet shows "State the assumptions made in pure bending" (question 5, 3 marks).
- Q26044 MATCH - snippet shows "Define torsional rigidity?" (question 6).
- Q26045 MATCH - snippet shows "Explain strain energy and complementary strain energy with figures" (question 7).
- Q26046 MATCH - snippet shows "Define Maxwell's Reciprocal theorem" (question 8); the stored question_text only lacks the spaces.
- Q26047 MATCH - snippet shows "State the Assumptions Made in the Euler's Column Theory" (question 9).

## 2026-12-21T18:16:59.789557+00:00 - questions 26293-26542

- Checked: 250
- New issues: 68
- Flags: {"junk_text": 1, "merged_text": 56, "missing_answer": 6, "missing_file": 0, "no_figure": 0, "page_fallback": 5, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 26542

### Visual review

Visual verdicts (sampled Q26293-Q26297, paper-1623):
- Q26293 MATCH - tensile-stress question on the 2 cm x 3 cm steel bar matches the stored text exactly.
- Q26294 MATCH - "12 a) Explain the procedure for constructing Mohr's circle with an example. (7)" matches.
- Q26295 MATCH - the point-P principal-stresses question matches; stored text is OCR-garbled (σ/τ misread as O/t and τxz = 1 dropped).
- Q26296 MATCH - steel-rod thermal-stress question matches up to "If".
- Q26297 PARTIAL - snippet is only the continuation line "a) the ends do not yield" of Q26296's question; no stem of its own (same question split across Q26296/Q26297).

## 2026-12-21T18:46:56.866352+00:00 - questions 26543-26792

- Checked: 250
- New issues: 94
- Flags: {"junk_text": 2, "merged_text": 68, "missing_answer": 4, "missing_file": 0, "no_figure": 0, "page_fallback": 20, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 26792

### Visual review

Visual verdicts (sampled Q26543-Q26547, paper-1634):
- Q26543 MATCH - all three parts (polymorphism/allotropy, Miller-indices procedure with the four index sets, crystallization mechanism) are shown; "Module 2" follows.
- Q26544 MULTIPLE - snippet holds two questions (13 a/b and 14 a/b) merged into one row.
- Q26545 MATCH - phase-diagram question with tie-lines/eutectic point and the Fe-Fe3C invariant-reaction part matches.
- Q26546 MATCH - full heat-treatment question (need/stages plus hardening/normalizing/annealing/martempering with microstructure, critical temperatures, cooling methods); the snippet shows the page footer, not the stored trailing paper code.
- Q26547 MATCH - copper alloys, MMC and structural composites question matches in full.

## 2026-12-21T19:16:56.837501+00:00 - questions 26793-27042

- Checked: 250
- New issues: 292
- Flags: {"junk_text": 1, "merged_text": 56, "missing_answer": 2, "missing_file": 0, "no_figure": 0, "page_fallback": 233, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 27042

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q26822, Q26833, Q26843, Q26869, Q26874; paper-1648/1649/1651):
- Q26822 MULTIPLE - full page 1 of 3 (MET203) holding questions 3-12 and PART B 11 a)/b), 12 a); stored text is only Q3 ("Define following with examples a) streamlines b) stream tube c) path lines").
- Q26833 MULTIPLE - page 2 of 3 holding 14 a)/b), 15 a) Euler derivation + Bernoulli, 15 b) orifice meter, 16 a) venturimeter and 16 b) SG-0.8 venturimeter; stored question_text merges 15 a) through 16 b).
- Q26843 MISMATCH - snippet is a blank strip showing only the "Page 1 of 2" footer; the SCR V-I characteristics question is not visible.
- Q26869 MULTIPLE - full MET201 page 1 of 3; stored text is Q1 (displacement field U, rectangular strain components at P(1,0,2)), but the crop holds questions 1-13.
- Q26874 MULTIPLE - same MET201 page; stored text is Q5 (shearing stress 40 N/mm2, torque 20000 Nm, maximum diameter), but the crop holds questions 1-13.

## 2026-12-21T19:46:59.242764+00:00 - questions 27043-27300

- Checked: 250
- New issues: 274
- Flags: {"junk_text": 0, "merged_text": 57, "missing_answer": 7, "missing_file": 0, "no_figure": 33, "page_fallback": 176, "placeholder_answer": 0, "short_answer": 1}
- Cursor: 27300

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q27049, Q27064, Q27076, Q27088, Q27089; paper-1658/1659/1660):
- Q27049 MULTIPLE - snippet is a full paper page (Modules IV/V) holding questions 17-19; the target expression "a * (a + b) + c" is part of 18 a), and the stored text is only the fragment "3-address code. a* (a+b)+c".
- Q27064 MISMATCH - snippet is a blank page showing only "Page 1 of 5"; the series-RC 5uF question is not visible.
- Q27076 MISMATCH - snippet holds a DC RLC question, 15 a) Laplace mesh-current question and b) current through -j1 ohm; the series-RC AC source derivation question is not visible.
- Q27088 MISMATCH - snippet shows only "u(0,y) = 8e^-3y" with the Module 2 heading and "Page 1 of 3"; the d'Alembert string-deflection question is not visible.
- Q27089 MISMATCH - same snippet as Q27088 ("u(0,y) = 8e^-3y", Module 2, Page 1 of 3); the harmonic-function question is not visible.

## 2026-12-21T20:16:56.329517+00:00 - questions 27301-27402

- Checked: 89
- New issues: 61
- Flags: {"junk_text": 0, "merged_text": 28, "missing_answer": 0, "missing_file": 0, "no_figure": 22, "page_fallback": 0, "placeholder_answer": 0, "short_answer": 11}
- Cursor: 27402

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q27328-Q27332, paper-196/203/204/237):
- Q27328 MULTIPLE - snippet holds 6 a) joint-density question and 6 b) the target PSD question (ω²+9)/(ω⁴+5ω²+4) "Find the autocorrelation function and power of the process"; stored text garbles the fraction as "dr+s_z+4".
- Q27329 PARTIAL - snippet shows the preceding 9 b) arch-dam question, "OR" and only the clipped top line of "10 a) Explain side channel spillways and syphon spillways with neat sketches", cut at the bottom edge.
- Q27330 MULTIPLE - the target ₹20,00,000 straight-line depreciation question is fully present, but the snippet also holds the tail of the previous c) sinking-fund question.
- Q27331 MISMATCH - snippet shows 15 b) linear mapping φ: R³→R⁴ (transformation matrix, rank, kernel and image); the matrix-inverse question is not visible.
- Q27332 MISMATCH - snippet shows 13 a) orthogonal projection of y=(1,2,3) onto span{u1,u2}; the singular value decomposition question is not visible.

## 2026-12-21T20:46:56.526634+00:00 - questions 1-292

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 1, "merged_text": 76, "missing_answer": 4, "missing_file": 0, "no_figure": 0, "page_fallback": 3, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 292 (wrapped)

### Visual review

Visual verdicts (sampled Q1-Q5, paper-1):
- Q1 MATCH - snippet shows "List any six uses of computer networks."; the stored text's leading "Marks" is the marks column.
- Q2 MATCH - Differential Manchester waveform question text matches.
- Q3 MATCH - Hamming code relationship / redundant-bits question text matches.
- Q4 MATCH - HDLC frame structure question text matches.
- Q5 MATCH - Optimality Principle / sink tree question text matches.

## 2026-12-21T21:16:56.680692+00:00 - questions 293-542

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 0, "merged_text": 85, "missing_answer": 2, "missing_file": 0, "no_figure": 0, "page_fallback": 1, "placeholder_answer": 0, "short_answer": 1}
- Cursor: 542

### Visual review

Visual verdicts (sampled Q293-Q297, paper-21):
- Q293 MULTIPLE - snippet holds two questions ("b) Explain Lamport's mutual exclusion algorithm in detail." and "17 a) Explain about Lamport's Bakery Algorithm.") merged into one row.
- Q294 MATCH - failure-recovery issues question matches; trailing "OR" is the paper's separator.
- Q295 MATCH - uncoordinated vs coordinated checkpointing question text matches.
- Q296 MATCH - rollback-recovery message-types question matches; "Module V" heading follows it.
- Q297 MATCH - consensus-algorithm assumptions question text matches.

## 2026-12-21T21:46:56.464051+00:00 - questions 543-792

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 6, "merged_text": 73, "missing_answer": 7, "missing_file": 0, "no_figure": 0, "page_fallback": 6, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 792

### Visual review

Visual verdicts (sampled Q543-Q547, paper-39):
- Q543 MATCH - PCA question with the data table; the stored question_text flattens the table and drops its numeric values (X: 2, 3, 7; y: 11, 14, 26).
- Q544 MATCH - Euclidean/Manhattan distance question matches; snippet also shows the "Module V" heading.
- Q545 MATCH - classifier FPR/TPR question text matches.
- Q546 MATCH - confusion matrix / ROC question matches; trailing "OR" is the paper's separator.
- Q547 MATCH - high-bias/low-variance interpretation question text matches.

## 2026-12-21T22:16:57.171270+00:00 - questions 793-1042

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 7, "merged_text": 31, "missing_answer": 5, "missing_file": 0, "no_figure": 0, "page_fallback": 7, "placeholder_answer": 0, "short_answer": 2}
- Cursor: 1042

### Visual review

Visual verdicts (sampled Q793-Q798):
- Q793 MATCH - snippet shows "b) What are the different access methods of files? How are they implemented?"; remainder of the page is blank (last page of paper).
- Q795 MATCH - "Write any three differences between 8086 and 8088 microprocessors." matches.
- Q796 MATCH - 8086 signals question with i) RESET ii) HOLD iii) LOCK matches.
- Q797 MATCH - snippet shows the full factorial program question ending "stored at location 5000H."; the stored question_text is truncated after "location".
- Q798 MATCH - assembler directives question; snippet lists i) PROC ii) OFFSET iii) DB (stored text repeats "ii)" before DB).

## 2026-12-21T22:46:58.660568+00:00 - questions 1043-1292

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 4, "merged_text": 47, "missing_answer": 2, "missing_file": 0, "no_figure": 0, "page_fallback": 5, "placeholder_answer": 0, "short_answer": 4}
- Cursor: 1292

### Visual review

Visual verdicts (sampled Q1043-Q1047, paper-65):
- Q1043 MULTIPLE - snippet holds two questions ("Define the integrity constraints in the given relation." and "State the assumptions used.") merged into one row.
- Q1044 MATCH - E-R diagram for the relational-database design question is present with its text.
- Q1045 MISMATCH - snippet is a bad crop; only a fragment ("Is Toui.") is visible and the "What is Big Data?" question is not shown.
- Q1046 MISMATCH - snippet shows "17 a) What is Big Data:" (Q1045's question), not the significance-of-Big-Data question.
- Q1047 MISMATCH - snippet shows "b) What is the significance of Big Data in current data management scenarios?" (Q1046's question), not the traditional-data-sources question.

## 2026-12-21T23:16:59.228865+00:00 - questions 1293-1542

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 3, "merged_text": 34, "missing_answer": 3, "missing_file": 0, "no_figure": 0, "page_fallback": 4, "placeholder_answer": 0, "short_answer": 6}
- Cursor: 1542

### Visual review

Visual verdicts (sampled Q1293-Q1297, papers 81-82):
- Q1293 MATCH - cable tensions for a cable under concentrated loads question text matches.
- Q1294 MATCH - expression for cable length under a uniformly distributed load matches.
- Q1295 MATCH - Eddy's Theorem statement with sketch application matches.
- Q1296 MATCH - full question text matches; the crop also carries the PART B/Module-1 header and the first line of Q11.
- Q1297 MATCH - "12 a) Write a short note on embodied carbon." matches.

## 2026-12-21T23:47:00.108571+00:00 - questions 1543-1792

- Checked: 250
- New issues: 2
- Flags: {"junk_text": 5, "merged_text": 36, "missing_answer": 3, "missing_file": 0, "no_figure": 0, "page_fallback": 10, "placeholder_answer": 0, "short_answer": 9}
- Cursor: 1792

### Visual review

Visual verdicts (sampled Q1543-Q1547, paper-100):
- Q1543 MATCH - "Enlist the basic requirements for maintaining a healthy environment." matches.
- Q1544 MATCH - suspended particulate matters question matches (paper shows "(5)" marks).
- Q1545 MATCH - photochemical smog formation/impacts question matches.
- Q1546 MATCH - stack gases at the sea coast day/night question matches (wrapped across two lines).
- Q1547 MISMATCH - snippet shows "What is meant by biogeochemical cycling of materials? Give the various stages of nitrogen cycle." (the Q1548 question), not the ecosystem question.

## 2026-12-22T00:16:56.585604+00:00 - questions 1793-2042

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 4, "merged_text": 47, "missing_answer": 1, "missing_file": 0, "no_figure": 0, "page_fallback": 4, "placeholder_answer": 0, "short_answer": 1}
- Cursor: 2042

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q1793-Q1797, paper-114/115):
- Q1793 MATCH - snippet shows "b) Explain the concept of biological databases."; remainder is the page footer "Page 4 of 4".
- Q1794 MATCH - snippet shows "Let X be a discrete random variable with mean 10 and variance 25. Find the positive" (the stored text is fully present; the trailing fragment is the start of the continuation stored as Q1795).
- Q1795 PARTIAL - snippet shows only the continuation "values of α and β such that Y = αX − β has mean 0 and variance 1." with no question number or "Find the positive" lead-in; same question split across Q1794/Q1795.
- Q1796 MATCH - snippet shows "b) Derive the mean and variance of a Poisson Distribution.".
- Q1797 MATCH - full question including the piecewise PDF f(x) is visible; the stored question_text is OCR-garbled.

## 2026-12-22T00:46:56.900883+00:00 - questions 2043-2292

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 11, "merged_text": 53, "missing_answer": 9, "missing_file": 0, "no_figure": 0, "page_fallback": 15, "placeholder_answer": 0, "short_answer": 10}
- Cursor: 2292

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q2043-Q2047, paper-129/130):
- Q2043 MATCH - snippet shows "b) Using Gauss Quadrature formula, compute ∫₁² 1/(1+x²) dx for n = 3" with the Gauss points and weights; the stored text is OCR-garbled ("euadrature", "#dx").
- Q2044 MATCH - snippet shows "1 a) With the help of a neat sketch, explain the characteristics of sound wave. (5)"; the stored text carries a stray "Marks" prefix.
- Q2045 PARTIAL - snippet shows only "b) Explain the inverse square law of sound. Examine velocity of sound in different media. (5)"; the stored text merges in an additional "Explain pure tone." and part c) "Explain sound intensity and its different units.".
- Q2046 MULTIPLE - snippet spans part c) "Explain sound intensity and its different units. How do you relate the different units?", "2 a) Discuss the audibility range of humans with a neat labelled sketch. (4)" and "b) Using graphs, explain the free field and reverberant field behaviour of sound. (6)"; the stored text is a merged blob missing the c) label.
- Q2047 MULTIPLE - snippet spans "Also, explain the unit of 1 Sabine.", "c) Explain reverberation time and its measurement. (5)" and "3 a) Explain the any four considerations for the acoustic design of an auditorium. (4)"; the stored text is a merged blob that also includes "b) Discuss Transmission loss." not visible in the snippet.

## 2026-12-22T01:16:58.408041+00:00 - questions 2293-2542

- Checked: 250
- New issues: 1
- Flags: {"junk_text": 11, "merged_text": 44, "missing_answer": 7, "missing_file": 0, "no_figure": 0, "page_fallback": 13, "placeholder_answer": 0, "short_answer": 2}
- Cursor: 2542

### Visual review

Visual verdicts (sampled Q2293-Q2297, paper-148/149):
- Q2293 MATCH - full traverse-survey question present; the stored text's "1000m (10)" is the OCR of the 10-mark annotation, not a missing phrase.
- Q2294 MATCH - "b) Explain consecutive co-ordinates and independent co-ordinates." matches; snippet also shows the PART B heading.
- Q2295 MULTIPLE - snippet holds several questions (1 a/b/c and 2 a/b) merged into one row.
- Q2296 MULTIPLE - snippet is the continuation of 2 b) plus 3 a) and the start of 3 b), merged into one row; 3 b) is cut off at the right edge.
- Q2297 MULTIPLE - snippet spans the tail of the previous question, "Find the correct bearings of lines.", and the start of the next.

## 2026-12-22T01:46:56.790249+00:00 - questions 2543-2792

- Checked: 250
- New issues: 2
- Flags: {"junk_text": 7, "merged_text": 51, "missing_answer": 6, "missing_file": 0, "no_figure": 0, "page_fallback": 9, "placeholder_answer": 0, "short_answer": 2}
- Cursor: 2792

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q2543-Q2547, paper-165):
- Q2543 MATCH - CPWD conveyance-rate question fully visible; stored question_text is OCR-garbled ("lkm", "Pts.7 .72", "l44.20l-") but same content.
- Q2544 MISMATCH - snippet is blank (only a thin rule); the "cost of conveyance" factors question does not appear in the image.
- Q2545 MATCH - snippet shows "3 a) Work out the unit rate for the following work. (10)".
- Q2546 MATCH - snippet shows "Cement Concrete work, mix 1:5:10 , using 40 mm broken stone." (sub-item of Q2545).
- Q2547 MATCH - snippet shows only the table header "Sl.No | Material | Quantity | Rate", matching the stored text.

## 2026-12-22T02:16:57.002939+00:00 - questions 2793-3042

- Checked: 250
- New issues: 1
- Flags: {"junk_text": 10, "merged_text": 46, "missing_answer": 9, "missing_file": 0, "no_figure": 0, "page_fallback": 11, "placeholder_answer": 0, "short_answer": 6}
- Cursor: 3042

### Visual review

Visual verdicts (sampled Q2793-Q2797, paper-186):
- Q2793 PARTIAL - snippet shows only "4 a) What are the factors affecting Coefficient of Permeability?"; the stored text is a merged blob of many questions.
- Q2794 MATCH - snippet shows "i) Normally consolidated clay ii) Over consolidated clay"; stored text is OCR-garbled ("claY") with a junk suffix.
- Q2795 MATCH - full Proctor-test question (optimum moisture content, max dry density, degree of saturation) visible; stored text is OCR-garbled but same content.
- Q2796 PARTIAL - snippet shows only "9 a) What are the assumptions in Terzaghi's one dimensional consolidation theory? 5"; stored text also includes "What is meant by control of compaction?" not visible in the snippet.
- Q2797 MATCH - "b) Explain the Swedish circle method for the analysis of slopes for a c-Ø soil. 10" matches the stored OCR text.

## 2026-12-22T02:46:59.818356+00:00 - questions 3043-3292

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 16, "merged_text": 53, "missing_answer": 4, "missing_file": 0, "no_figure": 0, "page_fallback": 13, "placeholder_answer": 0, "short_answer": 2}
- Cursor: 3292

### Visual review

Visual verdicts (sampled Q3043-Q3047, paper-207):
- Q3043 MULTIPLE - snippet shows two questions (9 "Write three properties of correlation coefficient." and 10 "Find the linear regression equation for the following data") merged into one row; stored text is OCR-garbled from both.
- Q3044 PARTIAL - snippet is only the x/y data table of question 10; no question text, and the stored text is junk ("yy-^\\_jr-,.").
- Q3045 MATCH - snippet shows the page footer "Page 1 of 4", matching the stored "Page S¥of"; not a question.
- Q3046 MULTIPLE - snippet holds 11 a) (binomial building-code probability) and the start of 11 b) (joint PDF f(x,y)=c(2x+3y)); stored text is a garbled merge of both.
- Q3047 MULTIPLE - snippet holds the tail of 11 b) ("Find (i) the value of c (ii) the marginal...") and 12 a) with its probability mass function table; stored text is a garbled fragment.

## 2026-12-22T03:16:59.381823+00:00 - questions 3293-3542

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 6, "merged_text": 57, "missing_answer": 4, "missing_file": 0, "no_figure": 0, "page_fallback": 6, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 3542

### Visual review

Visual verdicts (sampled Q3293-Q3297, paper-219/220/221):
- Q3293 PARTIAL - snippet starts mid-line ("method used in field to determine workability."), missing "Explain in detail"; the rest shows the merged sub-questions c), 3 a), b) from the stored text.
- Q3294 MULTIPLE - snippet contains the target "c) Write short notes on i) air entraining admixtures ii) plasticisers" plus the PART B heading and questions 4-6.
- Q3295 PARTIAL - stored text merges a whole page; snippet shows only 1 a) "Write a letter to the editor of a national daily on the topic 'Role of science and technology'.".
- Q3296 MATCH - "1 a) Illustrate the situation in which method of sections are preferred over method of joints? (6)" matches; stored "ofjoints" is OCR.
- Q3297 PARTIAL - snippet shows only the first line, cut after "perfect truss"; the b) cantilever-deflection part of the stored text is not visible.

## 2026-12-22T03:46:57.108530+00:00 - questions 3543-3792

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 5, "merged_text": 44, "missing_answer": 5, "missing_file": 0, "no_figure": 0, "page_fallback": 8, "placeholder_answer": 0, "short_answer": 1}
- Cursor: 3792

### Visual review

Visual verdicts (sampled Q3543-Q3547, paper-237):
- Q3543 MATCH - snippet shows "6 Find the Jacobian of f(x, y) = xᵀy, x, y ∈ Rⁿ." matching the stored text.
- Q3544 PARTIAL - snippet shows the full question "If X is the number turns up when we roll a balanced dice. Find the expected value of g(X) = 3X² + 1."; stored text keeps only the first sentence.
- Q3545 PARTIAL - same snippet as Q3544 (question 7); stored text is only the fragment "Find the expected value".
- Q3546 PARTIAL - snippet shows "Given an experiment such that P(A) = 1/2, P(B) = 1/2, P(A ∩ B) = 1/4."; stored text is cut off at "P(A) =".
- Q3547 MATCH - snippet shows "Compute (i) P(Ā ∩ B̄) (ii) P(Ā ∩ B)", matching the stored text.

## 2026-12-22T04:17:00.470389+00:00 - questions 3793-4042

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 7, "merged_text": 41, "missing_answer": 7, "missing_file": 0, "no_figure": 0, "page_fallback": 8, "placeholder_answer": 1, "short_answer": 2}
- Cursor: 4042

### Visual review

Visual verdicts (sampled Q3793-Q3797, paper-253):
- Q3793 MATCH - snippet shows "b) What are the effects for soil degradation?" plus the centered "Part C" header; stored text matches the question line (plus "Part C").
- Q3794 MATCH - snippet shows "7 a) Explain different sources of surface water pollution. (10)".
- Q3795 MATCH - snippet shows "b) Discuss about various types of water pollutants".
- Q3796 MATCH - snippet shows "c) How does air pollution effects living organism? (5)"; stored text has an OCR typo ("liviry" for "living").
- Q3797 MATCH - snippet shows "8 a) Explain the stages of treatment of waste water. (9)".

## 2026-12-22T04:46:57.781562+00:00 - questions 4043-4292

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 8, "merged_text": 48, "missing_answer": 8, "missing_file": 0, "no_figure": 0, "page_fallback": 10, "placeholder_answer": 0, "short_answer": 4}
- Cursor: 4292

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q4043-Q4047, paper-272):
- Q4043 MATCH - irrigation stream-diversion question matches; the snippet reads runoff loss "420 m³" where the stored text has "470 m3" (OCR), and the trailing "Determine Water" belongs to Q4044.
- Q4044 PARTIAL - snippet shows only "conveyance efficiency and Water application efficiency."; the stored text prepends "Determine Water" and appends "What is Consumptive use of water?".
- Q4045 PARTIAL - snippet shows "c) What is Consumptive use of water? List the methods by which it is determined?"; the stored text drops the first half and appends "What is Stream Gauging?" from the next row.
- Q4046 PARTIAL - snippet shows "6 a) What is Stream Gauging? What are the factors to be considered while selecting a"; the stored text keeps only the second half and stops mid-question (continues in Q4047).
- Q4047 MATCH - "Stream gauging site?" matches.

## 2026-12-22T05:16:59.391681+00:00 - questions 4293-4542

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 6, "merged_text": 58, "missing_answer": 4, "missing_file": 0, "no_figure": 0, "page_fallback": 3, "placeholder_answer": 0, "short_answer": 1}
- Cursor: 4542

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q4293-Q4297, paper-289):
- Q4293 PARTIAL - thin strip clipped at the top edge; shows the stored tail "with respect to constructed Turing Machine.(assume q6 as initial state.)" but not the question's opening words.
- Q4294 MATCH - strip shows "10 a) Explain the significance of universal Turing Machine" (clipped at the bottom edge) plus the previous line's tail "(assume q0 as initial state.)"; stored text matches.
- Q4295 MATCH - strip shows "b) Compare and contrast recursive and recursively enumerable languages" (clipped at the bottom edge); stored text matches.
- Q4296 MATCH - strip shows "10 b) Prove that union of two recursive languages is recursive" (clipped at the bottom edge); stored text matches.
- Q4297 MATCH - strip shows "b) Explain the significance of halting problem" (clipped at the bottom edge); stored text matches.

## 2026-12-22T05:46:58.260443+00:00 - questions 4543-4792

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 7, "merged_text": 36, "missing_answer": 5, "missing_file": 0, "no_figure": 0, "page_fallback": 10, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 4792

### Visual review

Visual verdicts (sampled Q4543-Q4547, paper-307/308):
- Q4543 MATCH - 50 kg turbine on four parallel springs question fully shown; stored text is OCR-garbled ("x tOs" for 3 x 10^5 N/m, "tlre machire", "Compnrte").
- Q4544 MATCH - "A random variable X has the following probability mass function" with its x/f(x) table; stored text flattens the table and carries a stray "Marks" prefix.
- Q4545 MATCH - "Find (i) the value of k (ii) P(0 < X < 5)." matches; stored text OCR-garbles it as "(f )", "(r,)", "S".
- Q4546 PARTIAL - snippet shows the full question ending "Find P(X = 1)."; stored text stops after "respectively." (and "g" is OCR of 8).
- Q4547 PARTIAL - snippet shows the uniform-distribution question ending "P(X > k) = 1/3."; stored text prepends the previous question's tail ("Find P(X - L).") and cuts off before the equation.

## 2026-12-22T06:16:58.778086+00:00 - questions 4793-5042

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 4, "merged_text": 40, "missing_answer": 2, "missing_file": 0, "no_figure": 0, "page_fallback": 6, "placeholder_answer": 0, "short_answer": 1}
- Cursor: 5042

### Visual review

Visual verdicts (sampled Q4793-Q4797, paper-325):
- Q4793 MISMATCH - snippet shows "2 a) Explain principle of resection with a sketch." and b) a level field-book table, not the stored profile-levelling / contouring question.
- Q4794 PARTIAL - snippet shows "b) Explain any two methods of contouring? Illustrate with sketches."; stored text keeps only "Illustrate with sketches.".
- Q4795 MATCH - "4 a) Explain methods to calculate area using i) latitude and meridian distance and ii) latitude and double meridian distance." matches.
- Q4796 MATCH - eccentric-station angle question matches; stored text drops the "12" before "m to the west".
- Q4797 MATCH - "5 a) What are the uses of Mass haul diagram? How do you construct it?" matches.

## 2026-12-22T06:46:57.675750+00:00 - questions 5043-5292

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 2, "merged_text": 42, "missing_answer": 0, "missing_file": 0, "no_figure": 0, "page_fallback": 2, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 5292

### Visual review

Visual verdicts (sampled Q5043-Q5047, paper-341):
- Q5043 PARTIAL - snippet shows only the confidence-interval question ("3) If the desired confidence level is .90, what will be the upper and lower limits of the confidence interval for the mean number of accidents per intersection per year?"); stored question_text merges the two following questions (drug effectiveness, ozone measurements) and OCR-garbles "what will".
- Q5044 MATCH - snippet shows "19 a) A study was made by a retail merchant ... 1) Plot a scatter diagram"; stored text reads "l)" for "1)" and clips the final word.
- Q5045 MATCH - snippet shows items 2) regression line and 3) estimate with "costs are $35" plus the complete cost/sales table; stored text truncates at "$3" and flattens the table.
- Q5046 PARTIAL - snippet shows only part b) (correlation coefficient, rho=0 vs rho!=0, 0.05 significance); stored question_text also merges a chemical-yield question ("Observations on the yield ... Plot the data.") and carries stray "02000MAT256062201" junk.
- Q5047 MATCH - "2) Does it appear from the plot as if the relationship is linear?" matches.

## 2026-12-22T07:16:59.505305+00:00 - questions 5293-5542

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 9, "merged_text": 45, "missing_answer": 4, "missing_file": 0, "no_figure": 0, "page_fallback": 9, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 5542

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q5293-Q5297, paper-357):
- Q5293 MATCH - snippet shows "6 a) Explain the modes of failure and stability criteria of gravity dams (8)"; stored text OCR-reads "modes" as "rnodes".
- Q5294 MULTIPLE - snippet holds two questions ("b) Differentiate curtain grouting and consolidation grouting (2)" and "7 a) Explain elementary profile of gravity dams. Obtain an expression for base width of elementary profile for no tension criteria (5)") merged into one row.
- Q5295 MATCH - snippet shows "b) Enlist the criteria for safe design of earth dams (5)".
- Q5296 MATCH - snippet shows "8 a) State the limitations of thin cylinder theory for the design of arch dams (5)".
- Q5297 MATCH - snippet shows "b) Describe Ogee spillway profile and state its discharge equation (5)"; stored text carries OCR typo "Desuibe" plus page-footer junk "Page2ot2".

## 2026-12-22T07:46:59.622545+00:00 - questions 5543-5792

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 9, "merged_text": 63, "missing_answer": 8, "missing_file": 0, "no_figure": 0, "page_fallback": 11, "placeholder_answer": 0, "short_answer": 7}
- Cursor: 5792

### Visual review

Visual verdicts (sampled Q5543-Q5547, paper-377):
- Q5543 MATCH - snippet shows "Write two subclasses for the 'InputStream' and 'OutputStream' classes in Java and specify its uses."; the stored "(3)" is the marks annotation at the right edge.
- Q5544 PARTIAL - snippet shows only 12 a) "Can a class in Java implement more than one interfaces, if yes what is the syntax used?"; the stored text's b) BaseClass/DerivedClass/myFunction part is not visible.
- Q5545 MULTIPLE - stored question_text merges many separate questions (method overriding, file program, abstract class, thread synchronization, user-defined exceptions) into one row; the snippet shows only the override/polymorphism fragment.
- Q5546 MATCH - snippet shows "Write a Java class which has a method which checks whether a given number if even or not. The method throws 'EvenNumberException' or 'OddNumberException' if the number is even or odd respectively." (the leading "'OddNumberException'." is the previous question's tail).
- Q5547 PARTIAL - snippet is a clipped strip showing only "Illustrate the handling of the exception with suitable sequence of"; the stored b) byte-stream classes part is not visible.

## 2026-12-22T08:16:57.049780+00:00 - questions 5793-6042

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 11, "merged_text": 48, "missing_answer": 4, "missing_file": 0, "no_figure": 0, "page_fallback": 12, "placeholder_answer": 0, "short_answer": 7}
- Cursor: 6042

### Visual review

Visual verdicts (sampled Q5793-Q5797, paper-392):
- Q5793 MATCH - snippet shows the intersection-layout details paragraph plus 2 a) road-enforcement regulations and b) one-way street advantages; stored "\\I/hat" is OCR noise.
- Q5794 PARTIAL - snippet is cut after "intersection of two"; "streets having 2-lane 2-way traffic." is missing.
- Q5795 MULTIPLE - snippet spans the previous question's tail ("streets having 2-lane 2-way traffic."), the points-of-conflict conversion question and 3 a) traffic calming with its device list; stored text merges them.
- Q5796 MULTIPLE - snippet is a full page holding 1 a/b, 2 a/b, the points-of-conflicts question and 3 a); the stored ITS functional-areas part is not visible.
- Q5797 MULTIPLE - snippet shows "Explain any two of them in detail." plus the PART B heading and 4 a) capacity definitions; stored text is only the fragment.

## 2026-12-22T08:46:58.079759+00:00 - questions 6043-6292

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 3, "merged_text": 44, "missing_answer": 2, "missing_file": 0, "no_figure": 0, "page_fallback": 2, "placeholder_answer": 0, "short_answer": 5}
- Cursor: 6292

### Visual review

Visual verdicts (sampled Q6043-Q6047, paper-410/411):
- Q6043 MATCH - "b) List the chemical composition, cleavage, hardness, streak of biotite and gypsum." matches; stored text drops the "b)" prefix and the marks annotation.
- Q6044 MATCH - both parts present ("What are the megascopic diagnostic characters of granite?" and "Appraise a. hardness of minerals, b. lineation in rocks"); snippet also shows the question number, marks and the "Module -5" heading.
- Q6045 MATCH - "Discuss the geological factors (any three) to be considered during construction of tunnels." matches; stored "conshuction" is OCR.
- Q6046 PARTIAL - snippet shows only "b) Explain strike, dip and apparent dip."; the stored text's "Discuss joints." part is not visible, and the crop is mostly blank page ("Page 2 of 2").
- Q6047 MATCH - "Distinguish between point source and line source of air pollution" matches; stored "rine"/"poilution" are OCR errors.

## 2026-12-22T09:16:58.688436+00:00 - questions 6293-6542

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 3, "merged_text": 57, "missing_answer": 0, "missing_file": 0, "no_figure": 0, "page_fallback": 3, "placeholder_answer": 1, "short_answer": 0}
- Cursor: 6542

### Visual review

Visual verdicts (sampled Q6293-Q6297, paper-426):
- Q6293 MATCH - "What is short circuit evaluation? Give an example." matches.
- Q6294 MATCH - "Differentiate between enumeration and subrange datatypes." matches.
- Q6295 MATCH - "Differentiate between strongly typed and statically typed language." matches.
- Q6296 MATCH - "What is a subroutine calling sequence?" matches.
- Q6297 MATCH - "What is the principle purpose of generics?" matches.

## 2026-12-22T09:46:58.759579+00:00 - questions 6543-6792

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 4, "merged_text": 45, "missing_answer": 0, "missing_file": 0, "no_figure": 0, "page_fallback": 4, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 6792

### Visual review

Visual verdicts (sampled Q6543-Q6547, paper-440):
- Q6543 MATCH - snippet shows "15 a) Write a short note on online UPS (5)".
- Q6544 MATCH - snippet shows "b) Explain the operation of SMPS with a block diagram. (5)".
- Q6545 MATCH - snippet shows "c) Draw the functional block diagram of 555 timer IC. (5)"; the crop also carries the "Page 1 of 2" footer and the stored text has OCR noise after the question.
- Q6546 MATCH - snippet shows "16 a) Describe the operation of a monostable multivibrator using 555 timer IC (8)"; stored "Dcccrib\u20ac"/"timcr" are OCR errors.
- Q6547 MATCH - snippet shows "b) Explain various building blocks of PLL (7)".

## 2026-12-22T10:16:58.913585+00:00 - questions 6793-7042

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 6, "merged_text": 47, "missing_answer": 4, "missing_file": 0, "no_figure": 0, "page_fallback": 8, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 7042

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q6793-Q6797, paper-454):
- Q6793 PARTIAL - question line fully shown, but the continuation "surface removal of an image." is clipped at the bottom edge.
- Q6794 MATCH - sampling and quantization sketch question matches; the line above it is the tail of the previous question.
- Q6795 MULTIPLE - snippet holds the target question, the PART B heading and 11 a) Bresenham line-drawing question.
- Q6796 MATCH - "16 a) Briefly explain the steps involved in clipping a line using Mid point (5) Subdivision algorithm." matches.
- Q6797 MATCH - "b) Explain how polygon meshes are used for 3D modelling. (4)" matches; the stored "PART D" is the heading visible below it.

## 2026-12-22T10:46:57.611656+00:00 - questions 7043-7292

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 3, "merged_text": 40, "missing_answer": 0, "missing_file": 0, "no_figure": 0, "page_fallback": 2, "placeholder_answer": 0, "short_answer": 6}
- Cursor: 7292

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q7043-Q7047, papers 471-472):
- Q7043 MATCH - snippet shows "9 a) Explain how lines can be detected using Hough transform. (10)".
- Q7044 MATCH - snippet shows "b) Construct Huffman coding to encode and decode the word \"IMAGE\". (10)"; stored text has OCR noise ("Huffinan", "rt* rttt") and the crop carries the "Page 2 of 2" footer.
- Q7045 MATCH - question line plus the star-delta circuit figure for effective resistance between A and B.
- Q7046 MATCH - snippet shows "2 State and explain Norton's theorem. (5)".
- Q7047 MATCH - snippet shows "3 Define the terms Q factor and bandwidth with necessary equations. (5)".

## 2026-12-22T11:16:59.343743+00:00 - questions 7293-7542

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 5, "merged_text": 41, "missing_answer": 3, "missing_file": 0, "no_figure": 0, "page_fallback": 8, "placeholder_answer": 0, "short_answer": 2}
- Cursor: 7542

### Visual review

Visual verdicts (sampled Q7293-Q7297, paper-487/488):
- Q7293 PARTIAL - snippet shows only 14 a) circular loop at x²+y²=16, z=0, 10 A along a_φ, field at (0,0,5); stored text also prepends "Explain displacement current density." (the next question).
- Q7294 MATCH - snippet shows b) electric polarization / dielectric classification, the PART D heading and 15 "Derive wave equations from Maxwell's equations"; stored text is the same, OCR-garbled.
- Q7295 MATCH - uniform plane wave E = 10.4×10⁻⁶ e^{j(2π×10⁹t−βx)} a_y V/m with (i) direction of propagation (ii) wave velocity (iii) phase constant β; stored expression is OCR noise.
- Q7296 PARTIAL - snippet shows only 17 "Derive the transmission line equations for a two wire transmission line supporting transverse electromagnetic waves"; stored text also prepends "What is electromagnetic compatibility?" (16 b).
- Q7297 PARTIAL - snippet is a thin header sliver ("...questions; each question carries 3 marks)"); only the marks line of the stored header text is visible.

## 2026-12-22T11:46:59.329358+00:00 - questions 7543-7792

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 6, "merged_text": 41, "missing_answer": 4, "missing_file": 0, "no_figure": 0, "page_fallback": 6, "placeholder_answer": 0, "short_answer": 1}
- Cursor: 7792

### Visual review

Visual verdicts (sampled Q7543-Q7547, paper-503):
- Q7543 PARTIAL - snippet shows only "3 a) Discuss axial and transverse modes in laser (5)"; the stored text also prepends "Explain its constructional features" and appends "b) Explain working principle of DFB laser with the aid of suitable diagram".
- Q7544 MATCH - snippet shows "4 a) What is the basic principle of white LED (5)".
- Q7545 MATCH - snippet shows "b) Describe the structure and working of InGaN/GaN laser diodes (10)"; stored text is OCR-garbled (InGaTt{/Ga}.{).
- Q7546 MATCH - snippet shows "5 a) Discuss the principle of optical memory (5)".
- Q7547 MATCH - snippet shows "b) Explain the working principle of electro-optic modulators with suitable diagrams (10)".

## 2026-12-22T12:16:57.727992+00:00 - questions 7793-8042

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 5, "merged_text": 50, "missing_answer": 3, "missing_file": 0, "no_figure": 0, "page_fallback": 7, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 8042

### Visual review

Visual verdicts (sampled Q7793-Q7797, paper-517):
- Q7793 MATCH - snippet shows "Gap spacing in either cavity d=1mm, spacing between the two cavities L=5cm and shunt impedance Rsh=30kΩ."; stored text has OCR garble (d:lmm, &r,:30kQ).
- Q7794 MATCH - snippet shows "1. Input gap voltage to give maximum voltage V2" (bottom edge slightly clipped).
- Q7795 MATCH - snippet shows "2. Voltage gain, neglecting the beam loading in the output cavity" (bottom edge slightly clipped).
- Q7796 MATCH - snippet shows "3. Efficiency of the amplifier, neglecting beam loading." (bottom edge slightly clipped).
- Q7797 PARTIAL - snippet shows only "4. Beam loading conductance and show that it can be neglected."; stored text also carries the b) cylindrical magnetron question.

## 2026-12-22T12:47:02.648432+00:00 - questions 8043-8292

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 9, "merged_text": 41, "missing_answer": 8, "missing_file": 0, "no_figure": 0, "page_fallback": 9, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 8292

### Visual review

Visual verdicts (sampled Q8043-Q8047, paper-531):
- Q8043 MULTIPLE - snippet holds "i) I²C Bus. ii) Field bus." plus the PART B heading and full Q11 a)/b) (challenges of embedded system design; design process steps).
- Q8044 MATCH - "17 a) Discuss any two different approaches of Interrupt handling in RTOS (6) Environment with neat diagram and discuss merits and demerits of each."; stored "lnterrupt" is OCR.
- Q8045 MULTIPLE - snippet holds both 17 b) functional requirements for RTOS selection and 18 a) EDLC phases, the two questions merged into this row.
- Q8046 MATCH - "b) List out the factors that lead to the disposal of an embedded product? (4)"; stored "embtdded" is OCR noise.
- Q8047 MATCH - "19 a) Describe any three Task Scheduling models used in RTOS with suitable (6) diagram."

## 2026-12-22T13:16:58.446340+00:00 - questions 8293-8542

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 17, "merged_text": 49, "missing_answer": 20, "missing_file": 0, "no_figure": 0, "page_fallback": 23, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 8542

### Visual review

Visual verdicts (sampled Q8293-Q8297, paper-548):
- Q8293 PARTIAL - snippet shows only the analog transfer function H(s) = 1/((s+0.1)²+9) question with "determine H(z) using approximation of derivatives technique"; the stored text also appends "What are the desirable features of a window function?".
- Q8294 PARTIAL - snippet shows only the fragment "window and Blackman window with required equations."; the stored text also has the "Compare rectangular window..." lead-in and "Explain overflow limit cycle.".
- Q8295 MISMATCH - snippet is a blank white strip; "How to prevent this?" is not visible.
- Q8296 MISMATCH - snippet is a blank white strip; the finite-word-length-effects question is not visible.
- Q8297 MISMATCH - snippet is a blank white strip; the TMS320C24x internal bus structure question is not visible.

## 2026-12-22T13:47:07.263304+00:00 - questions 8543-8792

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 8, "merged_text": 31, "missing_answer": 10, "missing_file": 0, "no_figure": 0, "page_fallback": 10, "placeholder_answer": 0, "short_answer": 12}
- Cursor: 8792

### Visual review

Visual verdicts (sampled Q8544-Q8549, paper-560):
- Q8544 MULTIPLE - snippet is a page fragment holding questions 45-50 plus the page footer; stored text merges the "Flash memory" option of Q44 with the Q45 and Q46 stems.
- Q8545 PARTIAL - snippet is only the option row (a) Context Sensitive grammar b) Context Free grammar c) Unrestricted grammar d) Regular grammar); stored text is the garbled fragment "Context Free gfhammar" with no question stem.
- Q8546 MULTIPLE - snippet holds the Q46 options row (stored text is just the "Short-term scheduler" option) plus questions 47-50.
- Q8548 MULTIPLE - snippet holds the preceding options row (User / Kernel / Real / All of the above, the stored text being the last one) and the Q44 stem "Where is BIOS stored?".
- Q8549 MULTIPLE - snippet holds the Q44 options (SRAM / DRAM / Flash memory / All of the above, the stored text being the last one) plus questions 45-46.

## 2026-12-22T14:17:04.226627+00:00 - questions 8793-9042

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 3, "merged_text": 38, "missing_answer": 1, "missing_file": 0, "no_figure": 0, "page_fallback": 3, "placeholder_answer": 0, "short_answer": 2}
- Cursor: 9042

### Visual review

Visual verdicts (sampled Q8793-Q8797, paper-574):
- Q8793 MATCH - snippet shows "12 a) Obtain complex exponential Fourier series of the signal x(t) shown in Figure 3." together with the square-wave figure x(t).
- Q8794 PARTIAL - snippet shows only "b) Give any five properties of nonlinear systems. (5)"; the stored text also merges "ii) Gr(s) = ..." and "PART C ..." from another question.
- Q8795 PARTIAL - snippet shows only "b) Find the Fourier transform of e^-a|t|" (clipped at the right edge); the stored text also appends "State and prove sampling theorem.".
- Q8796 MATCH - snippet shows "14 a) The impulse response of a system is given by h(n) = [2 3 1]. Find the resp..." (clipped at the right edge); stored "1231]" is OCR of [2 3 1] and the input x(n) = u(n-1) - u(n-5) line is cut off.
- Q8797 MATCH - "b) Explain energy spectral density and power spectral density. (4)" matches; the "PART D" heading follows it in the crop.

## 2026-12-22T14:47:02.652448+00:00 - questions 9043-9292

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 5, "merged_text": 37, "missing_answer": 0, "missing_file": 0, "no_figure": 0, "page_fallback": 3, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 9292

### Visual review

Visual verdicts (sampled Q9043-Q9047, paper-589/590):
- Q9043 MATCH - snippet shows "b) Describe flash ADC and integrating type ADC" with the question's trailing marks.
- Q9044 MATCH - snippet shows "17 a) Design and implement a half adder and a full adder using VHDL".
- Q9045 MATCH - snippet shows "b) Explain FPGA and what are the advantages of FPGA over other types of PLD"; the stored text's trailing "5 5 5 5" are marks and the crop carries the "Page 2 of 2" footer.
- Q9046 MATCH - snippet shows "c) Find the value of dependent voltage source" with the circuit diagram; the stored "Marks" prefix is junk text.
- Q9047 MATCH - snippet shows "2 a) Find the power loss in 1 Ω resistor by Thevinin's theorem" with the circuit; stored "I Cl" is OCR of "1 Ω".

## 2026-12-22T15:17:02.446518+00:00 - questions 9293-9542

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 5, "merged_text": 45, "missing_answer": 2, "missing_file": 0, "no_figure": 0, "page_fallback": 6, "placeholder_answer": 0, "short_answer": 4}
- Cursor: 9542

### Visual review

Visual verdicts (sampled Q9293-Q9297, paper-606):
- Q9293 PARTIAL - snippet shows only "b) What is slew rate? Derive an equation for it. (4)"; the stored text also has the "Derive the expression for its gain." lead-in.
- Q9294 PARTIAL - snippet is the same slew-rate line "b) What is slew rate? Derive an equation for it. (4)"; the stored text is a merged blob continuing with the op-amp equivalent circuit, closed-loop gain, block schematic and summing-amp questions.
- Q9295 MATCH - Schmitt trigger design question (UTP = 5 V, LTP = -2 V, ±14 V saturation), transfer characteristics and noise-voltage-tolerance part are all visible.
- Q9296 MATCH - full-wave precision rectifier question matches, including the inline "(7)".
- Q9297 PARTIAL - snippet shows only "5 a) Draw a circuit using Op-amp for generating a square wave of 50% duty cycle. (8)"; the principle-of-operation/waveforms discussion and output-frequency derivation are cut off (page footer follows).

## 2026-12-22T15:47:01.259453+00:00 - questions 9543-9792

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 5, "merged_text": 45, "missing_answer": 3, "missing_file": 0, "no_figure": 0, "page_fallback": 8, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 9792

### Visual review

Visual verdicts (sampled Q9543-Q9548, paper-621/622):
- Q9543 MATCH - snippet shows "12 a) Determine the energy of the signal x(t) = cos(10πt)u(t)u(t - 2)."; stored "cos(l0nt)" and "u(t - Z)" are OCR noise.
- Q9544 MATCH - snippet shows "b) Test whether the system described by the equation F[x(n)] = n[x(n)]² is linear and time-invariant."; stored text appends OCR junk "nqtri)'* 7 {ffi 0200Ecr204t2230t".
- Q9545 PARTIAL - snippet shows only "13 a) Obtain the Fourier transform of a periodic gate function of amplitude B, period To and width τ..." with the gate figure; stored text is a merged blob of many questions (DTFT, Laplace transform/ROC, H(s), sampling).
- Q9546 MATCH - snippet shows the instruction line "Answer all questions, each carries 5 marks." (a header line, not an actual question); stored text is OCR of the same line.
- Q9548 MATCH - snippet shows "1  State and prove maximum power transfer theorem for DC circuits  (5)".

## 2026-12-22T16:17:04.336286+00:00 - questions 9793-10042

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 4, "merged_text": 46, "missing_answer": 2, "missing_file": 0, "no_figure": 0, "page_fallback": 7, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 10042

### Visual review

Visual verdicts (sampled Q9793-Q9797, paper-637):
- Q9793 MATCH - snippet shows "12 a) Compare the characteristics of typical RISC and CISC architectures. (6)".
- Q9794 MATCH - snippet shows "b) Explain the inclusion, coherence and locality of reference properties of memory hierarchy. (3)".
- Q9795 PARTIAL - snippet holds the clean speedup question (10x floating point unit, 40% floating point operations), but the stored question_text is OCR-garbled ("operztions", "l0 times", "40o/o") with the "(4)" marks inline.
- Q9796 MATCH - snippet shows "b) With a neat diagram, explain about VLIW architecture. (5)" followed by the "PART C" heading, as in the stored text.
- Q9797 MATCH - snippet shows "14 a) Describe how multiport memories used in a multistage network. (3)".

## 2026-12-22T16:47:02.805552+00:00 - questions 10043-10292

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 5, "merged_text": 44, "missing_answer": 3, "missing_file": 0, "no_figure": 0, "page_fallback": 7, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 10292

### Visual review

Visual verdicts (sampled Q10043-Q10047, paper-651):
- Q10043 MATCH - snippet shows "b) With the help of block diagrams describe RF power meter. (6)".
- Q10044 MATCH - snippet shows "c) Explain the digital measurement technique of time, phase and frequency (8)"; stored text has the OCR typo "fuquency".
- Q10045 MATCH - snippet shows "9 a) Explain with necessary diagrams how capacitive transducers can be used to measure liquid level. (6)".
- Q10046 MATCH - snippet shows "b) With the help of block diagram describe digital voltmeter. (6)".
- Q10047 MATCH - snippet shows "c) List out the application of digital storage oscilloscope (4)".

## 2026-12-22T17:17:04.480975+00:00 - questions 10293-10542

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 3, "merged_text": 37, "missing_answer": 4, "missing_file": 0, "no_figure": 0, "page_fallback": 5, "placeholder_answer": 0, "short_answer": 3}
- Cursor: 10542

### Visual review

Visual verdicts (sampled Q10293-Q10297, paper-665/666):
- Q10293 MULTIPLE - snippet holds the b) instruction-pipeline mechanisms question and 18 a) latency-hiding techniques merged into one row; stored text is the OCR of both.
- Q10294 MATCH - "b) Differentiate between static and dynamic data flow computers." matches.
- Q10295 MATCH - "19 a) Explain various branch prediction techniques" matches.
- Q10296 PARTIAL - snippet shows the full "1 a) How the instructions are classified in 8085? Explain each type with suitable examples."; stored text has a "Marks" prefix and drops the second sentence.
- Q10297 PARTIAL - snippet shows only the 1 a) line ("Explain each type with suitable examples"); the stored text's b) control-signals and 2 a) STA 2000H timing-diagram parts are not visible.

## 2026-12-22T17:47:05.285458+00:00 - questions 10543-10792

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 4, "merged_text": 58, "missing_answer": 0, "missing_file": 0, "no_figure": 0, "page_fallback": 4, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 10792

### Visual review

Visual verdicts (sampled Q10543-Q10547, paper-678):
- Q10543 MATCH - snippet shows "17 a) Design static CMOS full adder cell with not more than 28 transistors using logic level optimisation (8)".
- Q10544 MATCH - snippet shows "b) Explain the working of 16-bit carry bypass adder with a neat block diagram (6)"; stored "Fxplain"/"l6-bit" are OCR noise.
- Q10545 MATCH - snippet shows "18 a) With a diagram illustrate the principle of operation of an 4X4 array multiplier. (8)" plus the critical-path/delay sentence (crop clips its second line); stored "deray" is OCR noise.
- Q10546 MATCH - snippet shows "b) Explain the working of 16-bit linear carry adder with a neat block diagram (6)".
- Q10547 MATCH - snippet shows "19 a) With necessary diagrams explain Twin Tub process (8)".

## 2026-12-22T18:17:03.805511+00:00 - questions 10793-11042

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 5, "merged_text": 48, "missing_answer": 6, "missing_file": 0, "no_figure": 0, "page_fallback": 6, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 11042

### Visual review

Visual verdicts (sampled Q10793-Q10798, paper-691/692):
- Q10793 MATCH - snippet shows "b) A 30m-long lossless transmission line with characteristic impedance 50 ohm operating at frequency of 2 MHz is terminated with a load of 60 + j40 ohm."; stored "3&n-hng", "otill operdng", "2Mrrz" are OCR noise.
- Q10794 PARTIAL - snippet is mostly a blank page showing only the continuation line "reflection coefficient and standing wave ratio of the line. ***"; the "Find" lead-in sits on the previous snippet and stored trailing "rl*tt" is junk.
- Q10796 MATCH - snippet shows "1 Explain Raster Scan display with diagram (4)".
- Q10797 MATCH - snippet shows "2 Find out the Aspect Ratio of the raster system using 8 * 10 inches screen and 100 pixels/inch. (4)".
- Q10798 MATCH - snippet shows "3 Write the disadvantage of DDA Line drawing algorithm. (4)".

## 2026-12-22T18:47:02.921238+00:00 - questions 11043-11292

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 8, "merged_text": 51, "missing_answer": 3, "missing_file": 0, "no_figure": 0, "page_fallback": 9, "placeholder_answer": 0, "short_answer": 1}
- Cursor: 11292

### Visual review

Visual verdicts (sampled Q11043-Q11047, paper-706):
- Q11043 MULTIPLE - snippet holds the b) duo-binary encoder question and 3 a)/b)/c) (SSS random process, modified duo binary encoding, LTI mean) merged into one row; the "Eye patterns" fragment in the stored text is not visible.
- Q11044 MATCH - snippet shows "4 a) Using Gram Schmidt orthogonalization procedure, find the orthonormal basis (15) functions for the following set of signals." plus the page footer; stored text carries trailing OCR junk ("03000Ec302052LoL ...") and the signal set itself is not in the crop.
- Q11045 MATCH - "With block diagrams explain the coherent and non coherent detection of BFSK signal." matches; stored marks "(g)" is OCR of the printed (8).
- Q11046 MATCH - "b) Derive an expression for probability of error for BPSK ..." visible (bottom line clipped); stored "BpsK" is OCR.
- Q11047 PARTIAL - snippet shows "6 a) Define likelihood function. Compare maximum likelihood decoding with MAP (7) rule for detection."; stored text drops "with MAP".

## 2026-12-22T19:17:01.581997+00:00 - questions 11293-11542

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 4, "merged_text": 50, "missing_answer": 3, "missing_file": 0, "no_figure": 0, "page_fallback": 4, "placeholder_answer": 0, "short_answer": 6}
- Cursor: 11542

### Visual review

Visual verdicts (sampled Q11293-Q11297, paper-724):
- Q11293 MISMATCH - snippet is a blank strip; the FNBW array / cavity-resonator question text is not visible.
- Q11294 MISMATCH - snippet is a blank strip; no "practical use of cavity resonator" text visible.
- Q11295 MATCH - snippet shows "8 With the help of an example, explain the significance of slow wave structures (3) used in microwave circuits".
- Q11296 MISMATCH - snippet is a blank strip; the ferrite isolator question is not visible.
- Q11297 MATCH - snippet shows "10 Explain Scattering parameters for an N port network. (3)" plus the PART B heading and start of Q11 a).

## 2026-12-22T19:47:04.542630+00:00 - questions 11543-11792

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 4, "merged_text": 47, "missing_answer": 0, "missing_file": 0, "no_figure": 0, "page_fallback": 5, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 11792

### Visual review

Visual verdicts (sampled Q11543-Q11547, paper-738/739):
- Q11543 MATCH - snippet shows "12 a) Draw a neat labelled circuit diagram of a single-phase dual-converter. What are (5) the different types of dual converter?"; stored "ofdual" is OCR noise.
- Q11544 PARTIAL - snippet shows only "b) A single phase full-bridge inverter has an RLC load with R = 10 Ω, L = 10 mH and C = 100 µF ... Calculate the THD of load current."; stored text merges the following three-phase rectifier, THD-definition and 7th-harmonic questions.
- Q11545 PARTIAL - snippet shows only the tail of the single-PWM inverter question ("25 mH ... Consider up to 7th harmonic only"); stored text merges the Boost converter, critical-inductance and AC voltage controller questions.
- Q11546 MATCH - snippet shows "How does x++ differ from ++x? Explain with suitable example."; stored "x+" and "#x" are OCR noise.
- Q11547 MATCH - "Explain go to and label statements with an example." matches.

## 2026-12-22T20:17:03.655811+00:00 - questions 11793-12042

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 9, "merged_text": 48, "missing_answer": 3, "missing_file": 0, "no_figure": 0, "page_fallback": 10, "placeholder_answer": 0, "short_answer": 4}
- Cursor: 12042

### Visual review

Visual verdicts (sampled Q11793-Q11797, paper-754):
- Q11793 MATCH - snippet shows "Explain the operation of a Colpitts oscillator with the help of a diagram."
- Q11794 MATCH - snippet shows "Describe the operation of a monostable multivibrator using transistors."
- Q11795 MATCH - snippet shows "Draw the functional diagram of 555 timer IC."
- Q11796 MATCH - snippet shows "Discuss the working of a UJT as an oscillator."; the stored text has the OCR typo "workins".
- Q11797 MATCH - snippet shows "With the help of a circuit diagram derive the frequency of oscillation for Hartley oscillator."; the stored text has OCR typos ("d-qrive") and a stray "(7)".

## 2026-12-22T20:47:04.507931+00:00 - questions 12043-12292

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 2, "merged_text": 48, "missing_answer": 6, "missing_file": 0, "no_figure": 0, "page_fallback": 4, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 12292

### Visual review

Visual verdicts (sampled Q12043-Q12047, paper-768):
- Q12043 MATCH - snippet shows "b) Draw the circuit diagram of a class AB push pull amplifier and explain its (6) working"; stored text is heavily garbled OCR.
- Q12044 MATCH - snippet shows "c) What is cross over distortion in amplifiers? How it is solved (4)"; stored text is garbled OCR.
- Q12045 MATCH - snippet shows "9 a) Draw the circuit diagram of a transistor shunt voltage regulator and explain its (8) working"; stored text is garbled OCR.
- Q12046 MATCH - snippet shows "b) Differentiate between line and load regulations"; stored text is garbled OCR.
- Q12047 MATCH - snippet shows "c) Draw and explain the working of a Schmitt trigger. (6)"; most of the snippet area is blank page.

## 2026-12-22T21:17:02.272704+00:00 - questions 12293-12542

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 6, "merged_text": 56, "missing_answer": 1, "missing_file": 0, "no_figure": 0, "page_fallback": 7, "placeholder_answer": 1, "short_answer": 0}
- Cursor: 12542

### Visual review

Visual verdicts (sampled Q12293-Q12297, paper-782/783):
- Q12293 MATCH - snippet shows "c) What is the difference between rule-based anomaly detection and rule-based (6) penetration identification?"; stored text matches apart from the OCR line break and "identifi cation".
- Q12294 MATCH - snippet shows "9 a) What are audit records? Discuss two types of audit records (6)"; stored text matches.
- Q12295 MATCH - snippet shows "b) What metrics are useful for profile-based intrusion detection? (6)"; stored text matches (only case differs).
- Q12296 MATCH - snippet shows "c) List and briefly define four techniques used to avoid guessable passwords. (8)" plus the section separator; no other question merged in.
- Q12297 MATCH - snippet shows "1. Write notes on SIC machine architecture. (3)"; stored text matches.

## 2026-12-22T21:47:03.076321+00:00 - questions 12543-12792

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 3, "merged_text": 53, "missing_answer": 1, "missing_file": 0, "no_figure": 0, "page_fallback": 6, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 12792

### Visual review

Visual verdicts (sampled Q12543-Q12547, paper-797):
- Q12543 MATCH - bioelectric potential of muscle cells / voltage transition question is fully present; "Module II" and "Page 1 of 2" are paper headings (stored text OCRs them as "Module ll ... Page lof2" plus junk codes).
- Q12544 MATCH - "13 a) Explain Ultrasonic method of blood pressure measurement." matches.
- Q12545 MATCH - chest-pain / ECG machine question matches; stored "thest"/"Identifo" are OCR for "chest"/"Identify".
- Q12546 MATCH - "14 a) Explain blood flow measurement using electromagnetic blood flow meter." matches.
- Q12547 MULTIPLE - snippet holds b) photoelectric plethysmograph and 15 a) machine to record bioelectric potentials of muscles merged into one row; stored text merges both.

## 2026-12-22T22:17:04.067286+00:00 - questions 12793-13042

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 7, "merged_text": 44, "missing_answer": 1, "missing_file": 0, "no_figure": 0, "page_fallback": 5, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 13042

### Visual review

Visual verdicts (sampled Q12793-Q12798, paper-815/816):
- Q12793 MATCH - snippet shows "b) Determine the convolution of the sequence using DTFT." with x1[n] = x2[n] = {1,1,1}; stored text is OCR-garbled ("xtfnl=xzfnl=.|1,1,1[").
- Q12794 MATCH - full z-transform response question present (difference equation y[n]+y[n-1]-2y[n-2]=u[n-1]+2u[n-2], initial conditions y(-1)=0.5, y(-2)=0.25); the crop extends over the mostly blank rest of page 3.
- Q12796 MATCH - "1 a) Explain Source Coding theorem and Kraft's inequality. (5)".
- Q12797 PARTIAL - snippet shows "b) A DMS X having five symbols x1, x2, x3, x4, and x5 with respective probabilities (5)"; the probability values in the stored text are cut off (they appear in Q12798's snippet).
- Q12798 MATCH - snippet shows "0.4, 0.19, 0.16, 0.15, 0.1. Construct Shannon-Fano code and calculate the efficiency and redundancy."; the leading probability list is the tail of Q12797.

## 2026-12-22T22:47:03.949434+00:00 - questions 13043-13292

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 4, "merged_text": 42, "missing_answer": 1, "missing_file": 0, "no_figure": 0, "page_fallback": 4, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 13292

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q13043-Q13047, paper-829/830):
- Q13043 PARTIAL - thin crop on the question boundary: the previous "What is state transition diagram? Explain with an example." is fully visible and the LTL line is clipped at the bottom edge.
- Q13044 MULTIPLE - snippet holds two questions: "a) What is linear temporal logic (LTL)? Give some equivalent formulas in LTL" above the target "b) Write an algorithm for constructing a semantic tableau of an LTL formula."
- Q13045 MATCH - "17 a) Define the deductive system L for linear temporal logic and write the derived (5) rules in L."; stored "X" is OCR for the script L.
- Q13046 PARTIAL - stored text merges many CS367 questions; snippet shows only "b) Prove the following:".
- Q13047 PARTIAL - snippet shows "1 Illustrate the working of centre tapped full wave rectifier circuit (5)"; the stored text also merges "Briefly explain about frequency response of amplifier.", which is not in the snippet.

## 2026-12-22T23:17:03.918632+00:00 - questions 13293-13542

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 7, "merged_text": 43, "missing_answer": 2, "missing_file": 0, "no_figure": 0, "page_fallback": 8, "placeholder_answer": 0, "short_answer": 5}
- Cursor: 13542

### Visual review

Visual verdicts (sampled Q13293-Q13297, paper-844/845):
- Q13293 MATCH - snippet shows "14 a) What are the advantages of functions? Explain how it is implemented in C Language. (4)"; stored text has OCR typos ("Wbat", "tangoage").
- Q13294 MULTIPLE - snippet is paper page 2 holding 14 b) rank-list program and PART D questions 15-17; stored question_text merges them all into one row.
- Q13295 MATCH - "Explain the operation of following instructions. a) LXI H,16bit b)LDAX B c)STAX B d) RAR" matches.
- Q13296 MATCH - "Explain the terms Machine cycle and Instruction Cycle." matches.
- Q13297 MATCH - "Draw the control word format for the I/O mode of 8255." matches.

## 2026-12-22T23:47:04.391388+00:00 - questions 13543-13792

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 3, "merged_text": 36, "missing_answer": 1, "missing_file": 0, "no_figure": 0, "page_fallback": 4, "placeholder_answer": 0, "short_answer": 4}
- Cursor: 13792

### Visual review

Visual verdicts (sampled Q13543-Q13547, paper-860):
- Q13543 MATCH - snippet shows "8. Explain the concept of stability in the sense of Liapunov."; "8." is the question number and the PART B heading follows.
- Q13544 MATCH - snippet shows the clean state-space system (x-dot = [[1,1],[1,2]]x + [[1],[0]]u, y = [1 0]x) and "Find the Eigen values of the system matrix. Is the system stable?"; stored text is OCR-garbled.
- Q13545 MATCH - snippet shows "b) Design a state feedback controller so that the closed loop poles are at -5 and -6 (7)" with the PART D heading below; the stored trailing "PART I)" is the heading OCR.
- Q13546 MATCH - snippet shows the relay-nonlinearity describing-function question in full; stored text has a junk suffix and the referenced block diagram is not in the crop.
- Q13547 MATCH - snippet shows "16 a) With the help of figures, explain 4 different types of singular points (4)"; stored text drops "4" and has the "typps" typo.

## 2026-12-23T00:17:02.689678+00:00 - questions 13793-14042

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 4, "merged_text": 45, "missing_answer": 1, "missing_file": 0, "no_figure": 0, "page_fallback": 4, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 14042

### Visual review

Visual verdicts (sampled Q13793-Q13797, paper-877):
- Q13793 MATCH - ARP request/reply encapsulated in Ethernet frames question is fully present; stored text has OCR errors in the MAC addresses (82 vs B2, 68 vs 6E) and IP punctuation (130-23 vs 130.23).
- Q13794 MULTIPLE - snippet holds two questions: "b) Which protocol is used to map physical to logical address in application layer. Briefly explain the protocol." and "17 a) Describe TCP transmission policy", merged into one row.
- Q13795 MATCH - "b) List any 5 uses of UDP. (5)" matches.
- Q13796 MATCH - "18 a) Draw the IPv6 header format. (5)" matches.
- Q13797 MULTIPLE - snippet holds two questions: "b) Compare IPv4 and IPv6 packet headers." and "19 a) What is the function of SMTP?", merged into one row; stored text OCRs "19" as "lg" and "function" as "tunction".

## 2026-12-23T00:47:03.013358+00:00 - questions 14043-14292

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 4, "merged_text": 53, "missing_answer": 3, "missing_file": 0, "no_figure": 0, "page_fallback": 4, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 14292

### Visual review

Visual verdicts (sampled Q14043-Q14047, paper-892):
- Q14043 MATCH - snippet shows "schedule and load demand if the cost of received power is Rs 24/MWh." with the two-bus system diagram and cost derivatives; the crop starts mid-line and the stored "24lI4Wh" is OCR of "24/MWh".
- Q14044 PARTIAL - snippet shows "7 What is swing equation? Derive the expression for swing equation."; stored text keeps only "What is swing equation?" behind a junk OCR prefix.
- Q14045 MULTIPLE - same snippet as Q14044 (question 7) holds both the swing-equation definition and derivation; the stored text is only the derivation line.
- Q14046 MATCH - snippet shows "8 Define steady state, dynamic and transient stability of power system. (5)" plus the PART B heading; stored text matches the question line.
- Q14047 MULTIPLE - stored question_text merges many questions (per-unit reactance, sequence impedances, zero sequence network, SLG fault, fault types); the snippet shows only "9 a) A 3φ Δ-Y transformer with rating 100kVA, 11kV/400V has its primary and secondary leakage reactance of 12Ω/phase and 0.05Ω/phase respectively."

## 2026-12-23T01:17:02.494777+00:00 - questions 14293-14542

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 4, "merged_text": 58, "missing_answer": 3, "missing_file": 0, "no_figure": 0, "page_fallback": 9, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 14542

### Visual review

Visual verdicts (sampled Q14293-Q14297, paper-905/906):
- Q14293 MATCH - snippet shows "b) Explain steps to develop a simple android application program. (10)" plus the "Page 2 of 2" footer; the rest of the page is blank.
- Q14294 MATCH - sign-magnitude / 1's complement / 2's complement representation of -7 & +6 matches; stored text carries the "Marks" prefix and "I's" OCR.
- Q14295 MATCH - "What is the significance of stack pointer in processor architecture?" matches.
- Q14296 MATCH - default register bank in 8051 and how it is changed when needed matches ("Speciff" is OCR for "Specify").
- Q14297 MATCH - difference between MOV and MOVC and between ADD and ADDC instructions matches.

## 2026-12-23T01:47:04.080044+00:00 - questions 14543-14792

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 3, "merged_text": 34, "missing_answer": 2, "missing_file": 0, "no_figure": 0, "page_fallback": 5, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 14792

### Visual review

Visual verdicts (sampled Q14544-Q14548, paper-924):
- Q14544 MATCH - "What will be the address value assigned to the symbol NEW during pass 1?" matches (stored "pass l" is OCR); snippet also shows the PART B heading.
- Q14545 MATCH - LDA #5 vs LDA FIVE question, including "Explain how each instruction is executed", is fully present.
- Q14546 MATCH - "Design an algorithm for pass 1 operations of a two pass assembler for SIC architecture." matches.
- Q14547 MATCH - "Compare the following with reference to SIC and SIC/XE machines: i. Memory ii. Instruction format" matches; stored "SICXE" is OCR of SIC/XE.
- Q14548 MATCH - full SIC/XE STL RETADR question matches, including the Location/Label/Opcode/Operand table (0000 FIRST STL RETADR); stored text flattens the table.

## 2026-12-23T02:17:02.563183+00:00 - questions 14793-15042

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 7, "merged_text": 43, "missing_answer": 4, "missing_file": 0, "no_figure": 0, "page_fallback": 8, "placeholder_answer": 0, "short_answer": 1}
- Cursor: 15042

### Visual review

Visual verdicts (sampled Q14793-Q14797, paper-937/938):
- Q14793 MATCH - snippet shows "20 a) Explain the effect of roundoff errors in FFT algorithms."; stored text is OCR noise.
- Q14794 MATCH - "b) Define IEEE floating-point number representation. Illustrate floating point addition and multiplication operations." is present; page footer "Page 3 of 3" and blank space included.
- Q14795 PARTIAL - snippet shows only "1 a) List any three important milestones in the development of the field of robotics. (3)" while the row's question_text merges many questions (1 a-c, 2 a-b, 3 a-b).
- Q14796 MATCH - "4 a) What are the functions of a robotic vision system? List two applications where vision systems can be employed in robots" matches.
- Q14797 MATCH - "b) A homogenous transformation matrix can be used to represent rigid motion. (5) Explain." matches.

## 2026-12-23T02:47:04.028560+00:00 - questions 15043-15292

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 7, "merged_text": 42, "missing_answer": 3, "missing_file": 0, "no_figure": 0, "page_fallback": 8, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 15292

### Visual review

Visual verdicts (sampled Q15043-Q15047, paper-953):
- Q15043 PARTIAL - snippet shows "2 Determine the step response of the system whose impulse response is given by h(t) = u(t + 3) + u(t − 3)."; the stored text also appends "Explain Dirichlet's conditions for existence of Fourier transform.", which is not in the snippet.
- Q15044 PARTIAL - snippet shows only "trigonometric form of Fourier series"; the stored "Define" lead-in and "State Nyquist criterion for sampling." are not visible.
- Q15045 PARTIAL - snippet shows "frequency and sampled version of analog signal. The analog signal is given by xa(t) = 5cos50πt + 2sin200πt"; the stored "Determine the minimum sampling" opening is cut off at the left edge (stored text also OCR-garbled).
- Q15046 MATCH - "List the properties of region of convergence of Z transform." matches.
- Q15047 MATCH - snippet shows "Prove that Z transform does not exists for x(n) = (1/2)^n u(n) + (1/2)^n u(-n − 1)"; the stored text is the same question OCR-garbled.

## 2026-12-23T03:17:02.932762+00:00 - questions 15293-15542

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 7, "merged_text": 44, "missing_answer": 5, "missing_file": 0, "no_figure": 0, "page_fallback": 7, "placeholder_answer": 0, "short_answer": 2}
- Cursor: 15542

### Visual review

Visual verdicts (sampled Q15293-Q15297, paper-968):
- Q15293 PARTIAL - stored question_text merges a whole EC404 page (several questions); the snippet shows only 1 a) "Explain how the diversity is enhancing the performance of radio wave propagation? With necessary diagrams explain space diversity and frequency diversity in communication system."
- Q15294 PARTIAL - snippet is cropped to "with LED and LCD display systems." plus the PART B heading; the stored "Compare it" lead-in is cut off at the left edge.
- Q15295 MATCH - snippet shows "4 a) Explain the block diagram of a satellite repeater. (8)".
- Q15296 MATCH - snippet shows "b) Compare the features of mobile standards from 1G to 4G. (7)"; stored text is OCR-garbled ("Cornpare the f6atures").
- Q15297 MATCH - snippet shows "5 a) Explain with block diagram Direct to Home Satellite Systems. (7)".

## 2026-12-23T03:47:02.863290+00:00 - questions 15543-15792

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 5, "merged_text": 41, "missing_answer": 5, "missing_file": 0, "no_figure": 0, "page_fallback": 5, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 15792

### Visual review

Visual verdicts (sampled Q15543-Q15547, paper-981):
- Q15543 MATCH - snippet shows "1 Using the first principles, explain the operation of a Van de Graff generator. (5)"; stored text has a junk "Marks" prefix and OCR truncates "Graff" to "Gra".
- Q15544 MATCH - "Outline the principle of operation of a resonant transformer?" matches (stored text lacks the question mark).
- Q15545 MATCH - "4 Explain two methods of measuring impulse current." matches.
- Q15546 MATCH - "5 Explain the method of measuring the RIV in a power apparatus." matches.
- Q15547 MATCH - define-terms list (partial discharge, inception/extinction voltage, magnitude, quadratic rate) matches, wrapped over two lines.

## 2026-12-23T04:17:07.456611+00:00 - questions 15793-16042

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 5, "merged_text": 39, "missing_answer": 3, "missing_file": 0, "no_figure": 0, "page_fallback": 9, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 16042

### Visual review

Visual verdicts (sampled Q15793-Q15797, paper-996):
- Q15793 MATCH - snippet shows "Programming (IAP)." matching the stored text.
- Q15794 MISMATCH - snippet is a blank white strip; the reverse-engineering question is not visible.
- Q15795 MISMATCH - snippet is a blank white strip; the seat-belt sequential-model question is not visible.
- Q15796 MISMATCH - snippet is a blank white strip; the MicroC/OS-II interrupt-handling question is not visible.
- Q15797 MISMATCH - snippet is a blank white strip; the embedded-OS trends question is not visible.

## 2026-12-23T04:47:03.894651+00:00 - questions 16043-16292

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 3, "merged_text": 50, "missing_answer": 2, "missing_file": 0, "no_figure": 0, "page_fallback": 3, "placeholder_answer": 0, "short_answer": 4}
- Cursor: 16292

### Visual review

Visual verdicts (sampled Q16043-Q16047, paper-1010):
- Q16043 MULTIPLE - snippet holds the target Lyapunov-stability question plus the PART B and Module -1 headings and 11 a) block-diagram-reduction question with its figure.
- Q16044 MATCH - full root-locus question with G(s)=K/(s(s+2)(s+4)); stored question_text is OCR-garbled.
- Q16045 MATCH - "b) Differentiate between phase margin and gain margin." matches.
- Q16046 MATCH - full Bode-plot question with G(s)=Ks²/((1+0.2s)(1+0.02s)) and gain crossover frequency 5 rad/sec; stored text is OCR-garbled.
- Q16047 MATCH - characteristic equation s³+3s²+9s+K=0 and "Find the values of K for the system to be stable." match; the Module -4 heading follows.

## 2026-12-23T05:17:12.602742+00:00 - questions 16293-16542

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 9, "merged_text": 42, "missing_answer": 4, "missing_file": 0, "no_figure": 0, "page_fallback": 10, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 16542

### Visual review

Visual verdicts (sampled Q16293-Q16297, paper-1028):
- Q16293 MATCH - snippet shows "1. To raise the valve through 50 mm during 120° rotation of the cam;"; stored "l20o"/"6 10" are OCR artifacts.
- Q16294 MATCH - snippet shows "2. To keep the valve fully raised through next 30°;"; stored "valverfully" is an OCR merge.
- Q16295 MULTIPLE - snippet merges the rest of the cam-profile question (3./4., roller and shaft diameters, profile drawing) with the separate symmetrical circular cam question; stored text merges both.
- Q16296 MATCH - snippet shows "a) When it contacts with the flank of the cam," matching the stored text (minus the "a)" marker).
- Q16297 MULTIPLE - snippet holds the tail "b) When it rests on the nose of the cam." plus the next question (20° involute pinion/gear, module 8 mm, addendum 10 mm); stored text merges them and loses some numbers.

## 2026-12-23T05:47:03.516928+00:00 - questions 16543-16792

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 4, "merged_text": 60, "missing_answer": 2, "missing_file": 0, "no_figure": 0, "page_fallback": 7, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 16792

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q16543-Q16547, paper-1045):
- Q16543 MATCH - snippet shows "b) Explain the forging defects with neat sketches." plus the "Module -5" heading.
- Q16544 MATCH - snippet shows "19 a) Describe 3-2-1 principle of location with neat sketches." (stored text has OCR "3-2-I" and "principl.e").
- Q16545 MATCH - snippet shows "b) Explain the locating methods based on locating surfaces."
- Q16546 MATCH - snippet shows "20 a) Explain the principles of clamping and discuss any two clamping methods." (stored text merges "anytwo").
- Q16547 MATCH - snippet shows "b) Describe the different types of shearing dies with neat sketches."; the page footer and "***" end marker are also in the crop.

## 2026-12-23T06:17:04.430838+00:00 - questions 16793-17042

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 6, "merged_text": 58, "missing_answer": 4, "missing_file": 0, "no_figure": 0, "page_fallback": 6, "placeholder_answer": 0, "short_answer": 1}
- Cursor: 17042

### Visual review

Visual verdicts (sampled Q16793-Q16797, paper-1060):
- Q16793 PARTIAL - thin strip clipped top and bottom; only "The natural frequency of damp..." is legible.
- Q16794 PARTIAL - thin strip clipped; only "Logarithmic decrement" is legible.
- Q16795 MULTIPLE - snippet holds two separate questions (5 "The ratio of two consecutive amplitudes" and the 10-mark 4 kg viscous-medium machine part) merged into one row.
- Q16796 PARTIAL - thin strip clipped; shows only the previous line's tail ("force transmitted to the foundation at resonance") and the start "12 a) What is..." of the target.
- Q16797 MULTIPLE - snippet holds the previous question's a) whirling-speed line plus the target b) calculation ("Calculate the whirling speed of a shaft 20 mm diameter...").

## 2026-12-23T06:47:02.972408+00:00 - questions 17043-17292

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 9, "merged_text": 44, "missing_answer": 3, "missing_file": 0, "no_figure": 0, "page_fallback": 11, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 17292

### Visual review

Visual verdicts (sampled Q17043-Q17047, paper-1079):
- Q17043 MATCH - snippet shows "8 a) List any four types of cranes. (2)".
- Q17044 MATCH - snippet shows "b) Explain conveyor system with suitable sketches and examples. List the industries where they are typically used? (8)"; stored text carries an OCR junk tail (";otsR'; f$u;-'*r:$;z Page lof2 0dn0ME47605200r").
- Q17045 MULTIPLE - snippet is a full page holding questions 9 a) through 14 b); stored question_text is only 9 a) "List the key factors influencing the selection of material handling system in a plant."
- Q17046 MULTIPLE - snippet holds 9 a), 9 b) and 10 a); stored question_text merges 9 b) and 10 a).
- Q17047 MATCH - snippet shows "b) Justify the selection of a material handling system and equipment for a coal mining plant. (8)"; stored "Justifu" and "(S)" are OCR.

## 2026-12-23T07:17:02.658846+00:00 - questions 17293-17542

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 6, "merged_text": 51, "missing_answer": 2, "missing_file": 0, "no_figure": 0, "page_fallback": 6, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 17542

### Visual review

Visual verdicts (sampled Q17293-Q17297, paper-1096):
- Q17293 PARTIAL - snippet shows only "6 Explain the condition for the existence of DTFT"; the stored question_text appends "What is zero padding?" from the next question.
- Q17294 PARTIAL - snippet shows "7 What is zero padding? Why is it used?"; the stored question_text keeps only the second sentence.
- Q17295 MATCH - "List out the properties of DFT" matches.
- Q17296 MATCH - "Explain the differences and similarities between DIT and DIF algorithms" matches.
- Q17297 MATCH - "Compute 4-point DFT of a sequence x(n) = {0,1,2,3} using DIT algorithm" matches (stored "I" is OCR of 1); the crop also shows the PART B heading and Module I.

## 2026-12-23T07:47:08.031803+00:00 - questions 17543-17792

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 6, "merged_text": 38, "missing_answer": 3, "missing_file": 0, "no_figure": 0, "page_fallback": 8, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 17792

### Visual review

Visual verdicts (sampled Q17543-Q17547, paper-1116):
- Q17543 MULTIPLE - stored question_text merges a whole HS200 page (break-even sales, shutdown point, oligopoly, monopoly vs monopolistic demand curves, inflation policy, circular flow, NDP/NNP) into one row; the snippet shows only the break-even question a)/b), cut at the top.
- Q17544 MATCH - payback question with the Project A/B cashflow tables is fully visible; stored text flattens the tables and drops the cashflow values.
- Q17545 MATCH - snippet shows "b) Point out any four merits of NPV method."; stored "NpV" is OCR.
- Q17546 MATCH - "10 a) Examine the four principles by which decisions are taken under uncertainty." matches.
- Q17547 PARTIAL - thin strip clipped at the bottom; only the start "b) What is a decision tree? Explain th..." is visible, so the procedure part of the stored question is cut off.

## 2026-12-23T08:17:03.325860+00:00 - questions 17793-18042

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 6, "merged_text": 34, "missing_answer": 3, "missing_file": 0, "no_figure": 0, "page_fallback": 6, "placeholder_answer": 0, "short_answer": 1}
- Cursor: 18042

### Visual review

Visual verdicts (sampled Q17793-Q17797, paper-1132):
- Q17793 MATCH - snippet shows "b) Explain any three combustion chamber designs of CI engines with neat sketches."; stored "ofcl" is OCR for "of CI".
- Q17794 MATCH - snippet shows "19 a) Compare air refrigeration and vapour compression refrigeration systems with P-V or T-S diagrams."; stored "reffigeration" is OCR.
- Q17795 MATCH - snippet shows "b) Identify and describe six factors that influence human comfort."
- Q17796 MATCH - snippet shows "20 a) Clarify the concept of winter air conditioning and explain how it functions to provide comfort in cold conditions."
- Q17797 MATCH - full air-conditioning plant question (40 m3/min, DBT 21°C, 55% RH; outside 28°C, 60% RH) is visible; stored text is OCR-garbled ("55°0/o RII"); the crop also carries the "Page 3 of 3" footer.

## 2026-12-23T08:47:03.182769+00:00 - questions 18043-18292

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 5, "merged_text": 42, "missing_answer": 3, "missing_file": 0, "no_figure": 0, "page_fallback": 5, "placeholder_answer": 0, "short_answer": 1}
- Cursor: 18292

### Visual review

Visual verdicts (sampled Q18043-Q18047, paper-1150):
- Q18043 MATCH - snippet shows "3 What is the sequence of operation of Liquid Penetrant Testing?" matching the stored text.
- Q18044 MATCH - snippet shows "4 Explain the properties of liquid penetrant?" matching the stored text.
- Q18045 MATCH - snippet shows "5 List down the procedure for a Magnetic Particle Inspection?" matching the stored text.
- Q18046 MATCH - snippet shows "6 Explain the application of Magnetic Particle Inspection?" matching the stored text.
- Q18047 MATCH - snippet shows "7 Describe the basic principle for Ultrasonic Testing?" matching the stored text.

## 2026-12-23T09:17:03.907697+00:00 - questions 18293-18542

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 6, "merged_text": 43, "missing_answer": 1, "missing_file": 0, "no_figure": 0, "page_fallback": 6, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 18542

### Visual review

Visual verdicts (sampled Q18293-Q18297, paper-1164):
- Q18293 MATCH - snippet shows "b) Explain how greenhouse effect has been used for our advantage in various solar power generation units? (4)"; stored text only reorders the (4) marks.
- Q18294 PARTIAL - snippet shows only "c) Explain with diagrams the various concentrating solar power collectors? (6)"; stored question_text appends "Explain about the flat plate solar collector using a diagram?" which is not in the crop.
- Q18295 PARTIAL - snippet is clipped at the left edge: only "merits and demerits of the above collector system?" is visible; the "What are the (7)" lead-in is cut off.
- Q18296 MATCH - snippet shows "b) Explain and compare the various conventional and non-conventional sources (4) of energy."; stored "ofenergy" is an OCR spacing artifact.
- Q18297 MATCH - snippet shows "c) Hydroelectric power plants have been significant in electricity generation in (4)"; stored "bees'" and "'in" are OCR artifacts.

## 2026-12-23T10:17:04.481282+00:00 - questions 18543-18792

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 6, "merged_text": 56, "missing_answer": 5, "missing_file": 0, "no_figure": 0, "page_fallback": 8, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 18792

### Visual review

Visual verdicts (sampled Q18543-Q18547, paper-1184):
- Q18543 MATCH - snippet shows "b) Explain the construction and principle of CMM. (4)".
- Q18544 MATCH - snippet shows "c) Mention the disadvantages of CMM. (2)"; stored text carries page-header junk ("3 Hours Marks PARTC") and the crop includes the "Page 1 of 2" footer.
- Q18545 MATCH - snippet shows "9 a) With suitable example explain the elements of generalized measurement system. (6)"; stored "(6) system." is a small OCR reorder.
- Q18546 MULTIPLE - snippet holds two questions ("b) Write short notes on accuracy and precision with examples. (4)" and "10 a) Explain first-order system with suitable examples (4)") merged into one row.
- Q18547 MATCH - snippet shows "b) Write short notes on signal conditioning stage. (3)".

## 2026-12-23T10:46:55.028776+00:00 - questions 18793-19042

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 6, "merged_text": 46, "missing_answer": 4, "missing_file": 0, "no_figure": 0, "page_fallback": 7, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 19042

### Visual review

Visual verdicts (sampled Q18793-Q18797, paper-1199):
- Q18793 MATCH - snippet shows "17 a) With a neat sketch explain the working of an open cycle OTEC system (7)"; stored "orEC" is OCR.
- Q18794 MULTIPLE - snippet holds two questions ("b) Explain any two methods to harness wave energy from ocean with neat sketch (7)" and "18 a) With a neat sketch explain the Anderson cycle OTEC plant") merged into one row.
- Q18795 MATCH - snippet shows "b) Explain with a neat sketch the working of liquid dominated Flashed steam (7) Hydrothermal system"; stored "(T)" is OCR of the marks annotation.
- Q18796 MATCH - snippet shows "19 a) What are the different gasifiers used in the conversion of biomass to energy? (7)".
- Q18797 MATCH - snippet shows "b) What are the different environmental challenges in biomass processing (7) technologies?"; the stored trailing "oji" is OCR junk.

## 2026-12-23T11:16:55.467697+00:00 - questions 19043-19292

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 6, "merged_text": 48, "missing_answer": 4, "missing_file": 0, "no_figure": 0, "page_fallback": 6, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 19292

### Visual review

Visual verdicts (sampled Q19043-Q19047, paper-1216/1217):
- Q19043 MATCH - snippet shows the full volumetric-efficiency expression question (wrapped over two lines); stored text matches.
- Q19044 MATCH - snippet shows "11 a) What are the advantages and disadvantages of multistage compression?" (4-mark annotation at the right edge).
- Q19045 MATCH - snippet shows the full geometric-mean minimum-work proof question (wrapped); stored "cornpressor" is OCR noise.
- Q19046 PARTIAL - snippet shows only "12 a) Define slip factor and pressure coefficient in centrifugal compressors" plus the "Page 2 of 3" footer; stored question_text merges several following axial/centrifugal compressor questions into one row.
- Q19047 MATCH - snippet shows "1 Suggest three applications of Hall effect sensor in mechatronic systems. (3)"; the stored "Marks" prefix is the marks column.

## 2026-12-23T11:46:55.859195+00:00 - questions 19293-19542

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 4, "merged_text": 47, "missing_answer": 4, "missing_file": 0, "no_figure": 0, "page_fallback": 7, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 19542

### Visual review

Visual verdicts (sampled Q19293-Q19297, paper-1229):
- Q19293 MATCH - snippet shows the full double-pipe counter-flow heat-exchanger question (65 kg/min, water 50°C→75°C, oil 1.780 kJ/kg.K, 115°C→70°C, U=340 W/m²K); stored text is OCR-garbled ("aJ", "ratqof", "dpuble", "lrgat", "I l5oC").
- Q19294 MULTIPLE - snippet holds two questions ("b) What is the difference between film and dropwise condensation? Which is more effective mechanism of heat transfer?" and "17 a) A glass plate 30 cm square ... calculate the energy absorbed in the glass and the energy transmitted.") merged into one row; the "Module IV" heading is between them.
- Q19295 MULTIPLE - snippet holds two questions ("b) Explain Planck's distribution law" and "18 a) Two very large parallel plates ... Find (i) net radiation heat exchange between the plates (ii) temperature of the shield at thermal equilibrium") merged into one row; the paper's "OR" separator is also visible.
- Q19296 MATCH - snippet shows "b) Define radiation shape factor. Discuss any five properties of radiation shape factor. (7)".
- Q19297 MATCH - snippet shows "19 a) Explain the dimensionless numbers for forced convection mass transfer (7)".

## 2026-12-23T12:16:55.899383+00:00 - questions 19543-19792

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 7, "merged_text": 50, "missing_answer": 5, "missing_file": 0, "no_figure": 0, "page_fallback": 8, "placeholder_answer": 0, "short_answer": 5}
- Cursor: 19792

### Visual review

Visual verdicts (sampled Q19543-Q19547, paper-1248):
- Q19543 MATCH - snippet shows "7 a) A thick walled closed end cylinder has internal and external diameter as 200 mm and 800 mm. The cylinder is subjected to an internal fluid pressure of 150 MPa."; stored text matches (the "(8)" is the marks annotation).
- Q19544 PARTIAL - snippet shows the full question including "maximum shear stress. Also find the increase in internal diameter due to the fluid pressure"; stored text keeps only "principle stresses and fluid pressure".
- Q19545 MISMATCH - snippet is a blank white strip; the connecting-rod design question is not visible.
- Q19546 MATCH - snippet shows "8 a) Select a V belt drive to connect a 15 kW, 2880 rpm motor to a centrifugal pump, running approximately 2400 rpm for a service of 18 hours per day. Centre distance is approximately 400 mm. Assume the pitch diameter of the driving pulley as 125 mm."; stored text matches (with OCR spacing in "approximat ely").
- Q19547 MISMATCH - snippet is a blank white strip; the centrifugal-tension question is not visible.

## 2026-12-23T12:46:55.357050+00:00 - questions 19793-20042

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 11, "merged_text": 33, "missing_answer": 8, "missing_file": 0, "no_figure": 0, "page_fallback": 10, "placeholder_answer": 0, "short_answer": 1}
- Cursor: 20042

### Visual review

Visual verdicts (sampled Q19794-Q19798, paper-1268):
- Q19794 MULTIPLE - snippet holds both "Define energy management." and "Discuss the significance of electrical load management." merged into one row.
- Q19795 MULTIPLE - same merged snippet; the load-management question shares the crop with the energy-management question.
- Q19796 MISMATCH - snippet is a blank white strip; the energy-efficient-motor features question is not visible.
- Q19797 MATCH - snippet shows "3 Illustrate blow down process in boilers. (5)".
- Q19798 MISMATCH - snippet is a blank white strip; the waste-heat-recovery question is not visible.

## 2026-12-23T13:16:55.480227+00:00 - questions 20043-20292

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 7, "merged_text": 33, "missing_answer": 3, "missing_file": 0, "no_figure": 0, "page_fallback": 9, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 20292

### Visual review

Visual verdicts (sampled Q20043-Q20047, paper-1282):
- Q20043 MISMATCH - snippet is a blank white strip; the PROFIBUS vs Modbus comparison question is not visible.
- Q20044 MISMATCH - snippet is a blank white strip; the DCS redundancy question is not visible.
- Q20045 MISMATCH - snippet is a blank white strip; the centralised vs decentralised control question is not visible.
- Q20046 MISMATCH - snippet is a blank white strip; the operator/engineering interface question is not visible.
- Q20047 MATCH - snippet shows "10 Distinguish the roles of distributed control systems, supervisory control and data acquisition systems and programmable logic controllers in industrial automation. (3)"; the crop also carries the PART B heading and Module I.

## 2026-12-23T13:46:56.783917+00:00 - questions 20293-20542

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 4, "merged_text": 37, "missing_answer": 1, "missing_file": 0, "no_figure": 0, "page_fallback": 4, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 20542

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q20293-Q20297, paper-1298):
- Q20293 MATCH - snippet shows "Explain the energy management opportunities in electrolytic process?" matching the stored text.
- Q20294 PARTIAL - snippet shows the first line ("Define boiler system and list down the opportunities to improve the operating" with the (5) marks); the question continues as Q20295 ("efficiency of boiler system").
- Q20295 PARTIAL - snippet is only the continuation "efficiency of boiler system" with no question number; stored text carries a junk "Hours Marks" prefix.
- Q20296 MATCH - waste-heat recovery installation factors question matches (two-line wrap with the (5) marks inline).
- Q20297 PARTIAL - snippet shows the cogeneration principle/benefits question; stored text appends "Define energy audit." from the next question.

## 2026-12-23T14:16:56.749288+00:00 - questions 20543-20792

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 7, "merged_text": 46, "missing_answer": 3, "missing_file": 0, "no_figure": 0, "page_fallback": 15, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 20792

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q20543-Q20548, paper-1312):
- Q20543 PARTIAL - snippet shows "What is entropy? Prove that entropy is a property of a system"; stored text keeps only the second part.
- Q20544 MATCH - snippet shows "Explain Degree of Dryness fraction and Degree of wetness Fraction"; stored text carries trailing OCR junk.
- Q20546 MATCH - snippet shows "Explain different Equation of states associated to predict real gas behavior".
- Q20547 PARTIAL - snippet shows only "What is Amagat's Laws of additive volumes?"; stored text appends "Define Gibbs and Helmholtz function." from the next question.
- Q20548 PARTIAL - snippet shows "Define Gibbs and Helmholtz function. Give its significance on chemical reaction."; stored text keeps only the significance half (crop also includes the PART B heading and Module -1).

## 2026-12-23T14:46:56.389621+00:00 - questions 20793-21042

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 7, "merged_text": 32, "missing_answer": 2, "missing_file": 0, "no_figure": 0, "page_fallback": 7, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 21042

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q20793-Q20797, paper-1327):
- Q20793 PARTIAL - snippet shows only "weight of 192.2 gm/mol. Calculate its atomic radius"; stored text also prepends "2 a) Explain the mechanism of crystallization in pure metals." from the next row.
- Q20794 PARTIAL - snippet shows "2 a) Explain the mechanism of crystallization in pure metals. What factors favour fine grain size? (6)"; stored text merges several other questions and omits the crystallization part.
- Q20795 MULTIPLE - snippet merges "b) Describe the procedure for metallographic specimen preparation?" with "Name any two etchants. (8)"; stored text keeps only the etchants question.
- Q20796 MATCH - snippet shows "5 a) Justify the need of Heat treatment processes for metals. Explain with neat sketch TTT diagram for heat treatment of steel. (8)".
- Q20797 MATCH - snippet shows "b) What is critical cooling rate? (2)".

## 2026-12-23T15:16:55.266188+00:00 - questions 21043-21292

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 7, "merged_text": 38, "missing_answer": 0, "missing_file": 0, "no_figure": 0, "page_fallback": 7, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 21292

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q21043-Q21047, paper-1345):
- Q21043 PARTIAL - snippet shows "Define a thermodynamic system. Explain the significance of the state postulate."; stored text also appends "What is a quasi-static process?", the opening of Q21044's snippet.
- Q21044 MULTIPLE - snippet shows "What is a quasi-static process? Why it is considered to be important?"; stored text keeps only the second question.
- Q21045 PARTIAL - snippet shows only "Give the comparison between work and heat."; stored text also appends "Define a flow energy.", the opening of Q21046's snippet.
- Q21046 MULTIPLE - snippet shows "Define a flow energy. Write the equations for the total energy of a non-flowing fluid and a flowing fluid."; stored text keeps only the equations part.
- Q21047 MATCH - snippet shows the full Clausius statement / heat-work conversion question, matching stored text.

## 2026-12-23T15:46:55.393130+00:00 - questions 21293-21542

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 8, "merged_text": 38, "missing_answer": 2, "missing_file": 0, "no_figure": 0, "page_fallback": 9, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 21542

### Visual review

Visual verdicts (sampled Q21293-Q21297, paper-1363):
- Q21293 PARTIAL - snippet shows only "3 Bring out the difference between consensus and controversy."; the stored text's opening "Define courage." is not visible.
- Q21294 MATCH - snippet shows "4 List out different types of inquiries which can be adopted to resolve moral issues."; the stored question_text is truncated after "adopted issues.".
- Q21295 MATCH - snippet shows "5 How does learning from the past help an engineer to correct the mistakes in the process of designing? (3)".
- Q21296 MATCH - snippet shows "6 What are the advantages of codes of ethics? (3)".
- Q21297 MATCH - snippet shows "7 Explain conflicts of interests with an example. (3)".

## 2026-12-23T16:16:56.217840+00:00 - questions 21543-21792

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 3, "merged_text": 36, "missing_answer": 1, "missing_file": 0, "no_figure": 0, "page_fallback": 3, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 21792

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q21543-Q21547, paper-1379):
- Q21543 MATCH - snippet shows "1 What types of stresses are induced in shafts? (3)".
- Q21544 MISMATCH - snippet is a blank white strip; the connecting-rod manufacturing question is not visible.
- Q21545 MATCH - snippet shows "3 Why are clutches usually designed on the basis of uniform wear? (3)".
- Q21546 MATCH - snippet shows "4 What is a differential band brake? (3)".
- Q21547 MISMATCH - snippet is a blank white strip; the lubricant-properties question is not visible.

## 2026-12-23T16:46:56.326216+00:00 - questions 21793-22042

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 5, "merged_text": 25, "missing_answer": 1, "missing_file": 0, "no_figure": 0, "page_fallback": 6, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 22042

### Visual review

Visual verdicts (sampled Q21793-Q21797, paper-1393):
- Q21793 MATCH - snippet shows "b) The autocorrelation function of a random telegraph signal process ... R(τ) = 9e^-2a|τ|. Find the corresponding power spectral density function and power of the process. PART C"; stored text garbles the formula as "9e-2ofrl".
- Q21794 MULTIPLE - snippet merges 7 a) (tpm [[0,1],[0.5,0.5]], P(0) = [1/2 1/2]; one-step and steady-state distribution) with b) (3-state tpm, P(0) = (0.7,0.2,0.1); find P(X2) = 3 and P(X2 = 2, X3 = 3, X4 = 3, X5 = 2)); stored text merges both with garbled matrices.
- Q21795 MATCH - snippet shows "c) Suppose that customers arrive at a shop according to Poisson process with a mean rate of 3 per minute ... 2 minutes (a) exactly 4 customers arrive (b) more than 4 customers arrive"; stored text has OCR typos ("anive", missing "4" in part b).
- Q21796 MATCH - snippet shows "8 a) Evaluate the integral of dx/x using Simpson's 1/3 rule. (Take h = 0.25)"; stored text is badly OCR-garbled ("Evaluate f, g uring Simpson's | rule").
- Q21797 MATCH - snippet shows "b) Use Runge-Kutta method of order 4 to approximate the value at x = 0.2 for y' = x - y², y(0) = 1. (Take h = 0.2)"; stored text is OCR-degraded ("order", "!' = x - Yz, Y(o) = l'") but the same question.

## 2026-12-23T17:16:55.034725+00:00 - questions 22043-22292

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 6, "merged_text": 39, "missing_answer": 8, "missing_file": 0, "no_figure": 0, "page_fallback": 12, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 22292

### Visual review

Visual verdicts (sampled Q22043-Q22047, paper-1408/1409):
- Q22043 MATCH - compressible-flow visualisation techniques question matches; the snippet carries the "(10)" marks annotation.
- Q22044 MATCH - open-type and closed-type wind tunnel question matches ("14 a)", "(6)").
- Q22045 MATCH - hot-wire anemometer constant-current vs constant-temperature question matches; trailing "****" is the paper's end marker.
- Q22046 MATCH - junk entry: snippet is the page footer "Page 2 of 2" and the stored text is its OCR ("Page 2 ofZ"); not a real question.
- Q22047 MATCH - "Write any three uses of slotter machine." matches.

## 2026-12-23T17:46:54.795957+00:00 - questions 22293-22542

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 4, "merged_text": 37, "missing_answer": 5, "missing_file": 0, "no_figure": 0, "page_fallback": 5, "placeholder_answer": 0, "short_answer": 2}
- Cursor: 22542

### Visual review

Visual verdicts (sampled Q22293-Q22297, paper-1425/1426):
- Q22293 PARTIAL - snippet shows "b) What is the purpose of inline functions in C++? Write the syntax for creating an inline function. Also give any four reasons that the compiler may reject the request for inlining."; stored text omits the first lead-in sentence.
- Q22294 MATCH - snippet shows "8 a) Write a C++ program to search a given number in an array (5)"; stored text matches (mark "(5)" sits at the trimmed edge).
- Q22295 MULTIPLE - snippet merges "b) Discuss multiple inheritance giving its syntax and an example.", PART C header, Q9 (define inherent/rounding/truncation/absolute/relative errors), Q10 (Gauss-Seidel program), Q11 (Aitken's method table) and Q12 (second degree parabola data); stored text is the same merged blob.
- Q22296 MATCH - snippet shows "1 Define 'respect for others'. (2)"; stored text matches.
- Q22297 MATCH - snippet shows "2 Describe 'Living peacefully'. (3)"; stored text matches apart from a trailing comma.

## 2026-12-23T18:16:58.194319+00:00 - questions 22543-22792

- Checked: 250
- New issues: 5
- Flags: {"junk_text": 4, "merged_text": 48, "missing_answer": 2, "missing_file": 0, "no_figure": 0, "page_fallback": 6, "placeholder_answer": 0, "short_answer": 1}
- Cursor: 22792

### Visual review

Visual verdicts (sampled Q22543-Q22547, paper-1445):
- Q22543 MATCH - snippet shows "10 Explain the describing function analysis of non-linear systems." plus the PART B heading.
- Q22544 MATCH - Routh's stability criterion question with both polynomials i) S³+6S²+4S+100=0 ii) S⁵+S⁴+2S³+2S²+15=0; stored text is OCR-mangled ("|5" for 15).
- Q22545 PARTIAL - snippet shows only b) first-order time response with unit step input and 15 a) unity-feedback G(s)=K/(S(S²+4S+13)); the stored text merges the root-locus and Bode/stability questions from later rows.
- Q22546 MATCH - snippet shows "17 a) Obtain the state space representation of d³y/dt³ + 6 d²y/dt² + 11 dy/dt + 10y = 8u(t)"; stored question_text is OCR junk.
- Q22547 MATCH - snippet shows "b) Which are the canonical forms for parallel decomposition? Using any one canonical form method, generate the state model for Y(S)/U(S) = (S+3)/(S²+3S+2)"; stored text OCRs "parallel" as "para!ie!" and drops the (S+3) numerator.

## 2026-12-23T18:46:57.248217+00:00 - questions 22793-23042

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 3, "merged_text": 50, "missing_answer": 4, "missing_file": 0, "no_figure": 0, "page_fallback": 2, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 23042

### Visual review

Visual verdicts (sampled Q22793-Q22797, paper-1463):
- Q22793 MATCH - snippet shows "GF(2³). Represent it in power, polynomial and tuple form." and "b) Given the generator matrix of a systematic Linear Block Code as,"; stored "GF(23)" is the flattened superscript and the "b)" prefix is dropped.
- Q22794 MATCH - snippet shows "(i) Find the error correction capability of the code." and "(ii) Construct standard array and decode r = [111110]."; stored text has the OCR typo "Conistruct" and repeats "(i)".
- Q22795 MATCH - snippet shows the modulo-7 field question plus the syndrome-table part with the parity matrix P and the decode/decoder-circuit subitems; stored text flattens the matrix into prose.
- Q22796 PARTIAL - snippet shows only 17 a) (i) codeword, (ii) parity check polynomial, (iii) encoder circuit; the stored text's "Write short note on BCH code..." part is not visible.
- Q22797 PARTIAL - snippet shows only 18 a) (correct the single error, draw the decoder circuit); the stored text's "Explain in detail ... encoding procedure of a systematic and non-systematic cyclic code" is not visible.

## 2026-12-23T19:16:55.323211+00:00 - questions 23043-23292

- Checked: 250
- New issues: 2
- Flags: {"junk_text": 3, "merged_text": 64, "missing_answer": 4, "missing_file": 0, "no_figure": 0, "page_fallback": 9, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 23292

### Visual review

Visual verdicts (sampled Q23043-Q23047, paper-1475):
- Q23043 MATCH - snippet shows the full assignment-vs-equality operator question.
- Q23044 MATCH - snippet shows "Write a C program to find the sum of digits of a number" (with the (5) marks).
- Q23045 MATCH - snippet shows "Point out the differences between structure and union".
- Q23046 MATCH - snippet shows the string-length program question (wrapped; (5) marks at the edge).
- Q23047 MATCH - snippet shows "Explain the concept of recursion with an example".

## 2026-12-23T19:46:55.121534+00:00 - questions 23293-23542

- Checked: 250
- New issues: 1
- Flags: {"junk_text": 2, "merged_text": 63, "missing_answer": 2, "missing_file": 0, "no_figure": 0, "page_fallback": 4, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 23542

### Visual review

Visual verdicts (sampled Q23293-Q23297, paper-1485/1486):
- Q23293 MATCH - snippet shows "b. A solid shaft of 80mm diameter is transmitting 100kW power at 200rpm." with the 10-mark annotation; stored text matches.
- Q23294 MATCH - snippet shows the maximum shear stress / angle of twist question for 6 m with modulus 8x10⁴ N/mm²; stored "8x10*N/mm?," is OCR garble; the crop also carries the "Page 4 of 4" footer.
- Q23295 MATCH - snippet shows "Define plane stress and plane strain? Give an example for both the conditions."
- Q23296 MATCH - snippet shows the direction cosines of a plane / Cauchy's stress equations question.
- Q23297 MATCH - snippet shows "Define the following terms (a) Longitudinal Strain, (b) Lateral Strain and (c)" matching the stored truncated text.

## 2026-12-23T20:16:56.504084+00:00 - questions 23543-23792

- Checked: 250
- New issues: 1
- Flags: {"junk_text": 3, "merged_text": 61, "missing_answer": 4, "missing_file": 0, "no_figure": 0, "page_fallback": 7, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 23792

### Visual review

Visual verdicts (sampled Q23543-Q23547, paper-1498):
- Q23543 PARTIAL - snippet shows only "11 a) Explain the anatomy of a robotic manipulator with a neat diagram. (7)"; the stored text's second half (end effector types and their selection) is not visible.
- Q23544 MATCH - "12 a) Explain how degrees of freedom influence the complexity of tasks a robotic manipulator can perform, with examples. (6)" matches.
- Q23545 MATCH - "b) Describe how PPP, RPP, RRP, and RRR robot configurations differ in structure and movement capabilities. (8)" matches; the crop also carries the "Module II" heading and "Page 1 of 2" footer.
- Q23546 MATCH - "13 a) Discuss position and velocity sensors used in robotics." matches.
- Q23547 PARTIAL - snippet shows only "b) Describe the working of a PID (Proportional-Integral-Derivative) control system. (6)" plus "OR"; the stored second half (important characteristics of sensors used in robotics) is not visible.

## 2026-12-23T20:46:55.328944+00:00 - questions 23793-24042

- Checked: 250
- New issues: 2
- Flags: {"junk_text": 3, "merged_text": 41, "missing_answer": 6, "missing_file": 0, "no_figure": 0, "page_fallback": 4, "placeholder_answer": 1, "short_answer": 0}
- Cursor: 24042

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

Visual verdicts (sampled Q23793-Q23797, paper-1509):
- Q23793 MATCH - snippet shows "3 State three process parameters influencing material removal in abrasive jet micro machining."
- Q23794 MATCH - snippet shows "4 Write any three advantages of micro moulding over traditional moulding. (3)".
- Q23795 MATCH - snippet shows "5 Describe the role of carbonyl iron particles in magnetorheological finishing. (3)".
- Q23796 MATCH - snippet shows "6 Differentiate elastic emission machining from conventional polishing methods. (3)".
- Q23797 MATCH - snippet shows "7 State the principle of chemical vapour deposition (CVD) for diamond films."

## 2026-12-23T21:18:55.775648+00:00 - questions 24043-24292

- Checked: 250
- New issues: 1
- Flags: {"junk_text": 0, "merged_text": 60, "missing_answer": 2, "missing_file": 0, "no_figure": 0, "page_fallback": 5, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 24292

### Visual review

Visual verdicts (sampled Q24043-Q24047, paper-1520):
- Q24043 PARTIAL - snippet shows only 13 a) "Explain the different types of linked list. Explain the advantages of linked list over arrays. (6)"; the stored text also carries the insert/delete algorithms and the stack push/pop part.
- Q24044 MATCH - infix-to-postfix expression (A+(B*C-(D/E^F)*G)*H) matches; "Module III" is the section heading.
- Q24045 MATCH - inorder/preorder/postorder recursive traversal algorithms question matches.
- Q24046 MATCH - expression-tree definition and construction of (a+b*c)+((d*e+f)*g) match; trailing "OR" is the paper's separator.
- Q24047 MATCH - graph representation methods with advantages/disadvantages question matches.

## 2026-12-23T21:46:56.755964+00:00 - questions 24293-24542

- Checked: 250
- New issues: 0
- Flags: {"junk_text": 0, "merged_text": 76, "missing_answer": 1, "missing_file": 0, "no_figure": 0, "page_fallback": 2, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 24542

### Visual review

Visual verdicts (sampled Q24293-Q24297, paper-1531/1532):
- Q24293 MATCH - snippet shows 20 a) "Explain the terms dynamic range, resolution and linearity with reference to sensors." and b) "Explain the working of Heading sensors and vision sensors." with their marks; stored text combines the a)/b) parts.
- Q24294 MATCH - classical vs statistical thermodynamics comparison question matches.
- Q24295 MATCH - quasi-equilibrium process question matches.
- Q24296 MATCH - free-expansion zero-work-transfer question matches.
- Q24297 MATCH - isolated-system internal-energy proof question matches.

## 2026-12-23T22:16:55.868337+00:00 - questions 24543-24792

- Checked: 250
- New issues: 3
- Flags: {"junk_text": 1, "merged_text": 63, "missing_answer": 4, "missing_file": 0, "no_figure": 0, "page_fallback": 10, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 24792

### Visual review

Visual verdicts (sampled Q24543-Q24548, paper-1543):
- Q24543 MATCH - differential band brake question text matches the snippet (angle of contact shown as 225°).
- Q24544 MATCH - "a) The necessary force F, for clockwise and anti-clockwise rotation of the drum." matches; stored text drops the "a)" prefix.
- Q24545 MATCH - "b) The value of OA for the brake to be self-locking, when the drum rotates clockwise." matches; snippet also shows Figure 1.
- Q24547 MATCH - deep-groove ball bearing selection question matches; stored text drops the "8" before "hours per day".
- Q24548 MATCH - hydrodynamic bearing data and all five sub-questions present; stored text repeats "(ii)" before "Power lost in friction" (OCR).

## 2026-12-24T06:13:32.317508+00:00 - questions 24793-25042

- Checked: 250
- New issues: 1
- Flags: {"junk_text": 2, "merged_text": 75, "missing_answer": 2, "missing_file": 0, "no_figure": 0, "page_fallback": 5, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 25042

### Visual review

Visual verdicts (sampled Q24793-Q24798, paper-1554):
- Q24793 MATCH - snippet shows "b) Discuss the suitable levels of training for construction workers."; the "OR" below is the paper's separator.
- Q24794 PARTIAL - snippet shows only 16 a) importance of Inventory Management and the techniques; the stored text also appends "Briefly explain Over manning and its effects.", which is not visible.
- Q24795 PARTIAL - snippet shows only 17 a) e-tendering and b) M Book; the stored text also merges the NPV/IRR and EMD/Security Deposit questions.
- Q24796 MATCH - snippet shows "19 a) What is financial statement analysis? Discuss the three main financial statements."
- Q24798 PARTIAL - snippet shows only "20 a) Discuss the major categories of financial institution in India."; the stored text appends the working-capital operating cycle question, which is not visible.

## 2026-12-24T06:17:03.503126+00:00 - questions 25043-25292

- Checked: 250
- New issues: 6
- Flags: {"junk_text": 2, "merged_text": 59, "missing_answer": 5, "missing_file": 0, "no_figure": 0, "page_fallback": 9, "placeholder_answer": 0, "short_answer": 1}
- Cursor: 25292

### Visual review

Visual verdicts (sampled Q25043-Q25047, paper-1566):
- Q25043 MATCH - differential amplifier question (common mode gain 0.1, difference mode gain 500, V1=0.7mV, V2=0.4mV) matches.
- Q25044 MATCH - half wave rectifier for 0.2V ac input question text matches.
- Q25045 MATCH - "Find the output voltage for the circuit shown in figure" plus the op-amp circuit diagram (2V/4V inputs, 1k/4k/6k resistors) is present.
- Q25046 MATCH - "Design RC phase shift oscillator for a frequency of 2kHz" matches.
- Q25047 PARTIAL - snippet reads "fL=2kHz"; stored text has a stray minus sign ("fL=-2kHz").

## 2026-12-24T06:35:13.858922+00:00 - questions 25293-25542

- Checked: 250
- New issues: 8
- Flags: {"junk_text": 1, "merged_text": 58, "missing_answer": 3, "missing_file": 0, "no_figure": 0, "page_fallback": 13, "placeholder_answer": 1, "short_answer": 1}
- Cursor: 25542

### Visual review

Visual verdicts (sampled Q25293-Q25297, paper-1577):
- Q25293 MATCH - snippet shows "State Bayes theorem and illustrate it with an example." (question 4, 3 marks).
- Q25294 MATCH - PCA definition / largest-variance eigenvalue question matches.
- Q25295 MATCH - kernel-trick motivation question matches.
- Q25296 MATCH - precision/recall/accuracy/f-measure balls question matches in full.
- Q25297 MATCH - "Difference between MLE & MAP." matches.

## 2026-12-24T06:47:05.523610+00:00 - questions 25543-25792

- Checked: 250
- New issues: 4
- Flags: {"junk_text": 6, "merged_text": 51, "missing_answer": 9, "missing_file": 0, "no_figure": 0, "page_fallback": 10, "placeholder_answer": 0, "short_answer": 1}
- Cursor: 25792

### Visual review

Visual verdicts (sampled Q25543-Q25547, paper-1589):
- Q25543 MULTIPLE - snippet holds two alternative questions (b) synchronizing renewable energy systems with the grid (5) and 18 a) power quality management strategies (7)) separated by "OR"; stored question_text merges both without the separator.
- Q25544 MATCH - transient-response/PV/WECS question matches; stored "thie", "Moduie" are OCR typos and "Module V" is the section heading.
- Q25545 MATCH - "19 a) Describe the concept, operating principles, and models of smart-grid components." matches.
- Q25546 MATCH - "b) Explain the hardware architecture and working principles of smart meters." matches; trailing "OR" is the paper's separator.
- Q25547 MATCH - "20 a) Explain the working and importance of Supervisory Control and Data Acquisition (SCADA) in power distribution." matches; stored text is OCR-garbled ("-Explain-the", "ofiSupervisorControl").

## 2026-12-24T08:16:57.107829+00:00 - questions 25793-26042

- Checked: 250
- New issues: 2
- Flags: {"junk_text": 2, "merged_text": 60, "missing_answer": 5, "missing_file": 0, "no_figure": 0, "page_fallback": 6, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 26042

### Visual review

Visual verdicts (sampled Q25793-Q25797, papers 1600-1601):
- Q25793 PARTIAL - snippet shows only part (a) "Explain the assembler directives and data types in 8051 Microcontroller"; question_text also asks to write an ALP for a 50% duty-cycle square wave on Port 1.5.
- Q25794 PARTIAL - snippet shows only part (a) "Explain the addressing modes of 8051 Microcontroller"; question_text also asks to write an ALP adding two 8-bit numbers.
- Q25795 MISMATCH - snippet is a solution table of TH1 values for the baud-rate calculation, not the question text (which asks to find TH1 for 9600/2400/1200/4800 and write a serial-transfer program).
- Q25796 PARTIAL - snippet shows only part (a) "Write an 8051 C program to send values 00-FF to port P1"; question_text also asks to explain timer control logic.
- Q25797 MATCH - snippet reads "What is Artificial Intelligence? What are the foundations of AI." matching question_text (minor "Al" typo).

## 2026-12-24T08:46:54.939973+00:00 - questions 26043-26292

- Checked: 250
- New issues: 5
- Flags: {"junk_text": 0, "merged_text": 52, "missing_answer": 3, "missing_file": 0, "no_figure": 0, "page_fallback": 6, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 26292

### Visual review

Visual verdicts (sampled Q26043-Q26047, paper-1612):
- Q26043 MATCH - snippet shows "State the assumptions made in pure bending" (question 5, 3 marks).
- Q26044 MATCH - snippet shows "Define torsional rigidity?" (question 6).
- Q26045 MATCH - snippet shows "Explain strain energy and complementary strain energy with figures" (question 7).
- Q26046 MATCH - snippet shows "Define Maxwell's Reciprocal theorem" (question 8); stored question_text only lacks the spaces.
- Q26047 MATCH - snippet shows "State the Assumptions Made in the Euler's Column Theory" (question 9).

## 2026-12-24T11:52:19.134494+00:00 - questions 26293-26542

- Checked: 250
- New issues: 2
- Flags: {"junk_text": 1, "merged_text": 50, "missing_answer": 6, "missing_file": 0, "no_figure": 0, "page_fallback": 6, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 26542

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.

## 2026-12-24T11:52:19.139631+00:00 - questions 26293-26542

- Checked: 250
- New issues: 2
- Flags: {"junk_text": 1, "merged_text": 50, "missing_answer": 6, "missing_file": 0, "no_figure": 0, "page_fallback": 6, "placeholder_answer": 0, "short_answer": 0}
- Cursor: 26542

### Visual review

Verdicts are appended by the scheduled agent after inspecting the sample.
