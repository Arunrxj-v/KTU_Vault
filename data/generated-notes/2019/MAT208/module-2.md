# Probability (MAT208) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

This module introduces random variables - numerical descriptions of experiment outcomes - together with their distributions, moments and the standard families used in engineering. Both discrete and continuous cases are treated in parallel.

## Random variables and distribution functions

A **random variable** X is a function from the sample space to the real numbers.

- **Discrete:** takes countable values, described by the probability mass function (pmf) p(x) = P(X = x), with Σp(x) = 1.
- **Continuous:** described by a probability density function f(x) ≥ 0 with ∫f(x)dx = 1 and P(a ≤ X ≤ b) = ∫_a^b f(x)dx.
- The cumulative distribution function F(x) = P(X ≤ x) works for both; for continuous variables F'(x) = f(x).
- F is non-decreasing, right-continuous, with limits 0 and 1.

**Exam tip:** Given a pdf with unknown constant k, first enforce ∫f = 1 to find k - the standard opening move.

## Expectation, variance and moments

For a function g of X:

- Discrete: E[g(X)] = Σ g(x)p(x).
- Continuous: E[g(X)] = ∫ g(x)f(x)dx.

Special cases and rules:
- Mean: μ = E[X].
- Variance: Var(X) = E[X²] - μ² = E[(X-μ)²]; standard deviation σ = √Var(X).
- Linearity: E[aX + b] = aE[X] + b; Var(aX + b) = a²Var(X).
- The r-th moment is E[X^r]; the moment generating function M_X(t) = E[e^{tX}] yields moments via M^(r)(0).
- For independent X, Y: E[XY] = E[X]E[Y] and Var(X+Y) = Var(X) + Var(Y).

**Exam tip:** Use E[X²] - μ² for variance rather than integrating (x-μ)² unless asked to derive from the definition.

## Standard discrete distributions

- **Bernoulli(p):** one trial; mean p, variance p(1-p).
- **Binomial(n, p):** number of successes in n independent trials; P(X=k) = C(n,k)p^k(1-p)^{n-k}; mean np, variance np(1-p).
- **Poisson(λ):** counts of rare events; P(X=k) = e^{-λ}λ^k/k!; mean = variance = λ.
- **Geometric(p):** trials to first success; P(X=k) = (1-p)^{k-1}p; mean 1/p.
- **Hypergeometric:** sampling without replacement from a finite population.

**Exam tip:** Binomial vs Poisson: Poisson is the limit of Binomial for large n, small p with λ = np - state the conditions.

## Standard continuous distributions

- **Uniform(a, b):** f = 1/(b-a); mean (a+b)/2; variance (b-a)²/12.
- **Exponential(λ):** f = λe^{-λx}, x ≥ 0; mean 1/λ; variance 1/λ²; memoryless.
- **Normal(μ, σ²):** the bell curve; standardize Z = (X-μ)/σ and use the standard normal table.
- **Gamma/Erlang:** sum of exponential waiting times; shape and rate parameters.
- **Weibull:** widely used for lifetimes and material strength.

**Exam tip:** For normal probability questions, always sketch and write the standardization step before reading the table.

## Quick self-check

1. If X is Binomial(10, 0.3), find E[X] and Var(X). - 3 and 2.1.
2. What property distinguishes the exponential distribution? - Memorylessness.
3. How do you standardize a normal variable? - Z = (X-μ)/σ.
