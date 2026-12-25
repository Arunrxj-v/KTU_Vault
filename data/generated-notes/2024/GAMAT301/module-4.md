# Mathematics for Computer and Information Science (GAMAT301) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module studies Markov chains - systems whose future depends on the present only - and the tools for their long-run behaviour: the Markov property, the random walk, the Chapman-Kolmogorov equations and the classification of states.

## Markov chains and transition matrices
A discrete-time **Markov chain** is a sequence X_0, X_1, ... satisfying the **Markov property**:
P(X_{n+1} = j | X_n = i, X_{n-1}, ...) = P(X_{n+1} = j | X_n = i).
- The process is described by one-step **transition probabilities** p_ij and the matrix P = (p_ij), whose rows sum to 1 (a stochastic matrix).
- The state distribution evolves as π^(n) = π^(0) P^n.
- **Exam tip:** Always check that row sums equal 1 before computing.

## Random walk model
A simple **random walk** is S_n = X_1 + ... + X_n with iid steps X_i ∈ {+1, -1}, P(+1) = p and P(-1) = q.
- In the symmetric case p = q = 1/2, S_n is a Markov chain on the integers with p_{i,i+1} = p and p_{i,i-1} = q.
- It models gambling capital, simplified stock prices and diffusion.
- Mean displacement per step p - q; variance per step 4pq.

## Chapman-Kolmogorov equations
The n-step transition probabilities satisfy p_ij^(n+m) = Σ_k p_ik^(n) p_kj^(m), i.e. P^(n) = P^n.
- **Example:** for P = [[0.7, 0.3], [0.4, 0.6]], P² = [[0.61, 0.39], [0.52, 0.48]].
- Use them to find the probability of a particular chain of states by multiplying along the path: P(X_0 = i, X_1 = j, X_2 = k) = π_i p_ij p_jk.
- **Exam tip:** Matrix multiplication is exactly the bookkeeping of summing over intermediate states.

## Classification of states
- j is **accessible** from i if p_ij^(n) > 0 for some n; i and j **communicate** if each is accessible from the other.
- State i is **recurrent** if a return is certain (equivalently Σ_n p_ii^(n) = ∞); it is **transient** if there is a positive probability of never returning.
- In a finite chain every state is either recurrent or transient; closed classes contain only recurrent states.

## Irreducible Markov chains
A chain is **irreducible** if all states communicate with each other - every state can be reached from every other state. A finite irreducible chain is positive recurrent and has a unique stationary distribution π solving π = πP with Σπ_i = 1.

## Long-run proportions
For an irreducible, aperiodic finite chain, the n-step probabilities converge to the **stationary distribution** π, independent of the initial state.
- π satisfies πP = π and Σπ_i = 1; π_j is the long-run fraction of time spent in state j.
- **Example:** for P = [[0.7, 0.3], [0.4, 0.6]], solve 0.7π₁ + 0.4π₂ = π₁ with π₁ + π₂ = 1 to get π = (0.5714, 0.4286).
- **Exam tip:** Solve the balance equations together with normalisation; do not just square P and read off a row.

## Quick self-check
1. What does the Markov property say? - The next state depends only on the current state, not on the past.
2. When is a state recurrent? - When the chain returns to it with probability 1 (equivalently, Σ p_ii^(n) diverges).
3. How do you find the stationary distribution? - Solve π = πP together with Σπ_i = 1.
