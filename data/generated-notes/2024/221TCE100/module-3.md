# Probability And Statistics (221TCE100) - Module 3
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*
## Module overview
Moving from samples to conclusions: sampling distributions, estimation, confidence intervals and hypothesis testing.
## Sampling distributions and the central limit theorem
For iid observations with mean mu and variance sigma^2, the sample mean has mean mu and standard error sigma / sqrt(n). The Central Limit Theorem states that xbar is approximately normal for large n regardless of the population shape. A sample proportion has standard error sqrt(p(1 - p)/n).
## Estimation
- A good estimator is unbiased (E[theta_hat] = theta), efficient (minimum variance) and consistent.
- Method of moments equates sample and population moments.
- Maximum likelihood: L(theta) = product f(x_i; theta); maximise the log-likelihood by setting its derivative to zero.
## Confidence intervals
- Mean, sigma known: xbar +/- z_(alpha/2) sigma / sqrt(n).
- Mean, sigma unknown: xbar +/- t_(alpha/2, n-1) s / sqrt(n), exact for normal data.
- Proportion: phat +/- z_(alpha/2) sqrt(phat(1 - phat)/n).
Interpretation: in repeated sampling, 95% of such intervals cover the true parameter - it is not the probability that the parameter lies in this particular interval.
**Exam tip:** Use t when sigma is unknown and n is small (population roughly normal); z otherwise. Check the interval width scales as 1/sqrt(n): to halve it you need four times the data.
## Hypothesis testing
Set H0 and H1, choose significance level alpha, compute a test statistic, and compare with a critical value or compute a p-value. Type I error = alpha (rejecting a true H0), type II error = beta, and power = 1 - beta.
Common procedures: one- and two-sample z/t tests, paired t-test, chi-square goodness of fit and independence, F-test and one-way ANOVA for comparing several means, and nonparametric tests (sign, rank-sum) when normality is doubtful.
## Common pitfalls in inference
- A p-value is not the probability that H0 is true, and a non-significant result does not prove H0.
- Testing many hypotheses inflates false positives; correct with Bonferroni (alpha/m) or false-discovery-rate control.
- "p-hacking" - trying many tests and reporting the significant one - invalidates the nominal error rate; pre-register analyses.
- Report effect sizes and confidence intervals, and distinguish statistical from practical significance, since very large samples make trivial effects significant.

## Quick self-check
1. What theorem justifies using the normal distribution for xbar? - The Central Limit Theorem.
2. What does a p-value mean? - The probability, assuming H0 is true, of a statistic at least as extreme as the one observed.
3. How are alpha and confidence level related? - A two-sided 100(1 - alpha)% confidence interval corresponds to a test at significance alpha.
