# Mathematics for Machine Learning (MNCST419) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers probability for machine learning: probability spaces, discrete and continuous distributions, the sum and product rules and Bayes' theorem, summary statistics and independence, common distributions, exponential families and change of variables.

## Construction of a probability space
- A probability space is (Ω, A, P): sample space Ω, event space A (a σ-algebra) and measure P: A → [0, 1].
- Axioms: P(Ω) = 1, P(E) ≥ 0 and countable additivity for disjoint events.
- A random variable X: Ω → R is a measurable function; its distribution pushes P onto R.

## Discrete and continuous probabilities
- Discrete: probability mass function p(x) = P(X = x) with Σ p(x) = 1.
- Continuous: density f(x) ≥ 0 with ∫ f(x) dx = 1 and P(a ≤ X ≤ b) = ∫_a^b f(x) dx.
- Cumulative distribution: F(x) = P(X ≤ x).

## Sum rule, product rule and Bayes' theorem
- Sum rule: p(x) = ∫ p(x, y) dy.
- Product rule: p(x, y) = p(y|x) p(x).
- Bayes' theorem: p(y|x) = p(x|y) p(y)/p(x), with p(x) = ∫ p(x|y) p(y) dy.
**Exam tip:** Bayes' theorem is just the product rule applied twice - the denominator is a normalizing constant.

## Summary statistics and independence
- Mean E[X] = ∫ x f(x) dx; variance Var(X) = E[X²] - (E[X])².
- Covariance Cov(X, Y) = E[XY] - E[X]E[Y]; correlation ρ = Cov/(σX σY).
- Independence: p(x, y) = p(x)p(y); it implies zero covariance, but zero covariance does not imply independence in general.

## Important probability distributions
- Discrete: Bernoulli, Binomial, Poisson.
- Continuous: Uniform, Gaussian (normal), Exponential, Beta, Gamma, Student-t.

## Conjugacy and the exponential family
- Exponential family: p(x|θ) = h(x) exp(θᵀT(x) - A(θ)), with sufficient statistic T(x) and log-partition A(θ).
- A conjugate prior keeps the posterior in the same family: Beta-Bernoulli, Normal-Normal, Gamma-Poisson.
- Exponential families underlie generalized linear models and many Bayesian updates.

## Change of variables / inverse transform
- For Y = g(X) with monotone g: f_Y(y) = f_X(g⁻¹(y)) |d/dy g⁻¹(y)|.
- Inverse transform sampling: for U ~ Uniform(0, 1), X = F⁻¹(U) has distribution F.

## Quick self-check
1. State Bayes' theorem. → p(y|x) = p(x|y)p(y)/p(x).
2. Does zero covariance imply independence? → No, only for jointly Gaussian variables (in general it does not).
3. What is a conjugate prior? → A prior whose family is preserved by the posterior (e.g. Beta prior with Bernoulli likelihood).
