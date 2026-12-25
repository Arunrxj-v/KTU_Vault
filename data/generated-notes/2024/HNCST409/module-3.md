# Advanced Mathematics For Computer Science (HNCST409) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Discrete mathematics studies finite and countable structures: logic, counting, recurrences and graphs. It is the mathematical foundation of algorithm analysis, databases and computer networks.

## Logic, Sets and Relations
Propositional logic builds statements from atomic propositions with connectives and, or, not and implies.
- The implication p implies q is equivalent to its contrapositive (not q implies not p) and to (not p or q).
- The power set of an n-element set has 2^n elements.
- A relation on a set is reflexive, symmetric and transitive in turn; an equivalence relation partitions the set into classes.
- A partial order is reflexive, antisymmetric and transitive and is drawn as a Hasse diagram.
**Exam tip:** To disprove a claim one counterexample suffices; proving the contrapositive is often easier than the original.

## Counting and Combinatorics
Counting arguments estimate algorithm costs, password spaces and probabilities.
- Product rule |A x B| = |A||B|; sum rule |A union B| = |A| + |B| for disjoint sets.
- Permutations P(n, r) = n! / (n - r)!; combinations C(n, r) = n! / (r! (n - r)!).
- Pigeonhole: if n items occupy m boxes with n > m, some box holds at least ceil(n/m) items.
- Inclusion-exclusion: |A union B union C| = sum of singles - sum of pairs + triple intersection.
- Binomial theorem: (x + y)^n = sum C(n, k) x^k y^(n-k).
**Example:** an 8-character password from 26 letters and 10 digits has 36^8, about 2.8 x 10^12 possibilities.
**Exam tip:** Phrases like at least one are almost always easiest by counting the complement.

## Recurrence Relations and Generating Functions
Recurrences define sequences through earlier terms and describe recursive algorithms.
- For a linear homogeneous recurrence a_n = c1 a_{n-1} + c2 a_{n-2}, solve r^2 = c1 r + c2 and combine the roots.
- Fibonacci satisfies F_n = F_{n-1} + F_{n-2} and grows as O(phi^n) with phi = (1 + sqrt 5) / 2.
- Generating functions G(x) = sum a_n x^n turn recurrence manipulation into algebra on series.
- Divide-and-conquer costs T(n) = a T(n/b) + f(n) are bounded using the master theorem.
**Example:** T(n) = 2 T(n/2) + n gives O(n log n), since f(n) = n matches the n^(log base 2 of 2) = n case.
**Exam tip:** Always include base cases and only quote the asymptotic class after solving exactly.

## Graph Theory
A graph G = (V, E) models pairwise relationships.
- The handshake lemma: the sum of degrees equals 2|E|.
- A tree on n vertices has exactly n - 1 edges and is connected with no cycles.
- A connected graph has an Euler circuit exactly when every vertex has even degree; Hamiltonian circuits are NP-hard to find.
- A graph is bipartite iff it has no odd cycle; a connected planar graph satisfies V - E + F = 2.
- BFS and Dijkstra find shortest paths; Kruskal and Prim build minimum spanning trees.
**Exam tip:** For degree-sum questions apply the handshake lemma first.

## Quick self-check
1. **How many edges does a tree on n vertices have?** Exactly n - 1.
2. **State the handshake lemma.** The sum of all vertex degrees equals twice the number of edges.
3. **When is a graph bipartite?** Exactly when it contains no odd cycle.
