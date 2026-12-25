# Introduction to Machine Learning (AMT305) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module builds the mathematical foundation for machine learning: association between variables, probability calculus and summary statistics, common probability distributions, estimation theory and hypothesis testing including the t-test, F-test and ANOVA.

## Association of Two Variables
- Bivariate data consists of pairs (x, y); association describes how one variable changes with another.
- Discrete variables: categorical counts in contingency tables, tested with chi-square; ordinal variables: ranks and Spearman correlation; continuous variables: scatter plots and Pearson correlation r.
- Covariance measures joint variation: cov(x,y) = E[(x−μx)(y−μy)]; correlation normalizes it to [−1, 1]: r = cov(x,y)/(σx·σy).
- Correlation does not imply causation; a third variable or coincidence may explain it.

## Probability Calculus and Summary Statistics
- Probability: sample space, events, the axioms of probability, addition and multiplication rules, conditional probability and independence.
- Random variables: discrete or continuous; expectation E[X] and variance Var(X) = E[X²] − (E[X])².
- Summary statistics: mean, median, mode, range, quartiles, interquartile range and skewness; median and IQR are robust to outliers, mean and standard deviation are not.
- Distribution functions: PMF (discrete), PDF and CDF.

## Probability Distributions
- Discrete: Bernoulli, binomial, Poisson and multinomial.
- Continuous: uniform, normal (Gaussian), exponential, t, chi-square and F.
- Each has parameters tied to its mean, variance and use; the central limit theorem explains why normal approximations are common.
- Example: the binomial gives P(X = k) = C(n,k)·p^k·(1−p)^(n−k) for k successes in n trials.

## Inductive Statistics: Point and Interval Estimation
- Population vs sample; a statistic estimates a parameter.
- Point estimation properties: unbiasedness, efficiency and consistency; the sample mean estimates μ and the sample variance s² estimates σ².
- Interval estimation: confidence interval = estimate ± margin of error; for a mean with unknown σ: x̄ ± t(α/2)·s/√n.
- A higher confidence level gives a wider interval; a larger sample gives a narrower interval.

## Hypothesis Testing: Basic Definitions
- Null hypothesis H0 vs alternative H1; test statistic; significance level α; p-value; decision (reject or fail to reject H0).
- Type I error: rejecting a true H0, probability α; type II error: failing to reject a false H0, probability β; power = 1 − β.
- One-tailed vs two-tailed tests follow from the alternative's direction.

## t-test, F-test and ANOVA
- t-test compares one mean (one-sample), two independent means, or paired means; t = (x̄1 − x̄2)/SE.
- F-test compares two variances: F = s1²/s2²; it also tests overall significance in regression.
- ANOVA compares means of three or more groups: F = between-group variance / within-group variance; one-way or two-way.
- Common assumptions: independence, normality and homogeneity of variance.

## Quick self-check
1. When is the median preferred over the mean? For skewed data or data with outliers, because it is robust.
2. What is the difference between a point and an interval estimate? A point estimate is one value; an interval estimate gives a range with a confidence level.
3. What does an ANOVA F-test compare? Variation between group means against variation within groups.
