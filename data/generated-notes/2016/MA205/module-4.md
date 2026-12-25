# Probability (MA205) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Many engineering problems involve several random quantities at once, or a sequence of random states evolving in time. This module introduces joint distributions and the Markov chain, a simple and powerful model for random processes.

## Joint distributions
For two random variables X and Y:

- Discrete joint PMF p(x, y) = P(X = x, Y = y), with ΣₓΣᵧ p(x, y) = 1.
- Marginal distributions: p_X(x) = Σᵧ p(x, y), and similarly for Y.
- Conditional distribution: p(x | y) = p(x, y) / p_Y(y).
- X and Y are independent when p(x, y) = p_X(x) p_Y(y) for all x, y.

**Exam tip:** Marginals come from summing a row or column of the joint table - always check that they each sum to 1.

## Covariance and correlation
- E(X + Y) = E(X) + E(Y) always.
- Cov(X, Y) = E(XY) − E(X)E(Y).
- Var(X + Y) = Var(X) + Var(Y) + 2Cov(X, Y); if independent, the covariance is zero and variances add.
- Correlation coefficient ρ = Cov(X, Y)/(σ_X σ_Y), with −1 ≤ ρ ≤ 1.

**Exam tip:** Zero covariance does not generally imply independence - it only rules out linear dependence.

## Markov chains
A Markov chain is a sequence X₀, X₁, … where the future depends only on the present state: P(X_{n+1} = j | X_n = i, past) = P(X_{n+1} = j | X_n = i) = p_ij.

- The transition matrix P has rows summing to 1 (row-stochastic).
- The n-step transition matrix is Pⁿ; state distributions evolve as π_(n+1) = π_n P.
- A stationary distribution satisfies π = πP, with Σ π_i = 1.

**Past KTU question:** A man drives or takes the train each day. He never takes the train two days running; after driving, he is equally likely to drive or take the train the next day. On day 1 he tosses a fair die and drives iff a six appears. Find (i) the probability he takes the train on day 3 and (ii) the probability he drives in the long run.

- States: D (drive), T (train). Transition matrix rows D→[0.5, 0.5], T→[1, 0].
- Initial π₁ = [1/6, 5/6]. Then π₂ = [11/12, 1/12], π₃ = [13/24, 11/24], so P(train on day 3) = 11/24 ≈ 0.458.
- Long run: π_T = 0.5π_D and π_D + π_T = 1 give π = [2/3, 1/3], so P(drive) = 2/3.

**Exam tip:** Write the transition matrix from the wording first; then every calculation is matrix multiplication.

## Quick self-check
1. How do you get a marginal from a joint distribution? - Sum over the other variable.
2. What defines a Markov process? - The future depends only on the present state, not the past path.
3. What is a stationary distribution? - A distribution unchanged by the transition matrix, π = πP.
