# Probability (MAT204) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces probability distributions used throughout engineering: random variables (discrete and continuous) with their probability mass and density functions, and the binomial, Poisson, normal, exponential and uniform distributions with their parameters, means and variances.

## Random Variables (Discrete/Continuous)
A random variable X maps outcomes of a random experiment to real numbers.
- **Discrete:** takes countable values, described by a probability mass function p(x) with p(x) ≥ 0 and Σ p(x) = 1.
- **Continuous:** takes values in an interval, described by a probability density f(x) with f ≥ 0 and ∫ f dx = 1; P(a ≤ X ≤ b) = ∫_a^b f dx, and P(X = c) = 0.
- **Cumulative distribution function** F(x) = P(X ≤ x); it is non-decreasing, right-continuous, F(−∞) = 0, F(∞) = 1.
- **Mean** μ = E[X] = Σ x p(x) or ∫ x f dx; **variance** σ² = E[X²] − μ².

## Binomial & Poisson Distributions
- **Binomial B(n, p):** number of successes in n independent Bernoulli trials, p(x) = C(n, x) pˣ (1 − p)ⁿ⁻ˣ; mean np, variance np(1 − p).
- **Poisson P(λ):** number of rare events in a fixed interval, p(x) = e^{−λ} λˣ/x!; mean = variance = λ.
- The Poisson distribution is the limit of the binomial for large n, small p with np = λ (the law of rare events).
- Applications: quality control (defectives), queue arrivals, radioactive decay.

**Exam tip:** Know when to choose binomial (fixed n, constant p) vs Poisson (counts per interval).

## Normal (Gaussian) Distribution
f(x) = (1/(σ√(2π))) e^{−(x−μ)²/(2σ²)}, with mean μ and variance σ², written N(μ, σ²).
- Bell-shaped, symmetric about μ; the standard normal Z = (X − μ)/σ has Φ(z) tables.
- P(a ≤ X ≤ b) = Φ((b − μ)/σ) − Φ((a − μ)/σ).
- The 68-95-99.7 empirical rule: about 68% within μ ± σ, 95% within ± 2σ, 99.7% within ± 3σ.
- Justification: the central limit theorem - sums of many independent causes are approximately normal.

## Exponential & Uniform Distributions
- **Exponential(λ):** f(x) = λe^{−λx}, x ≥ 0; mean 1/λ, variance 1/λ²; memoryless (P(X > s + t | X > s) = P(X > t)); models inter-arrival times and lifetimes.
- **Uniform(a, b):** f(x) = 1/(b − a) on [a, b]; mean (a + b)/2, variance (b − a)²/12; all values equally likely.
Example: if calls arrive on average every 3 minutes (λ = 1/3), the probability that the next call is more than 6 minutes away is e^{−2} ≈ 0.135.

## Quick self-check
1. *When does the binomial distribution approach the Poisson?* - When n is large, p small, with λ = np.
2. *What are the mean and variance of the standard normal?* - 0 and 1.
3. *Which distribution is memoryless?* - The exponential (and geometrically, in discrete time).
