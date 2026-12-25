# Data Analytics (CST322) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module builds the statistical foundation of data analytics: summarising data with measures of central tendency and dispersion, measuring association between variables, the calculus of probability and its distributions, and the core ideas of inductive statistics - estimation and hypothesis testing, including the t-test.

## Descriptive Statistics: Central Tendency and Dispersion
Descriptive statistics reduce a data set to a few representative numbers.
- **Measures of central tendency:** mean (arithmetic average), median (middle value), mode (most frequent value). The mean is sensitive to outliers; the median is robust.
- **Measures of dispersion:** range, variance, standard deviation, interquartile range (IQR) and coefficient of variation (CV = s / x̄).
- Sample variance s² = Σ(xᵢ - x̄)² / (n - 1); standard deviation s = √s².
**Exam tip:** Be ready to compute mean, median, mode, variance and standard deviation for a small data set by hand, and to explain when the median is preferred over the mean.

## Association of Two Variables
Association measures how strongly two variables move together.
- **Discrete variables:** contingency tables, the chi-square test of independence, and Cramér's V as a strength measure.
- **Ordinal variables:** rank correlation - Spearman's rho and Kendall's tau.
- **Continuous variables:** Pearson correlation r = cov(X,Y) / (σx·σy), ranging from -1 to +1, supported by scatter plots.
Correlation measures association, not causation.

## Probability Calculus and Probability Distributions
Probability assigns a value P(A) ∈ [0, 1] to each event, with P(S) = 1 for the sample space and the addition rule P(A ∪ B) = P(A) + P(B) - P(A ∩ B).
- Conditional probability P(A|B) = P(A ∩ B) / P(B), which leads to Bayes' theorem.
- Common distributions: binomial (counts of successes), Poisson (rare events), uniform, normal and exponential.
- The normal density is f(x) = 1/(σ√(2π)) · e^(-(x-μ)²/(2σ²)).

## Inductive Statistics: Point and Interval Estimation
Inductive statistics generalise from a sample to a population.
- **Point estimation:** an estimator gives one guess for a parameter - x̄ for μ, s for σ. Good estimators are unbiased, efficient and consistent.
- **Interval estimation:** a confidence interval such as x̄ ± z·s/√n, with z taken from the normal distribution (1.96 for 95%).
**Exam tip:** Interpret a 95% confidence interval correctly: under repeated sampling, 95% of such intervals would contain the true parameter - it does not mean the parameter has probability 0.95 of being in this particular interval.

## Hypothesis Testing and the t-Test
Hypothesis testing decides between a null hypothesis H₀ and an alternative H₁ using sample evidence.
1. State H₀ and H₁.
2. Choose a significance level α.
3. Compute a test statistic and its p-value.
4. Reject H₀ if p < α (equivalently, if the statistic exceeds the critical value).
- A **Type I error** rejects a true H₀ (probability α); a **Type II error** fails to reject a false H₀ (probability β); power = 1 - β.
- The **t-test** applies when σ is unknown and estimated from the sample: t = (x̄ - μ₀) / (s/√n), with n - 1 degrees of freedom. Variants: one-sample, two-sample (independent) and paired t-tests.

## Quick self-check
1. Which measure of central tendency is most robust to outliers? - The median.
2. What does a Pearson correlation of -0.9 indicate? - A strong negative linear association, not causation.
3. What distinguishes a Type I from a Type II error? - Type I rejects a true H₀; Type II fails to reject a false H₀.
