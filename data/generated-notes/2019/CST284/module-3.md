# MATHEMATICS FOR MACHINE LEARNING (CST284) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces probability theory as needed in machine learning: probability spaces, rules of probability, Bayes' theorem, summary statistics, standard distributions, the exponential family, and transformations of random variables. These ideas underlie probabilistic models, Bayesian inference and generative modelling.

## Construction of a probability space
A probability space is a triple (Omega, F, P):
- **Sample space Omega:** the set of all outcomes.
- **Event space F:** a sigma-algebra of subsets of Omega (contains Omega, closed under complement and countable union).
- **Probability measure P:** assigns numbers in [0,1] with P(Omega) = 1 and countable additivity for disjoint events.

## Discrete and continuous probabilities
- **Discrete:** a probability mass function p(x) with p(x) >= 0 and sum p(x) = 1; e.g., Bernoulli, binomial, Poisson.
- **Continuous:** a probability density function p(x) with p(x) >= 0 and integral p(x)dx = 1; probabilities are areas: P(a <= X <= b) = integral from a to b of p(x)dx, and P(X = x) = 0.
- The cumulative distribution function F(x) = P(X <= x) works for both types.
**Exam tip:** Remember a density can exceed 1 - only its integral must be 1.

## Sum rule, product rule and Bayes' theorem
- **Sum rule:** p(x) = integral p(x,y) dy (marginalisation).
- **Product rule:** p(x,y) = p(x|y) p(y) = p(y|x) p(x).
- **Bayes' theorem:** p(x|y) = p(y|x) p(x) / p(y), with p(y) = integral p(y|x)p(x)dx.
- Interpretation: posterior is proportional to likelihood times prior; the denominator is the evidence (normaliser).
Example: if a test detects a disease with 99% sensitivity and 5% false positives, and prevalence is 1%, then P(disease|positive) = 0.99 x 0.01 / (0.99 x 0.01 + 0.05 x 0.99) = 0.167 - only 16.7%.

## Summary statistics and independence
- **Mean (expected value):** E[X] = sum x p(x) or integral x p(x) dx.
- **Variance:** Var[X] = E[X^2] - (E[X])^2; **standard deviation** is its square root.
- **Covariance:** Cov(X,Y) = E[(X - EX)(Y - EY)]; correlation normalises it to [-1,1].
- **Independence:** X and Y are independent iff p(x,y) = p(x)p(y), equivalently p(x|y) = p(x); independence implies zero covariance, but zero covariance does not imply independence.

## Important probability distributions
- **Bernoulli(p):** binary outcome; mean p, variance p(1-p).
- **Binomial(n,p):** number of successes in n trials.
- **Categorical / multinomial:** generalisations to more outcomes.
- **Gaussian N(mu, sigma^2):** the central continuous distribution, justified by the central limit theorem; density (1/sqrt(2 pi sigma^2)) exp(-(x - mu)^2/(2 sigma^2)).
- **Uniform, Beta, Dirichlet:** Beta and Dirichlet are conjugate priors for Bernoulli/categorical.
- **Poisson(lambda):** counts of rare events; **Exponential(lambda):** waiting times.

## Conjugacy and the exponential family
- **Exponential family:** p(x|theta) = h(x) exp(eta(theta)^T t(x) - A(theta)), with natural parameter eta, sufficient statistic t(x) and log-partition A; Gaussian, Bernoulli, Beta and Poisson are members.
- **Conjugacy:** a prior is conjugate to a likelihood if the posterior has the same family - e.g., Beta prior with Bernoulli likelihood gives a Beta posterior; Gaussian prior with Gaussian likelihood gives a Gaussian posterior.
- Benefits: closed-form posteriors, sufficient statistics and tractable updates.
**Exam tip:** For a Beta(a,b) prior and k successes in n trials, the posterior is Beta(a+k, b+n-k) - memorise this update.

## Change of variables / inverse transform
If X is continuous with pdf p_X and Y = g(X) is a monotonic transformation, then
**p_Y(y) = p_X(g^-1(y)) |d/dy g^-1(y)|**.
- In higher dimensions: p_Y(y) = p_X(x) |det(dx/dy)|, the Jacobian factor.
- **Inverse transform sampling:** if U ~ Uniform(0,1) and F is a CDF, then X = F^-1(U) has distribution F - the basis of random sampling.
**Exam tip:** Never forget the absolute Jacobian - omitting it is the standard mistake.

## Quick self-check
1. State Bayes' theorem. - p(x|y) = p(y|x)p(x)/p(y).
2. Does zero covariance imply independence? - No; only the converse holds in general.
3. What is inverse transform sampling? - Generating X = F^-1(U) from U ~ Uniform(0,1) to sample from CDF F.
