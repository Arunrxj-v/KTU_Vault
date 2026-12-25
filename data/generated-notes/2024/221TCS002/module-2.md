# Foundations Of Computer Science (221TCS002) - Module 2
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*
## Module overview
Counting, graph theory, recurrences and number theory - the discrete tools that underpin algorithm analysis and cryptography.
## Counting and combinatorics
- Sum and product rules.
- Permutations P(n, r) = n! / (n - r)! and combinations C(n, r) = n! / (r! (n - r)!).
- Binomial theorem; multinomial coefficients for repeated symbols.
- Inclusion-exclusion: |A union B| = |A| + |B| - |A intersection B|, extended to many sets.
- Stars and bars for distributing indistinguishable items into bins.
- Pigeonhole principle: if n items go into m < n bins, some bin has at least ceil(n/m).
## Graphs and trees
Represented by adjacency matrix (O(n^2) space) or adjacency list (O(n + e)). The handshake lemma says the sum of degrees equals twice the number of edges. A connected graph has an Euler circuit iff every vertex has even degree (Euler path: exactly 0 or 2 odd vertices); testing for a Hamiltonian cycle is NP-hard.
A tree is connected and acyclic with n - 1 edges. Spanning trees, BFS/DFS, minimum spanning trees (Kruskal, Prim) and shortest paths (Dijkstra for nonnegative weights, Bellman-Ford for general weights) are core algorithms. Bipartite graphs and matchings (Hall's theorem) model assignment problems.
**Exam tip:** Euler circuit has a simple degree test; Hamiltonian cycle does not. Distinguish the two carefully - it is a standard question.
## Recurrences and generating functions
Solve T(n) = a T(n/b) + f(n) with the Master Theorem by comparing f(n) with n^(log_b a): if f is polynomially smaller, T = Theta(n^(log_b a)); if comparable up to log factors, multiply by log n; if polynomially larger (and regular), T = Theta(f(n)).
Linear recurrences such as Fibonacci are solved with characteristic equations. Generating functions convert a sequence into a power series so that recurrences become algebraic equations; substitution and recursion trees give quick bounds.
## Number theory basics
Divisibility, greatest common divisor via Euclid's algorithm, primes and unique factorization, modular arithmetic, Fermat's little theorem and fast modular exponentiation. These underpin RSA cryptography, hashing and checksums.
## Quick self-check
1. How many subsets does a 5-element set have? - 2^5 = 32.
2. Informal Master Theorem? - Compare f(n) with n^(log_b a) and take the larger, with a log factor when they tie.
3. Why does Euclid's algorithm terminate? - The remainder strictly decreases each step until it becomes zero.
