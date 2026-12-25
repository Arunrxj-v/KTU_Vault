# Advanced Mathematics For Computer Science (HNCST409) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Probability supplies the language for uncertainty in algorithms, data and hardware, while random processes model how systems evolve over time. This module covers distributions, limit theorems and Markov chains, the three tools most often used in computer-science applications.

## Probability Foundations
Probability assigns a number between 0 and 1 to each event in a sample space, with the whole space having probability 1 and disjoint events adding.
- Conditional probability is P(A | B) = P(A and B) / P(B), defined only when P(B) > 0.
- Events A and B are independent when P(A and B) = P(A) P(B).
- The law of total probability uses a partition: P(A) = sum over i of P(A | B_i) P(B_i).
- Bayes' theorem reverses conditioning: P(B_i | A) = P(A | B_i) P(B_i) / P(A).
**Example:** with 1 percent prevalence, 99 percent sensitivity and a 5 percent false-positive rate, the posterior probability of disease after a positive test is only about 0.167.
**Exam tip:** In every Bayes problem write the partition and the priors first; most marks are lost by mixing the two conditional directions.

## Random Variables and Distributions
A random variable maps outcomes to numbers, described by a probability mass function, density function or cumulative distribution F(x) = P(X <= x).
- Expectation is E[X] = sum x p(x) or integral x f(x) dx; variance is Var(X) = E[X^2] - (E[X])^2.
- Common distributions: Bernoulli, binomial, Poisson, uniform, exponential and Gaussian.
- Poisson(lambda) approximates binomial(n, p) when lambda = np, n is large and p is small.
- About 68 percent of a Gaussian's mass lies within one standard deviation of its mean.
**Exam tip:** Memorise the mean and variance of each named distribution; they are routinely asked directly.

## Limit Theorems
Limit theorems describe sums of many random variables.
- Markov's inequality: P(X >= a) <= E[X] / a for non-negative X; Chebyshev: P(|X - mu| >= k sigma) <= 1 / k^2.
- The weak law of large numbers says the sample mean converges in probability to the true mean.
- The central limit theorem (CLT) says (S_n - n mu) / (sigma sqrt(n)) tends to the standard normal N(0, 1).
**Example:** averaging 100 independent uniform(0, 1) samples gives roughly N(0.5, 1/1200), so a 95 percent interval is about 0.5 +/- 0.057.
**Exam tip:** Apply a continuity correction when the CLT approximates a discrete count.

## Markov Chains
A Markov chain is a sequence where the next state depends only on the current state, described by a transition matrix P whose rows sum to 1.
- The state distribution evolves as pi_{k+1} = pi_k P.
- A stationary distribution satisfies pi = pi P with the entries summing to 1.
- A finite chain has a unique stationary distribution when it is irreducible and aperiodic (ergodic).
- Absorbing states are analysed using hitting probabilities and expected hitting times.
**Example:** for P = [[0.9, 0.1], [0.2, 0.8]], solving pi = pi P gives pi = (2/3, 1/3).
**Exam tip:** Solve the stationary equations together with normalisation; they are dependent, so drop one equation.

## Quick self-check
1. **State Bayes' theorem for a partition.** P(B_i | A) = P(A | B_i) P(B_i) / sum_j P(A | B_j) P(B_j).
2. **What is the CLT limit?** Standardised sums converge to the standard normal distribution.
3. **When does a finite Markov chain have a unique stationary distribution?** When it is irreducible and aperiodic.
