# Discrete Mathematics (PCCST205) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module develops the language of sets, functions and relations, which underpins every later topic. It covers set algebra and inclusion-exclusion, function types and cardinality (including Cantor's argument), and finishes with equivalence relations, partial orders and lattices.

## Sets, subsets and set operations
A set is an unordered collection of distinct objects; A ⊆ B means every element of A is in B.
- Operations: union A∪B, intersection A∩B, complement Ā, difference A-B, symmetric difference A⊕B.
- Identities: commutative, associative, distributive, De Morgan's laws - (A∪B)' = A'∩B', (A∩B)' = A'∪B'.
- Venn diagrams visualise membership and prove/disprove identities informally.
- Generalized union ∪_{i=1..n} A_i = {x | x ∈ A_i for some i}; generalized intersection requires x in every A_i.
**Exam tip:** Memorise De Morgan's laws and the distributive laws; they appear in almost every set-algebra question.

## The Principle of Inclusion-Exclusion
Counting elements of unions by correcting over-counting:
- Two sets: |A∪B| = |A| + |B| - |A∩B|.
- Three sets: |A∪B∪C| = Σ|A| - Σ|A∩B| + |A∩B∩C|.
- Generalized: |A₁∪...∪Aₙ| = Σ|A_i| - Σ|A_i∩A_j| + Σ|A_i∩A_j∩A_k| - ... + (-1)^(n+1)|A₁∩...∩Aₙ|.
- Application example: numbers ≤100 divisible by 2 or 3: 50 + 33 - 16 = 67.
**Exam tip:** Identify the sets and their intersections carefully; counting "at least one property" is the usual exam phrasing.

## Functions: injections, surjections, bijections
A function f: A→B assigns exactly one element of B to each element of A (A is the domain, B the codomain).
- Injective (one-to-one): f(a₁) = f(a₂) ⇒ a₁ = a₂.
- Surjective (onto): every b ∈ B has some preimage a.
- Bijective: both - it has an inverse f⁻¹.
- Composition: (f∘g)(x) = f(g(x)), defined when codomains/domains match; inverse of a composition reverses the order.
**Exam tip:** For finite sets, count functions, injections and surjections (n^m, P(n,m), Stirling-related) - formulas recur in exams.

## Cardinality and Cantor's diagonalization
Two sets have the same cardinality if a bijection exists between them.
- Countable sets: ℕ, ℤ, ℚ (shown by enumeration); uncountable: ℝ.
- Cantor's diagonal argument: assume a list of all reals in (0,1); construct a number differing from the n-th listed number in the n-th decimal digit; it is not in the list - contradiction.
- Consequence: |P(A)| > |A| for every set A.
**Exam tip:** Reproduce the diagonal argument clearly; it is a standard 5-mark proof.

## Relations and their properties
A relation R on A is a subset of A×A. Properties: reflexive (aRa), symmetric (aRb ⇒ bRa), antisymmetric (aRb and bRa ⇒ a = b), transitive (aRb and bRc ⇒ aRc).
- Composition: S∘R = {(a,c) | ∃b: aRb and bSc}.
- n-ary relations model databases; matrices represent relations: M_R[i][j] = 1 iff (a_i,a_j) ∈ R; Boolean matrix product mirrors composition.
- Equivalence relation = reflexive + symmetric + transitive; equivalence classes partition A (e.g., congruence mod m).
**Exam tip:** Test each property on a small relation - examiners often give a 4-element set and ask you to classify it.

## Partial orderings, Hasse diagrams and lattices
A partial order is reflexive, antisymmetric and transitive (e.g., ⊆, divisibility); a set with a partial order is a poset.
- Hasse diagram: nodes for elements, an edge upward if x < y with no intermediate element.
- Maximal/minimal elements (nothing above/below), greatest/least elements (above/below all).
- A lattice is a poset where every pair has a least upper bound (join) and greatest lower bound (meet).
**Exam tip:** Draw the Hasse diagram for a divisor set, then identify maximal/minimal and lattice status - worth several marks together.

## Quick self-check
1. **State De Morgan's law for sets.** (A∪B)' = A'∩B'.
2. **What does Cantor's diagonal argument prove?** That the real numbers are uncountable (no bijection with ℕ).
3. **What is an equivalence class?** [a] = {x ∈ A | xRa} for an equivalence relation R; the classes partition A.
