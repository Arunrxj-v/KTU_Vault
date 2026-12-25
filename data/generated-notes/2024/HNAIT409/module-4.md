# Mathematics For Intelligent Computing Systems (HNAIT409) - Module 4
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Intelligent computing also rests on discrete structures and on measuring information. This module reviews logic, sets, relations, combinatorics and graphs, then introduces entropy and divergence - the quantities behind decision trees, coding and loss functions.

## Logic and sets
Propositional logic combines statements with `¬, ∧, ∨, →`. A tautology is true for every assignment; De Morgan's laws:

`¬(p ∧ q) = ¬p ∨ ¬q`
`¬(p ∨ q) = ¬p ∧ ¬q`

Sets support union, intersection, complement and difference. `A ⊆ B` means every element of `A` is in `B`; the power set of an `n`-element set has `2^n` elements.

**Exam tip:** Truth tables settle logic equalities quickly - use them when a formula is in doubt.

## Relations and functions
A relation on a set can be reflexive, symmetric, antisymmetric and transitive. An equivalence relation (reflexive + symmetric + transitive) partitions the set into classes; a partial order adds antisymmetry.

A function is injective (one-to-one), surjective (onto) or bijective (both). Cardinality arguments use injection, surjection and bijection between finite sets.

**Exam tip:** "Equivalence relation partitions the set" is a standard proof-style question.

## Combinatorics
Counting tools:
- Product rule: `m * n` sequences.
- Permutations: `n! / (n - r)!`
- Combinations: `C(n, r) = n! / (r! (n - r)!)`
- Binomial theorem: `(x + y)^n = Σ C(n, k) x^k y^{n-k}`

Tiny example: the number of 5-card hands from a deck is `C(52, 5) = 2,598,960`.

**Exam tip:** Ask "does order matter?" - it decides permutations versus combinations.

## Graphs and trees
A graph `G = (V, E)` has vertices and edges. Key notions:

- Degree, path, cycle, connectivity.
- Tree: connected acyclic graph with `|E| = |V| - 1`.
- Bipartite graph: vertices split into two sets with edges only across.
- Euler circuit: uses every edge once - exists iff every vertex has even degree and the graph is connected.

Traversal algorithms: BFS (queue, shortest unweighted paths), DFS (stack, connectivity, cycles).

**Exam tip:** Euler (edges) vs Hamiltonian (vertices) is a classic confusion - remember which element must be visited exactly once.

## Information theory
For a discrete random variable with probabilities `p_i`, entropy measures uncertainty:

`H(X) = -Σ p_i log_2 p_i` (bits)

Properties: `H = 0` for a certain outcome, maximal for a uniform distribution (`H = log_2 n`).

Joint entropy, conditional entropy and mutual information quantify dependence. Cross-entropy `H(p, q) = -Σ p_i log q_i` and KL divergence `D_KL(p || q) = Σ p_i log(p_i / q_i)` measure how far a model `q` is from the truth `p`. KL divergence is nonnegative and asymmetric.

**Exam tip:** Cross-entropy loss in classifiers is exactly this quantity - `D_KL = H(p, q) - H(p)`, so minimising cross-entropy minimises KL divergence.

## Quick self-check
1. How many elements does the power set of a 4-element set have? `2^4 = 16`.
2. When does an Euler circuit exist? In a connected graph where every vertex has even degree.
3. When is entropy maximum for `n` outcomes? For the uniform distribution, with value `log_2 n`.
