# Mathematics for Computer and Information Science (GAMAT301) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module presents the limiting results that justify statistical inference - Markov's and Chebyshev's inequalities, the law of large numbers and the central limit theorem - and introduces stochastic processes with the Poisson process as the central example.

## Markov's inequality
If X ≥ 0 and a > 0, then P(X ≥ a) ≤ E(X)/a.
- It needs only non-negativity and a finite mean.
- **Example:** E(X) = 4, a = 10 gives P(X ≥ 10) ≤ 0.4.
- **Exam tip:** Apply it to X = (Y - μ)² when you need a tail bound for a general Y.

## Chebyshev's inequality
For any RV with mean μ and variance σ²: P(|X - μ| ≥ k) ≤ σ²/k², equivalently P(|X - μ| ≥ kσ) ≤ 1/k².
- It follows from Markov's inequality applied to (X - μ)².
- **Example:** σ = 2, k = 3 gives P(|X - μ| ≥ 3) ≤ 4/9.
- Complementary form: P(|X - μ| < k) ≥ 1 - σ²/k².

## Law of large numbers and central limit theorem
- **Strong law of large numbers** (stated without proof): for iid X_i with mean μ, the sample mean X̄_n → μ almost surely as n → ∞.
- **Central limit theorem** (without proof): for iid X_i with mean μ and variance σ², (X̄_n - μ)/(σ/√n) is approximately N(0, 1) for large n; equivalently ΣX_i is approximately N(nμ, nσ²).
- **Exam tip:** The CLT gives approximate interval probabilities: P(|X̄_n - μ| ≤ d) ≈ 2Φ(d√n/σ) - 1.

## Stochastic processes: discrete and continuous time
A **stochastic process** is a family {X(t): t ∈ T} of random variables indexed by time.
- **Discrete-time** process: T = {0, 1, 2, ...}, e.g. a Markov chain or random walk.
- **Continuous-time** process: T = [0, ∞), e.g. a Poisson process or Brownian motion.
- The **state space** is the set of possible values of X(t).

## Counting processes and the Poisson process
A **counting process** N(t) counts events in [0, t]: N(t) ≥ 0, it is non-decreasing and integer-valued, and it has independent increments when events in disjoint intervals are independent.
- **Poisson process** with rate λ: increments are independent and N(t + s) - N(s) ~ Poisson(λt).
- Consequences: E[N(t)] = λt and Var[N(t)] = λt.
- **Exam tip:** "Independent increments plus Poisson counts" identifies a Poisson process; compute interval counts by subtraction.

## Interarrival times
Let T_i be the time between successive events of a rate-λ Poisson process.
- The T_i are independent and Exp(λ): P(T_i > t) = e^{-λt}, with mean 1/λ.
- The time of the n-th event, S_n = T_1 + ... + T_n, follows a gamma distribution with parameters n and λ.
- N(t) ≥ n iff S_n ≤ t - the duality between counts and arrivals.
- **Example:** λ = 3 per hour gives an expected gap of 20 minutes.

## Quick self-check
1. State Chebyshev's inequality. - P(|X - μ| ≥ k) ≤ σ²/k².
2. What are the mean and variance of N(t) in a Poisson process? - Both equal λt.
3. What distribution do interarrival times follow? - Exponential, independent of each other.
