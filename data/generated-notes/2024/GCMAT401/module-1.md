# Mathematics for Physical Science (GCMAT401) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers discrete probability: random variables and their distributions, expectation, mean and variance, the binomial and Poisson models (including the Poisson limit of the binomial), and the joint behaviour of two discrete random variables.

## Random variables and probability distributions
A random variable (RV) maps each outcome of a random experiment to a real number; it is discrete if it takes countably many values.
- The probability mass function (pmf) satisfies p(x) >= 0 and sum p(x) = 1.
- The cumulative distribution function (CDF) is F(x) = P(X <= x) = sum over t <= x of p(t); it is non-decreasing, right-continuous, with F(-infinity) = 0 and F(+infinity) = 1.
- P(a < X <= b) = F(b) - F(a).

## Expectation, mean and variance
- E(X) = sum x p(x) = mu.
- E(g(X)) = sum g(x) p(x).
- Var(X) = E(X^2) - [E(X)]^2 = sigma^2; standard deviation sigma.
- Var(aX + b) = a^2 Var(X).
**Exam tip:** Compute E(X^2) first and subtract mu^2 - it is usually quicker than the deviation formula.

## Binomial distribution
X ~ B(n, p): number of successes in n independent trials, each with probability p.
- p(x) = C(n, x) p^x (1-p)^(n-x), x = 0..n.
- Mean = np, variance = np(1-p).

## Poisson distribution
X ~ Poisson(lambda): counts of rare events in a fixed interval, p(x) = e^(-lambda) lambda^x / x!, x = 0, 1, 2, ...
- Mean = variance = lambda.
- Poisson as a limit of the binomial: with n -> infinity, p -> 0 and np = lambda fixed, C(n,x) p^x (1-p)^(n-x) -> e^(-lambda) lambda^x / x!.
- Used for arrivals, defects and radioactive counts.

## Joint pmf of two discrete random variables
For X and Y, the joint pmf p(x, y) = P(X = x, Y = y) satisfies sum over x, y of p(x, y) = 1.
- Marginal pmf: p_X(x) = sum over y of p(x, y); p_Y(y) = sum over x of p(x, y).
- Independent random variables: p(x, y) = p_X(x) p_Y(y) for all x, y (equivalently the joint CDF factorises).
- Expected value of a function: E(g(X, Y)) = sum over x, y of g(x, y) p(x, y).
- Cov(X, Y) = E(XY) - E(X)E(Y); zero covariance for independent variables (converse not always true).

## Quick self-check
1. Give mean and variance of B(n, p). - np and np(1-p).
2. When does the binomial tend to the Poisson? - When n is large, p is small and np = lambda stays fixed.
3. How do you obtain a marginal pmf? - Sum the joint pmf over the other variable.
