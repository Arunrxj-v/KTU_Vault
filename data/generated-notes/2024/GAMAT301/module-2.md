# Mathematics for Computer and Information Science (GAMAT301) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module extends probability to continuous random variables described by densities. It covers distribution functions, moments, the three fundamental models - uniform, normal and exponential - and the joint behaviour of two continuous variables.

## Continuous random variables and density
A continuous RV has a **probability density function** f(x) ≥ 0 with P(a ≤ X ≤ b) = ∫_a^b f(x) dx and ∫_{-∞}^{∞} f(x) dx = 1.
- Individual points have probability zero: P(X = c) = 0, so ≤ and < are interchangeable.
- f(x) itself may exceed 1; it is a density, not a probability.
- **Exam tip:** To find a constant k in f(x) = kx on [0, 2], impose ∫ f(x) dx = 1.

## Cumulative distribution function
F(x) = P(X ≤ x) = ∫_{-∞}^x f(t) dt, and f(x) = F′(x) where F is differentiable.
- P(a < X < b) = F(b) - F(a).
- F is non-decreasing, with F(-∞) = 0 and F(∞) = 1.

## Expectation, mean and variance
E(X) = ∫ x f(x) dx and E(g(X)) = ∫ g(x) f(x) dx.
- μ = E(X), Var(X) = E(X²) - μ², and linearity holds exactly as in the discrete case.

## Uniform distribution
X ~ U(a, b): f(x) = 1/(b - a) on [a, b] and 0 outside.
- Mean (a + b)/2, variance (b - a)²/12.
- **Example:** if a bus arrives every 10 minutes uniformly, the expected wait is 5 minutes.

## Normal distribution
X ~ N(μ, σ²): f(x) = (1/(σ√(2π))) exp[-(x - μ)²/(2σ²)].
- Symmetric about μ, with mean μ and variance σ².
- Standardise Z = (X - μ)/σ ~ N(0, 1) and use standard normal tables.
- **Example:** for μ = 60, σ = 10, P(X ≤ 70) = P(Z ≤ 1) ≈ 0.8413.
- **Exam tip:** Sketch the bell curve to decide whether to subtract from 1.

## Exponential distribution
X ~ Exp(λ): f(x) = λ e^{-λx} for x ≥ 0, and F(x) = 1 - e^{-λx}.
- Mean 1/λ, variance 1/λ².
- **Memoryless property:** P(X > s + t | X > s) = P(X > t) - the key property for interarrival times.

## Joint pdf and marginal pdf
For two continuous RVs: f(x, y) ≥ 0, ∫∫ f(x, y) dx dy = 1, and P((X, Y) ∈ A) = ∬_A f(x, y) dx dy.
- **Marginal densities:** f_X(x) = ∫ f(x, y) dy and f_Y(y) = ∫ f(x, y) dx.
- X and Y are independent iff f(x, y) = f_X(x) f_Y(y) for all x, y.
- **Exam tip:** Read the limits of integration from the region where f is non-zero.

## Expectation of a function of two continuous variables
E(g(X, Y)) = ∫∫ g(x, y) f(x, y) dx dy.
- E(X + Y) = E(X) + E(Y); if X and Y are independent, E(XY) = E(X)E(Y), Cov(X, Y) = 0 and Var(X + Y) = Var(X) + Var(Y).
- Cov(X, Y) = E(XY) - E(X)E(Y).

## Quick self-check
1. What is P(X = 3) for a continuous RV? - Zero.
2. What are the mean and variance of U(2, 8)? - Mean 5, variance 3.
3. Which distribution is memoryless? - The exponential distribution.
