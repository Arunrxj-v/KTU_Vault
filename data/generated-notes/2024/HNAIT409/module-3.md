# Mathematics For Intelligent Computing Systems (HNAIT409) - Module 3
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Intelligent systems reason under uncertainty, so probability and statistics are indispensable. This module covers the axioms of probability, conditional probability and Bayes' rule, random variables and common distributions, expectation, estimation and the basics of hypothesis testing.

## Probability fundamentals
A sample space `S` holds outcomes; events are subsets. Kolmogorov's axioms:

1. `P(E) ≥ 0`
2. `P(S) = 1`
3. For disjoint events, `P(∪ E_i) = Σ P(E_i)`

Consequences: `P(E^c) = 1 - P(E)`, inclusion-exclusion for unions.

**Exam tip:** Many counting problems reduce to `P(E) = favourable outcomes / total equally likely outcomes` - be careful that outcomes are equally likely.

## Conditional probability and Bayes' rule
`P(A|B) = P(A ∩ B) / P(B)` for `P(B) > 0`.

Bayes' theorem:

`P(A|B) = P(B|A) P(A) / P(B)`

Prior `P(A)` is updated to posterior `P(A|B)` through the likelihood `P(B|A)`.

Tiny example: a test with 99 % sensitivity, 95 % specificity and 1 % disease prevalence yields `P(disease|positive) ≈ 0.0099 / (0.0099 + 0.0495) ≈ 0.167` - only about 17 %, despite the accurate test.

**Exam tip:** This base-rate example is the classic trap - the answer surprises people, so show the denominator calculation.

## Random variables and distributions
A discrete random variable takes countable values with PMF `p(x)`; a continuous one is described by a PDF `f(x)` with `P(a ≤ X ≤ b) = ∫_a^b f(x) dx`.

Common distributions:
- Bernoulli / binomial: yes-no trials.
- Poisson: event counts in an interval.
- Uniform, exponential: continuous basics.
- Normal (Gaussian): `f(x) = (1/(σ√(2π))) exp(-(x-μ)^2/(2σ^2))`.

**Exam tip:** Know each distribution's mean, variance and where it applies - binomial vs Poisson is a frequent comparison.

## Expectation, variance and covariance
`E[X] = Σ x p(x)` or `∫ x f(x) dx`; `Var(X) = E[X^2] - (E[X])^2`.

- Linearity: `E[aX + bY] = aE[X] + bE[Y]` (always).
- `Var(aX + b) = a^2 Var(X)`.
- Covariance `Cov(X,Y) = E[XY] - E[X]E[Y]` measures linear association; correlation normalises it to `[-1, 1]`.

**Exam tip:** Independence implies zero covariance, but zero covariance does not imply independence - state the converse caution.

## Estimation and hypothesis testing
Maximum likelihood estimation maximises the likelihood `L(θ)` (or log-likelihood) over the data. For a normal sample, the MLE of `μ` is the sample mean.

Hypothesis testing compares a null `H0` with an alternative:
- Test statistic, significance level `α`, p-value.
- Reject `H0` when `p < α`.
- Errors: Type I (reject a true `H0`), Type II (fail to reject a false `H0`).

**Exam tip:** The p-value is the probability of data at least this extreme *given* `H0` - not the probability that `H0` is true.

## Quick self-check
1. State Bayes' theorem. `P(A|B) = P(B|A)P(A)/P(B)`.
2. Does zero covariance imply independence? No - only the converse holds in general.
3. What does a p-value mean? The probability of observing data at least as extreme, assuming the null hypothesis is true.
