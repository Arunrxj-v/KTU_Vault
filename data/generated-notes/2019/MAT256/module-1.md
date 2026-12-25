# Probability And Statistical Modelling (MAT256) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

This module reviews the probabilistic foundation of statistical modelling: random variables, their distributions and moments, the standard discrete and continuous families, and routine computations such as normalizing constants, means, variances and interval probabilities.

## Random variables and probability distributions

A random variable X assigns a number to each outcome. Its distribution is described by a pmf p(x) = P(X=x) (discrete) or a pdf f(x) (continuous), with a cumulative distribution F(x) = P(X ≤ x).

- For a discrete distribution, Σp(x) = 1 and P(a < X ≤ b) = F(b) − F(a).
- For a continuous distribution, ∫f(x)dx = 1 and P(a < X < b) = ∫_a^b f(x)dx.

**Past KTU question:** For the random variable X with the given probability distribution, find (i) the value of k and (ii) P(X < 2).

**Past KTU question:** The diameter of an electric cable has density f(x) = kx(1−x), 0 ≤ x ≤ 1, and 0 otherwise. Find k and the mean diameter. (Normalization gives k = 6; E[X] = 0.5.)

## Expectation and variance

- E[X] = Σ x p(x) or ∫ x f(x) dx; E[g(X)] = Σ g(x)p(x) or ∫ g(x)f(x)dx.
- Var(X) = E[X²] − (E[X])²; SD(X) = √Var(X).
- For independent observations, variances add: Var(X̄) = Var(X)/n.

**Past KTU question:** A random variable takes values x = 0, 1, 2, 3, 4 with given probabilities; find E(X).

**Past KTU question:** X is uniformly distributed with mean 1 and variance 4/3. If three independent observations of X are made, find the mean and variance of their average. (a = −1, b = 3 from the uniform mean and variance; the sample mean has mean 1 and variance 4/9.)

**Past KTU question:** X is continuous with density f(x); find the value of k, and the mean and variance of X.

## Standard discrete distributions

- **Binomial(n, p):** P(X=k) = C(n,k)p^k(1−p)^{n−k}, mean np, variance np(1−p).
- **Poisson(λ):** P(X=k) = e^{−λ}λ^k/k!, mean = variance = λ.
- **Uniform on {1,...,n}:** each outcome equally likely, mean (n+1)/2 - the balanced die is the case n = 6.
- **Geometric and hypergeometric** for waiting times and sampling without replacement.

**Past KTU question:** If X follows a Poisson distribution with mean 6, find P(X = 1) and V(X). (P(X=1) = 6e^{−6} ≈ 0.0149; V(X) = 6.)

**Past KTU question:** A gambler plays a die game with given rules; find the probability distribution of his winnings.

**Past KTU question:** Two dice are thrown simultaneously; find the probability distribution of the sum. (The 36 outcomes are equally likely; the sum ranges from 2 to 12 with probabilities 1/36, 2/36, ..., 6/36, ..., 1/36.)

## Standard continuous distributions

- **Uniform(a, b):** mean (a+b)/2, variance (b−a)²/12.
- **Exponential(λ):** f = λe^{−λx}, mean 1/λ, variance 1/λ², memoryless - used for lifetimes and inter-arrival times.
- **Normal(μ, σ²):** standardize Z = (X−μ)/σ and use the normal table.

**Past KTU question:** The reaction temperature X has a uniform distribution on (−5, 5). Compute P(X < 0). (0.5.)

**Past KTU question:** The distance a car runs before a failure is exponentially distributed with a given mean; find the probability that it runs more than 75. (P(X > 75) = e^{−75/mean}.)

**Past KTU question:** In a normal distribution, 31 % of the items are under 45 and 8 % are over 64. Find the mean and standard deviation. (z = −0.496 and 1.405, giving σ ≈ 10 and μ ≈ 50.)

## Joint distributions

For two variables, the joint density f(x, y) gives the marginal f_X(x) = ∫f(x, y)dy, and X, Y are independent exactly when f(x, y) = f_X(x)f_Y(y).

**Past KTU question:** The density function of a two-dimensional random variable (X, Y) is given; check whether X and Y are independent.

## Quick self-check

1. How do you find an unknown constant in a pdf? - Enforce that the density integrates to 1.
2. Give the mean and variance of Poisson(λ). - Both equal λ.
3. State the variance of a sample mean of n independent observations. - Var(X)/n.
