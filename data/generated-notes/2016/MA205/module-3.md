# Probability (MA205) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
A handful of probability distributions model most engineering data. This module covers the binomial, Poisson, uniform, exponential and normal distributions, their means and variances, and the standard past-question applications.

## Binomial distribution
X ~ B(n, p): the number of successes in n independent trials, P(X = k) = C(n,k) p^k (1−p)^{n−k}.

- Mean np, variance np(1−p).
- **Past KTU question:** Fit a binomial distribution to given frequency data.
- Fitting procedure: estimate p = total successes / (n × total observations), compute expected frequencies N·P(X = k), then compare with observed.

**Exam tip:** Fitting needs expected frequencies for all k, with the last cells combined so expected counts are not too small.

## Poisson distribution
X ~ Poisson(λ): P(X = k) = e^{−λ} λ^k / k!, with mean = variance = λ. It is the limit of B(n,p) when n is large and p small, λ = np.

**Past KTU question:** In a city 4% of licensed drivers are involved in at least one road accident per year. For 150 randomly chosen drivers, use the Poisson distribution to find the probability that exactly 5, and that at most 3, are involved.

- λ = 150 × 0.04 = 6.
- P(X = 5) = e^{−6} 6⁵ / 5! ≈ 0.1606.
- P(X ≤ 3) = e^{−6}(1 + 6 + 18 + 36) ≈ 0.1512.

**Exam tip:** State λ = np explicitly; most marks are lost by forgetting the rate.

## Uniform distribution
X ~ U(a, b), f(x) = 1/(b−a) on [a, b].

**Past KTU question:** Derive the mean and variance of the uniform distribution.

- E(X) = ∫ₐᵇ x/(b−a) dx = (a+b)/2.
- E(X²) = (a² + ab + b²)/3, so Var(X) = (b−a)²/12.

## Exponential distribution
f(t) = λe^{−λt}, t ≥ 0; mean 1/λ, variance 1/λ²; memoryless: P(T > t+s | T > s) = P(T > t).

**Past KTU question:** Repair time is exponential with parameter 0.5. Find P(T > 2) and the conditional probability given a longer elapsed time.

- P(T > 2) = e^{−0.5×2} = e^{−1} ≈ 0.368.
- By memorylessness, P(T > 10 | T > 5) = e^{−0.5×5} ≈ 0.082, independent of the first 5 hours.

## Normal distribution
X ~ N(μ, σ²), symmetric bell curve; standardise with Z = (X − μ)/σ and use the standard normal table.

**Past KTU question:** Marks of 1000 children are normal with mean 60 and SD 20. Find the number above 90, below 40, and between 50 and 80.

- Above 90: z = 1.5, P ≈ 0.0668 → about 67 children.
- Below 40: z = −1, P ≈ 0.1587 → about 159.
- Between 50 and 80: z = −0.5 to 1.0, P ≈ 0.5328 → about 533.

**Exam tip:** Always sketch the normal curve and shade the required area before using the table.

## Quick self-check
1. Mean and variance of Poisson(λ)? - Both equal λ.
2. Variance of U(a, b)? - (b−a)²/12.
3. What does memorylessness of the exponential mean? - The chance of future survival does not depend on how long the item has already survived.
