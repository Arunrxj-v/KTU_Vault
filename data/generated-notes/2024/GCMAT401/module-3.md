# Mathematics for Physical Science (GCMAT401) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module is the introduction to statistical inference: confidence intervals for a population mean, the logic of hypothesis testing with Type I and Type II errors, and z-tests and t-tests for means and proportions.

## Confidence intervals and confidence level
A confidence interval (CI) is a range that, over repeated sampling, contains the parameter with a stated probability (the confidence level, e.g. 95%).
- For a large sample with known sigma: xbar +/- z(alpha/2) * sigma/sqrt(n).
- If sigma is unknown but n is large: replace sigma by the sample standard deviation s.
- One-sided intervals give an upper or lower bound only: xbar + z(alpha) * sigma/sqrt(n) for an upper bound.
- Common values: z(0.025) = 1.96, z(0.05) = 1.645, t values depend on degrees of freedom.
**Exam tip:** Interpret the 95% confidence level correctly - it refers to the procedure, not to the probability that the fixed parameter lies in one interval.

## Small samples and the t-distribution
When the population is normal, sigma is unknown and n is small, use s and the t-distribution with n - 1 degrees of freedom: xbar +/- t(alpha/2, n-1) * s/sqrt(n). The t-distribution has heavier tails than the normal and approaches it as n grows.

## Hypothesis testing and errors
- Null hypothesis H0 (e.g. mu = mu0) against alternative H1 (one- or two-sided).
- Test statistic, significance level alpha, critical region or p-value (reject H0 if p-value < alpha).
- Type I error: rejecting H0 when it is true (probability alpha).
- Type II error: accepting H0 when it is false (probability beta); power = 1 - beta.

## z-test for a population mean (large sample)
z = (xbar - mu0) / (s/sqrt(n)) (or sigma if known). Reject H0 at the 5% level (two-sided) if |z| > 1.96. Assumes n is large so that the sample mean is approximately normal.

## t-test for a population mean (small sample)
t = (xbar - mu0) / (s/sqrt(n)) with n - 1 degrees of freedom. Use for n small and sigma unknown, with an approximately normal population; reject H0 when |t| exceeds the table value.

## Tests for a population proportion
For a large sample: z = (p_hat - p0) / sqrt(p0(1-p0)/n).
An exact binomial test is used for small samples: compare the observed count with binomial tail probabilities rather than using the normal approximation.

## Quick self-check
1. What does a 95% CI mean? - 95% of intervals constructed this way would contain the true parameter.
2. Distinguish Type I and Type II errors. - False rejection of a true H0 versus failure to reject a false H0.
3. Which test is used for a small-sample mean with unknown sigma? - The one-sample t-test.
