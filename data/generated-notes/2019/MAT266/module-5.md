# Mathematical Foundations For Security Systems (MAT266) - Module 5
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*
## Module overview
Security analysis uses probability to model random keys, false-accept rates and statistical tests. This module covers random variables, distributions, summary measures, the CDF and hypothesis testing.

## Random Variables and Probability Mass Functions
**Definition.** A random variable X maps outcomes to numbers; for discrete X, p_X(x) = P(X = x) is the PMF.
- 0 ≤ p(x) ≤ 1 and Σ p(x) = 1.
- p(x) = 0 outside a countable support.
Example: X = number of heads in two fair tosses: p(0) = 1/4, p(1) = 1/2, p(2) = 1/4.
**Past KTU question:** Given the mass function of X, find the unknown constant, the mean and the variance.
**Exam tip:** Normalise first - the constant is fixed by Σ p(x) = 1.

## Mean and Variance
- E[X] = Σ x p(x); more generally E[g(X)] = Σ g(x) p(x).
- Var(X) = E[X²] − (E[X])²; standard deviation is √Var.
- Var(aX + b) = a² Var(X).
Example: for the two-coin X, E[X] = 1, E[X²] = 1.5, so Var = 0.5.
**Exam tip:** Compute E[X²] directly from the PMF to avoid algebra errors.

## Cumulative Distribution Function
**Definition.** F_X(x) = P(X ≤ x) = Σ_{t ≤ x} p(t) for discrete X.
- F is nondecreasing and right-continuous, with F(−∞) = 0 and F(∞) = 1.
- P(a < X ≤ b) = F(b) − F(a).
Example: for the two-coin X, F(0) = 1/4, F(1) = 3/4, F(2) = 1.
**Past KTU question:** Determine the cumulative distribution function of X.
**Exam tip:** Write F as a step function with intervals, not just values.

## Common Distributions
- Bernoulli(p): one trial; mean p, variance p(1−p).
- Binomial(n,p): number of successes; mean np, variance np(1−p).
- Poisson(λ): rare-event counts; mean λ, variance λ.
- Discrete uniform(a,b): equal mass; mean (a+b)/2.
- Exponential(λ): waiting time; mean 1/λ, variance 1/λ².
**Exam tip:** Match the story (fixed number of trials vs rate of events) to the distribution before computing.

## Hypothesis Testing
**Definition.** Decide between H0 and H1 using a test statistic and a significance level α.
- Reject H0 when the p-value ≤ α.
- Type I error: rejecting a true H0 (probability α); Type II error: accepting a false H0.
- One-sided claim "at most 10% defective": take H0: p ≤ 0.10 and count defectives among n items.
Example: n = 18 and the claim is accepted when the number of defectives is ≤ k; choose k from the stated binomial probability.
**Past KTU question:** A manufacturer claims at most 10% defective; 18 units are tested; find k so the claim is accepted when the true defective probability used for the calculation is 0.05.
**Exam tip:** Write H0 with equality, then compute under the boundary value p = 0.10.

## Quick self-check
1. What normalises a PMF? → Σ p(x) = 1.
2. Give Var(X) in terms of moments. → E[X²] − (E[X])².
3. Express P(2 < X ≤ 5) using F. → F(5) − F(2).
