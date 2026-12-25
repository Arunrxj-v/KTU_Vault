# Probability And Statistics (221TCE100) - Module 2
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*
## Module overview
The axioms of probability, conditional probability and independence, random variables and the standard distributions used in engineering reliability and quality control.
## Axioms and events
Sample space S contains all outcomes. The Kolmogorov axioms are P(S) = 1, P(A) >= 0, and countable additivity for mutually exclusive events. Useful rules:
- Addition: P(A union B) = P(A) + P(B) - P(A intersection B).
- Complement: P(A') = 1 - P(A).
## Conditional probability and independence
P(A | B) = P(A intersection B) / P(B), provided P(B) > 0. A and B are independent when P(A intersection B) = P(A) P(B). The multiplication rule, the total probability theorem and Bayes' theorem follow:
P(A_i | B) = P(B | A_i) P(A_i) / sum_j P(B | A_j) P(A_j).
**Exam tip:** In Bayes problems, write the total probability denominator first and then place the single numerator for the event asked. Convert all percentages to probabilities and check they sum to one.
## Random variables
- **Discrete:** probability mass function p(x); E[X] = sum x p(x).
- **Continuous:** density f(x) with cumulative F(x) = integral of f from -infinity to x.
- Expectation is linear: E[aX + b] = a E[X] + b; variance Var(X) = E[X^2] - (E[X])^2 and Var(aX + b) = a^2 Var(X).
## Common distributions
- **Binomial(n, p):** number of successes in n trials; mean np, variance np(1 - p).
- **Poisson(lambda):** counts of rare events per interval; mean = variance = lambda; good approximation to binomial for large n and small p.
- **Geometric(p):** trials up to first success; mean 1/p; memoryless.
- **Uniform(a, b), Exponential(lambda):** exponential has mean 1/lambda, is memoryless and models time between events.
- **Normal(mu, sigma^2):** standardise Z = (X - mu)/sigma; sums of independent normals are normal.
## Quick self-check
1. State Bayes' theorem in words. - Posterior of a cause given an effect equals likelihood times prior, divided by the total probability of the effect.
2. When does the Poisson approximate the binomial? - Large n, small p, with np moderate.
3. What is the memoryless property? - P(T > s + t | T > s) = P(T > t); the exponential and geometric distributions have it.
