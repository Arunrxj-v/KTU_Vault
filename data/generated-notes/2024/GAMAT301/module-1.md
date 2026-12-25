# Mathematics for Computer and Information Science (GAMAT301) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module develops the language of discrete probability: random variables, their distributions and summary measures, and the two standard models - binomial and Poisson. It closes with joint distributions of two discrete variables, marginal distributions, independence and expectations of functions.

## Random variables and their distributions
A **random variable** (RV) is a real-valued function X on the sample space, so each outcome ω maps to X(ω). A **discrete** RV takes finitely or countably many values.
- The **probability mass function** (pmf) p(x) = P(X = x) satisfies p(x) ≥ 0 and Σ p(x) = 1.
- **Example:** two fair coin tosses, X = number of heads: p(0) = 1/4, p(1) = 1/2, p(2) = 1/4.
- **Exam tip:** Always check that a given pmf sums to one before using it.

## Cumulative distribution function
For a discrete RV, F(x) = P(X ≤ x) = Σ_{t ≤ x} p(t).
- F is non-decreasing and right-continuous, with F(-∞) = 0 and F(∞) = 1.
- p(x) = F(x) - F(x⁻), the jump at x.
- **Exam tip:** For interval probabilities use P(a < X ≤ b) = F(b) - F(a).

## Expectation, mean and variance
E(X) = Σ x·p(x), and more generally E(g(X)) = Σ g(x)·p(x).
- **Mean** μ = E(X); **variance** Var(X) = E(X²) - μ²; standard deviation σ = √Var(X).
- Linearity: E(aX + b) = aE(X) + b and Var(aX + b) = a²Var(X).
- **Example:** for a fair die, μ = 3.5 and Var(X) = 35/12 ≈ 2.917.

## Binomial distribution
X ~ Bin(n, p) counts successes in n independent trials with success probability p:
p(x) = C(n, x) p^x (1 - p)^{n-x}, x = 0, 1, ..., n.
- Mean np, variance np(1 - p).
- **Example:** n = 10, p = 0.3 gives P(X = 2) = C(10,2)(0.3)²(0.7)⁸ ≈ 0.2335.

## Poisson distribution
X ~ Poisson(λ): p(x) = e^{-λ} λ^x / x!, x = 0, 1, 2, ...
- Mean = variance = λ.
- It models counts of rare events in time or space: arrivals, defects, accidents.
- **Poisson as a limit of the binomial:** if n → ∞ and p → 0 with np → λ, then Bin(n, p) tends to Poisson(λ). Practically, use Poisson when n is large and p small.
- **Example:** λ = 2 calls per minute gives P(X = 1) = 2e^{-2} ≈ 0.2707.

## Joint pmf, marginal pmf and independence
For two discrete RVs X and Y, the joint pmf is p(x, y) = P(X = x, Y = y), with Σ_x Σ_y p(x, y) = 1.
- **Marginal pmf:** p_X(x) = Σ_y p(x, y) and p_Y(y) = Σ_x p(x, y).
- X and Y are **independent** iff p(x, y) = p_X(x) p_Y(y) for all x, y.
- **Exam tip:** Independence requires the product for every pair; one matching pair is not enough.

## Expected value of a function of two discrete variables
E(g(X, Y)) = Σ_x Σ_y g(x, y) p(x, y).
- Consequences: E(X + Y) = E(X) + E(Y) always; for independent X and Y, E(XY) = E(X)E(Y) and Cov(X, Y) = 0.
- Cov(X, Y) = E(XY) - E(X)E(Y), and Var(X + Y) = Var(X) + Var(Y) + 2Cov(X, Y).

## Quick self-check
1. What are the mean and variance of Bin(20, 0.1)? - Mean 2, variance 1.8.
2. When is Poisson a good approximation to binomial? - Large n, small p, with λ = np moderate.
3. If X and Y are independent, what is E(XY)? - E(X)E(Y).
