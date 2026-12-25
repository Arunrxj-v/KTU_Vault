# Research Methodology And Ipr (221RGE100) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers data collection, descriptive statistics, hypothesis testing and interpreting results, with a brief look at qualitative analysis and software tools.

## Data collection methods

Primary data: collected for the study (surveys, interviews, experiments, observation).
Secondary data: already collected (government statistics, company records, databases).

Key points:
- Questionnaires: easy to scale, but need careful wording (avoid leading/double-barrelled questions).
- Interviews: rich, flexible, but time-consuming and subject to interviewer bias.
- Observation: direct behaviour, but may alter it (reactivity).
- Experiments: strongest causal evidence when properly controlled.
- Documents/records: cheap, but may be incomplete or inconsistent.

**Exam tip:** Match method to question – causal questions need experiments; "why" questions may need interviews or case studies.

## Descriptive statistics

Summarise data with measures of central tendency and dispersion:
- Mean \(\bar{x} = \frac{1}{n}\sum x_i\), median, mode.
- Range, variance \(s^2 = \frac{\sum (x_i-\bar{x})^2}{n-1}\), standard deviation \(s\), coefficient of variation \(CV = s/\bar{x}\).
- Shape: skewness, kurtosis; visualise with histograms, box plots, scatter plots.

Key points:
- Mean is sensitive to outliers; median is robust.
- Always report dispersion, not just averages.
- CV compares variability across different units.

Tiny example: scores 40, 50, 60 → mean 50, \(s = 10\), CV = 20%.

## Hypothesis testing

Procedure:
1. State \(H_0\) and \(H_1\).
2. Choose significance level \(\alpha\) (often 0.05).
3. Select a test (t-test, z-test, chi-square, ANOVA, etc.).
4. Compute the test statistic and p-value.
5. Decide: reject \(H_0\) if \(p < \alpha\).

Common tests:
- One-sample/paired t-test: compare a mean to a value or two paired means.
- Two-sample t-test: compare two independent means.
- ANOVA: compare three or more group means.
- Chi-square: association between categorical variables.

\[
t = \frac{\bar{x} - \mu_0}{s/\sqrt{n}}
\]

Key points:
- Type I error: rejecting a true \(H_0\) (\(\alpha\)); Type II: failing to reject a false \(H_0\) (\(\beta\)); power \(= 1-\beta\).
- \(p < 0.05\) is not proof of a large or important effect – report effect size.
- Correlation \(\neq\) causation.

Tiny example: \(\bar{x}=52\), \(s=8\), \(n=25\), \(\mu_0=50\) → \(t = (52-50)/(8/5) = 1.25\), not significant at 5% (critical \(t_{24} \approx 2.06\)).

**Exam tip:** Define Type I and Type II errors with concrete examples; this is a standard question.

## Qualitative analysis

Approaches: thematic analysis, content analysis, grounded theory, case comparison.
Key points:
- Coding organises text into categories; themes emerge iteratively.
- Trustworthiness: credibility, transferability, dependability, confirmability.
- Quotations support interpretation but should not replace analysis.

## Software tools

- Statistics: SPSS, R, Python (pandas, scipy, statsmodels), Excel.
- Qualitative: NVivo, ATLAS.ti, or simple coding spreadsheets.
- Reference management: Zotero, Mendeley.

Key points:
- Tools compute; the researcher chooses methods and interprets.
- Reproducible analysis scripts are best practice.

## Quick self-check
1. Give one advantage and one disadvantage of questionnaires. — Scale/ease vs shallow data and wording sensitivity.
2. What is a Type II error? — Failing to reject a false null hypothesis.
3. When is ANOVA used? — To compare means of three or more groups.
