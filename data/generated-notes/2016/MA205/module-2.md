# Probability (MA205) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Random variables turn outcomes into numbers so that probability can be handled with functions and calculus. This module defines discrete and continuous random variables, their distributions, and the expectation and variance that summarise them.

## Random variables and distributions
A random variable X is a function mapping each outcome to a real number.

- Discrete: described by a probability mass function (PMF) p(x) = P(X = x), with Σ p(x) = 1.
- Continuous: described by a probability density function f(x) with ∫ f(x) dx = 1; P(a ≤ X ≤ b) = ∫ₐᵇ f(x) dx.
- Cumulative distribution function F(x) = P(X ≤ x) is non-decreasing from 0 to 1; for continuous X, F′(x) = f(x).
- P(a < X ≤ b) = F(b) − F(a).

**Exam tip:** A PDF can exceed 1 at a point - it is density, not probability; only probabilities (integrals) are bounded by 1.

## Expectation and variance
- E(X) = Σ x p(x) or ∫ x f(x) dx.
- E(g(X)) = Σ g(x) p(x) or ∫ g(x) f(x) dx - the "law of the unconscious statistician".
- Var(X) = E(X²) − [E(X)]²; Var(aX + b) = a² Var(X).
- Standard deviation σ = √Var(X).
- Moment generating function M_X(t) = E(e^{tX}); derivatives at t = 0 give the moments.

Example: for X uniform on {1, 2, 3, 4}, E(X) = 2.5 and Var(X) = 1.25.

**Exam tip:** Compute E(X²) first, then subtract the square of the mean - it is less error-prone than the definition with deviations.

## Past KTU question: distribution with an unknown constant
A typical question gives a PMF such as p(x) = c·x for x = 1, 2, 3, 4, and asks for (i) c, (ii) the distribution function, and (iii) E(Y) where Y = X² + 2X.

**Past KTU question:** The probability distribution of a random variable X is given; find the value of c, the distribution function, and if Y = X² + 2X then find E(Y).

- Use Σ p(x) = 1 to find c (here c(1+2+3+4) = 1 gives c = 0.1).
- Build F(x) as the running sum of p at each value.
- Use E(Y) = Σ (x² + 2x) p(x) = E(X²) + 2E(X).

## Joint expectation notes
For functions of one variable the PMF is enough, but if Y depends on two variables, use the joint distribution. This module's single-variable machinery extends directly: replace sums by double sums or integrals.

## Quick self-check
1. What two properties must a PMF satisfy? - Non-negative values summing to 1.
2. State the shortcut formula for variance. - Var(X) = E(X²) − [E(X)]².
3. If Y = 3X + 2, how does variance change? - Var(Y) = 9 Var(X).
