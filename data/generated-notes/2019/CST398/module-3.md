# Theory of Computability and Complexity (CST398) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module shifts from what is computable to what is computable efficiently. It defines time complexity and asymptotic notation, shows how to analyse algorithms and compare machine models, and introduces the two central classes P and NP with example problems and the notion of polynomial-time verification.

## Measuring time complexity
- Time complexity M(n) = the maximum number of steps taken by a machine on any input of length n (worst case).
- It is a function of input size, ignoring constant factors and lower-order terms that depend on the machine or encoding.
- Worst-case analysis is standard; average-case analysis needs a distribution over inputs.

## Asymptotic notations
- **Big-O:** f(n) = O(g(n)) if there exist c > 0 and n₀ such that f(n) ≤ c·g(n) for all n ≥ n₀ – an upper bound up to a constant.
- **Small-o:** f(n) = o(g(n)) if for every c > 0 there is n₀ with f(n) < c·g(n) for n ≥ n₀ (equivalently f/g → 0) – a strictly slower growth.
- Also used: Ω (lower bound), Θ (tight bound).
**Exam tip:** O is "≤ up to a constant", o is "< asymptotically". n = O(n²) and n = o(n²), but n² ≠ o(n²).

## Analysing algorithms
- Count the dominant operations as a function of input size, keeping the fastest-growing term.
- Examples: linear search O(n); binary search O(log n); merge sort O(n log n); checking all pairs O(n²); CYK parsing O(n³); matrix multiplication O(n³) naively.
- Recursive algorithms are analysed with recurrence relations (e.g. T(n) = 2T(n/2) + O(n) → O(n log n) by the master theorem).

## Complexity relationships among models
- Multi-tape TMs are polynomially equivalent to single-tape TMs (quadratic slowdown), and RAM models are polynomially related to TMs.
- Nondeterministic machines can be simulated deterministically by exploring the computation tree, at the cost of an exponential blow-up – this is exactly the P vs NP question.
- Because of polynomial equivalence, "P" and "NP" are robust, model-independent classes.

## Class P
- **P** = languages decidable by a deterministic TM in polynomial time.
- Examples: reachability, sorting, shortest paths (Dijkstra), maximum flow, context-free membership (CYK), primality testing (AKS).
- P captures problems considered efficiently solvable in theory.

## Class NP
- **NP** = languages decidable by a nondeterministic TM in polynomial time.
- Equivalent definition: L ∈ NP iff there is a polynomial-time verifier V and a certificate c of polynomial length such that x ∈ L ⇔ ∃c V(x, c) accepts.
- **Polynomial-time verification** is the intuitive face of NP: a solution can be checked quickly even if finding it is hard.
- Examples: SAT, 3-colouring, clique, vertex cover, Hamiltonian path, subset sum.
**Exam tip:** P ⊆ NP, since a deterministic decider is a special case of a verifier; whether P = NP is open.

## Quick self-check
1. What does f(n) = O(g(n)) mean? *f is bounded above by a constant times g for all large n.*
2. What is the certificate for SAT? *A satisfying assignment.*
3. Why are P and NP model-independent? *All reasonable machine models simulate each other with at most polynomial overhead.*
