# Algorithm Analysis And Design (CST306) - Module 5

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module classifies problems by difficulty, introduces the P/NP framework and NP-completeness proofs, then surveys approximation and randomised algorithms as practical responses to intractability. The randomised quicksort analysis ties the module back to expected-case reasoning.

## Tractable and Intractable Problems

- **Tractable:** solvable by an algorithm whose running time is polynomial in the input size.
- **Intractable:** no polynomial algorithm is known (or one is believed impossible), so exponential-time methods are the only general option.
- **Decision problem:** a problem whose answer is yes or no; optimisation problems can often be recast this way.

## Complexity Classes: P, NP, NP-hard, NP-complete

- **P:** decision problems solvable in polynomial time by a deterministic Turing machine.
- **NP:** decision problems whose yes instances have a certificate verifiable in polynomial time (equivalently, solvable by a nondeterministic TM in polynomial time).
- **NP-hard:** every problem in NP reduces to it in polynomial time; it need not belong to NP.
- **NP-complete:** it belongs to NP and is NP-hard.

A reduction L1 ≤p L2 means: if L2 is easy, L1 is easy. To prove L NP-complete, show (i) L ∈ NP and (ii) a known NP-complete problem reduces to L.

**Exam tip:** P ⊆ NP; whether P = NP is an open problem.

## NP-Completeness of the Clique Problem

CLIQUE asks whether a graph G has a clique of size k.

- **From 3-CNF-SAT:** create one vertex per literal occurrence in each clause; join vertices in different clauses unless they are complementary literals. A clique of size equal to the number of clauses exists iff the formula is satisfiable.
- **From vertex cover:** G has a clique of size k iff its complement graph has a vertex cover of size n − k.
- Clique is in NP: a set of k vertices can be checked in polynomial time.

## NP-Completeness of the Vertex Cover Problem

VERTEX-COVER asks whether a graph has a set of at most k vertices covering every edge.

- Reduction from clique: G has a clique of size k iff the complement graph has a vertex cover of size n − k.
- Membership in NP is immediate by verifying that each edge has an endpoint in the candidate set.
- Vertex cover is also the basis of a classic 2-approximation.

## Approximation Algorithms: Bin Packing

Pack items of sizes s1 ... sn into the minimum number of bins of capacity 1. The decision version is NP-complete.

- **Next Fit:** at most 2·OPT bins.
- **First Fit:** place each item in the first bin that fits; at most about 1.7·OPT.
- **First Fit Decreasing (FFD):** sort decreasing, then first fit; at most 11/9·OPT + 6/9.
- Lower bound: total size / capacity.

**Exam tip:** the examinable point is the guarantee, not a proof that bin packing is NP-hard.

## Graph Coloring

Colour vertices so that adjacent vertices receive different colours; deciding whether k colours suffice is NP-complete.

- **Greedy colouring:** visit vertices in some order and assign the smallest colour not used by a neighbour; uses at most Δ + 1 colours, where Δ is the maximum degree.
- **Welsh–Powell:** order vertices by decreasing degree first, usually reducing the number of colours.
- Tiny example: an odd cycle C5 needs 3 colours; a clique of size k needs k.

## Randomized Algorithms

- **Monte Carlo:** always runs in polynomial time but may answer incorrectly with bounded probability (e.g. Miller–Rabin primality test).
- **Las Vegas:** always correct, but running time is a random variable (e.g. randomised quicksort).

**Exam tip:** classify an algorithm by whether the error or the time is the random part.

## Randomized Quicksort

Choose the pivot uniformly at random, partition around it, and recurse.

- Recurrence: T(n) = T(k) + T(n − k − 1) + Θ(n), for a random pivot rank k.
- Expected time is Θ(n log n); the worst case is Θ(n²), but its probability is vanishingly small.
- Analysis sketch: elements i < j are compared iff the first pivot chosen from {i, ..., j} is i or j, with probability 2/(j − i + 1). Summing over all pairs gives an expected O(n log n) comparisons.

## Quick self-check

1. What distinguishes NP-hard from NP-complete? NP-hard problems need not be in NP; NP-complete = NP-hard and in NP.
2. Which bin-packing heuristic gives the best bound? First Fit Decreasing, about 11/9·OPT.
3. Is randomised quicksort Monte Carlo or Las Vegas? Las Vegas: always correct, random running time.
