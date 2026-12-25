# Probability (MAT208) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Individual random variables are hard to predict, but averages become remarkably regular. This module covers inequalities, the law of large numbers and the central limit theorem, then applies probability to engineering risk, reliability and simulation.

## Probability inequalities

- **Markov's inequality:** for X ≥ 0 and a > 0, P(X ≥ a) ≤ E[X]/a.
- **Chebyshev's inequality:** P(|X - μ| ≥ kσ) ≤ 1/k², or P(|X - μ| ≥ ε) ≤ σ²/ε².
- These give bounds without knowing the full distribution - useful when only mean and variance are known.

**Exam tip:** Chebyshev questions often ask for the probability bound within ±2σ (1 - 1/4 = 0.75) or the sample size needed for a given accuracy.

## Law of large numbers and central limit theorem

- **Weak law of large numbers (LLN):** the sample mean X̄_n converges in probability to μ as n → ∞ (proved with Chebyshev when the variance is finite).
- **Central limit theorem (CLT):** for independent, identically distributed X_i with mean μ and finite variance σ², (X̄_n - μ)/(σ/√n) → N(0,1) in distribution. Equivalently, sums approach a normal distribution.

Key points:
- CLT explains why the normal distribution appears everywhere and justifies normal-based confidence intervals and tests.
- The approximation is typically good for n ≥ 30, better for symmetric distributions, and faster if the parent is already normal.
- **Continuity correction** improves normal approximations to discrete distributions.

**Exam tip:** State CLT conditions (independent, identically distributed, finite variance) and apply it to a sum or average - show the standardization.

## Sampling and estimation basics

- A statistic (e.g. X̄, S²) is a function of the sample and is itself a random variable.
- Sampling distribution of X̄ has mean μ and standard error σ/√n (or S/√n when σ is unknown).
- An estimator is unbiased if E[θ̂] = θ; efficiency compares variance; consistency means convergence to θ as n grows.
- This motivates interval estimates: X̄ ± z_{α/2}·σ/√n for a known σ.

**Exam tip:** Know the standard error formula and what happens to it when n quadruples (it halves).

## Engineering applications

- **Reliability:** for a component with lifetime T, reliability R(t) = P(T > t) = 1 - F(t); the hazard rate is h(t) = f(t)/R(t). The exponential model has constant hazard; the Weibull model captures wear-in/wear-out.
- **Risk and extremes:** return period of floods, P(at least one exceedance in n years) = 1 - (1 - p)^n.
- **Structural safety:** P(failure) = P(load > resistance), often computed with distributions of load and strength.
- **Quality control:** acceptance sampling and control charts rest on binomial and normal models.
- **Monte Carlo:** simulate random inputs, repeat, and average to estimate probabilities and integrals - powerful when analytic results are intractable.

**Exam tip:** In an application answer, define the random variable, state its distribution and parameters, then compute - examiners reward the modelling step as much as the number.

## Quick self-check

1. State the CLT in words. - The standardized sample mean of i.i.d. variables with finite variance tends to a standard normal.
2. What bound does Chebyshev give for P(|X-μ| ≥ 2σ)? - At most 1/4.
3. What is the reliability function? - R(t) = P(T > t) = 1 - F(t).
