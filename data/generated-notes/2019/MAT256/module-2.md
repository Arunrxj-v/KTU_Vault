# Probability And Statistical Modelling (MAT256) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Statistical modelling works from samples to populations. This module covers sampling concepts and the sampling distribution of the mean, the central limit theorem, point estimation and confidence intervals for means and proportions, and how to choose a sample size.

## Sampling theory

A **population** is the complete set of units; a **sample** is the subset actually observed. A **statistic** (such as X̄ or S²) is computed from the sample and is itself a random variable.

- **Probability sampling** gives every unit a known chance of selection: simple random, stratified, systematic and cluster sampling.
- **Sampling error** is the variability that arises because only part of the population is observed; **non-sampling error** comes from measurement, non-response and recording mistakes.
- The **sampling distribution** of X̄ has mean μ and standard error σ/√n (or s/√n when σ is estimated).
- The **central limit theorem** states that X̄ is approximately normal for large n, whatever the shape of the population.

**Past KTU question:** What is meant by sampling theory? Explain.

**Past KTU question:** For an infinite population with a given mean and standard deviation, find the standard error of the sample mean.

## Point estimation

An estimator θ̂ estimates a parameter θ. Desirable properties:

- **Unbiased:** E[θ̂] = θ (X̄ is unbiased for μ; S² is unbiased for σ²).
- **Consistent:** θ̂ converges in probability to θ as n grows.
- **Efficient:** minimum variance among unbiased estimators.
- **Sufficient:** uses all information about θ in the sample.

Methods: method of moments (equate sample and population moments) and maximum likelihood (maximize the likelihood L(θ) or log-likelihood).

**Exam tip:** If asked for the MLE of p in a binomial setup, differentiate the log-likelihood and check the second derivative to confirm a maximum.

## Confidence intervals

A 100(1−α)% confidence interval covers the parameter with long-run probability 1−α.

- Mean, σ known: X̄ ± z_{α/2}·σ/√n.
- Mean, σ unknown, small n: X̄ ± t_{α/2, n−1}·s/√n.
- Proportion: p̂ ± z_{α/2}·√(p̂(1−p̂)/n), with p̂ = x/n.
- Difference of means and difference of proportions have analogous forms using the standard errors of the difference.

Common z values: 1.645 (90 %), 1.96 (95 %), 2.576 (99 %).

**Past KTU question:** A sample of 200 measurements gives a mean and standard deviation; construct a 95 % confidence interval for the population mean.

**Past KTU question:** In a survey, 1705 out of a total were boys and the rest girls; compute a 95 % confidence interval for the proportion of boys.

**Past KTU question:** In a large consignment, a sample contains defective items; find a 95 % confidence limit for the percentage of defectives.

## Sample size determination

Rearranging the interval half-width E gives:

- Mean: n = (z_{α/2}·σ/E)².
- Proportion: n = z_{α/2}²·p(1−p)/E² (use p = 0.5 when unknown for the conservative maximum).

**Past KTU question:** Mr. Kishore wants the average time to complete a job. The population standard deviation is known in days. How large should the sample be so that he is 99 % confident that the sample average stays within ±2? (n = (2.576·σ/2)².)

## Quick self-check

1. What is the standard error of the sample mean? - σ/√n.
2. State the CLT for sample means. - For large n, X̄ is approximately N(μ, σ²/n).
3. Give the 95 % z-based interval for a proportion. - p̂ ± 1.96√(p̂(1−p̂)/n).
