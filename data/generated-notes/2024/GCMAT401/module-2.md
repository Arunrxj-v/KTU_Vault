# Mathematics for Physical Science (GCMAT401) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module extends probability to continuous random variables: probability density functions, expectation and variance, the uniform, normal and exponential distributions, and joint densities for two continuous variables.

## Continuous random variables
X is continuous if it has a probability density function (pdf) f(x) >= 0 with the total integral equal to 1.
- P(a <= X <= b) = integral from a to b of f(x) dx (the probability of an exact value is zero).
- CDF: F(x) = integral from -infinity to x of f(t) dt, and f(x) = F'(x) where differentiable.
- P(X > a) = 1 - F(a).

## Expectation, mean and variance
- E(X) = integral x f(x) dx = mu.
- E(g(X)) = integral g(x) f(x) dx.
- Var(X) = E(X^2) - mu^2 = sigma^2.
- The same rules (linearity, Var(aX+b) = a^2 Var(X)) hold as in the discrete case.
**Exam tip:** Use symmetry of the density about a point to spot the mean instantly.

## Uniform distribution
X ~ U(a, b): f(x) = 1/(b-a) on [a, b] and 0 otherwise.
- Mean = (a+b)/2, variance = (b-a)^2/12.
- CDF: F(x) = (x-a)/(b-a) on the interval.

## Normal distribution
X ~ N(mu, sigma^2): f(x) = (1 / (sigma sqrt(2 pi))) exp(-(x - mu)^2 / (2 sigma^2)).
- Bell-shaped and symmetric about mu; mean = median = mode = mu; variance sigma^2.
- Standardisation: Z = (X - mu)/sigma ~ N(0, 1), with the standard normal table giving Phi(z).
- P(a < X < b) = Phi((b-mu)/sigma) - Phi((a-mu)/sigma).
- The 68-95-99.7 rule: about 68%, 95% and 99.7% of values lie within 1, 2 and 3 sigma.

## Exponential distribution
X ~ Exp(lambda): f(x) = lambda e^(-lambda x), x >= 0.
- Mean = 1/lambda, variance = 1/lambda^2.
- Memoryless: P(X > s + t | X > s) = P(X > t).
- Models waiting times and lifetimes.

## Joint pdf of two continuous random variables
- Joint density f(x, y) with double integral 1; P((X, Y) in A) is the double integral over A.
- Marginal pdf: f_X(x) = integral over y of f(x, y) dy (and similarly f_Y).
- Independence: f(x, y) = f_X(x) f_Y(y) for all x, y.
- E(g(X, Y)) = double integral g(x, y) f(x, y) dx dy.
- Covariance as before: Cov(X, Y) = E(XY) - E(X)E(Y).

## Quick self-check
1. Mean and variance of U(a, b)? - (a+b)/2 and (b-a)^2/12.
2. How is a normal variable standardised? - Z = (X - mu)/sigma.
3. What is the memoryless property? - P(X > s+t | X > s) = P(X > t).
