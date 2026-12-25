# Computational Fundamentals for Machine Learning (CST294) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces probabilistic reasoning for machine learning: probability spaces, discrete and continuous probabilities, the sum and product rules and Bayes' theorem, summary statistics and independence, the Gaussian distribution, conjugacy and the exponential family, and change of variables.

## Construction of a probability space
- A probability space is (Ω, F, P): a sample space Ω, a σ-algebra of events F, and a probability measure P with P(Ω) = 1, non-negativity and countable additivity.
- For finite Ω, events are subsets and P(A) = |A|/|Ω| when outcomes are equally likely (Laplace).
- Random variables X : Ω → R map outcomes to numbers, inducing distributions over R.

## Discrete and continuous probabilities
- **Discrete:** a probability mass function p(x) ≥ 0 with Σ_x p(x) = 1; examples Bernoulli, Binomial, Poisson.
- **Continuous:** a density p(x) ≥ 0 with ∫ p(x)dx = 1; probabilities are integrals P(a ≤ X ≤ b) = ∫_a^b p(x)dx; examples Uniform, Gaussian, Exponential.
- The cumulative distribution function F(x) = P(X ≤ x) exists in both cases; p(x) = F'(x) in the continuous case.

## Sum rule, product rule and Bayes' theorem
- **Sum rule (marginalization):** p(x) = Σ_y p(x, y) (or ∫ p(x, y)dy).
- **Product rule:** p(x, y) = p(y|x)p(x) = p(x|y)p(y).
- **Bayes' theorem:** p(y|x) = p(x|y)p(y) / p(x), with p(y) the prior, p(x|y) the likelihood, p(y|x) the posterior and p(x) the evidence (normalizer).
- Chain rule of probability: p(x1, ..., xn) = Π p(x_i | x_1, ..., x_{i-1}).

## Summary statistics and independence
- Expectation E[X] = Σ x p(x) or ∫ x p(x)dx; variance V[X] = E[(X - μ)²] = E[X²] - μ²; standard deviation is its square root.
- Covariance Cov(X, Y) = E[(X - μ_X)(Y - μ_Y)]; correlation normalizes it to [-1, 1].
- X and Y are **independent** iff p(x, y) = p(x)p(y); then E[XY] = E[X]E[Y], but uncorrelated does not imply independent.
- Conditional independence X ⟂ Y | Z means p(x, y|z) = p(x|z)p(y|z).

## Gaussian distribution
- N(x; μ, Σ) = (2π)^{-d/2} |Σ|^{-1/2} exp(-½(x - μ)ᵀΣ^{-1}(x - μ)).
- Parameterized by mean μ and covariance Σ (symmetric positive definite); the 1-D case is N(x; μ, σ²).
- Central limit theorem: sums of many independent variables tend to Gaussian.
- Linear transformations of Gaussians stay Gaussian: if X ~ N(μ, Σ) then AX + b ~ N(Aμ + b, AΣAᵀ).

## Conjugacy and the exponential family
- The exponential family has p(x|θ) = h(x)exp(θᵀφ(x) - A(θ)), with sufficient statistic φ and log-partition A; it includes Bernoulli, Gaussian, Poisson and more.
- A prior is **conjugate** to a likelihood if the posterior stays in the same family - e.g. Beta-Bernoulli, Gaussian-Gaussian (with known variance), Dirichlet-Multinomial.
- Conjugacy makes Bayesian updates closed-form, which is why these pairs appear throughout probabilistic ML.

## Change of variables
- For a bijective transform y = f(x), p_Y(y) = p_X(f^{-1}(y))·|det(∂f^{-1}/∂y)| (the inverse-transform / Jacobian formula).
- In one dimension: p_Y(y) = p_X(x)/|dy/dx| at x = f^{-1}(y).
- Applications: inverse-transform sampling (sample U ~ Uniform(0,1), return F^{-1}(U)), normalizing flows, and deriving distributions of transformed random variables.

**Exam tip:** In Bayes problems, name prior, likelihood, posterior and evidence explicitly, and always state the normalizing constant or compute it by marginalization.

## Quick self-check
1. State Bayes' theorem. p(y|x) = p(x|y)p(y)/p(x).
2. What is conjugate prior for a Bernoulli likelihood? The Beta distribution.
3. Why does the Jacobian appear in a change of variables? It rescales probability masses when the transformation stretches or compresses space.
