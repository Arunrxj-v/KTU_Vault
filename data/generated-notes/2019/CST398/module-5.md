# Theory of Computability and Complexity (CST398) - Module 5

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module completes the NP-completeness programme with three concrete problems: CLIQUE, VERTEX-COVER and HAMILTONIAN-PATH. For each, the proof has the same shape: show the problem is in NP, then give a polynomial-time reduction from a known NP-complete problem and prove the reduction correct in both directions.

## Proof template for NP-completeness
To show problem B is NP-complete:
1. **Membership:** exhibit a polynomial-time verifier (a certificate and check).
2. **Hardness:** give a polynomial-time reduction A ≤p B from a known NP-complete A.
3. **Correctness:** prove x ∈ A ⇒ f(x) ∈ B and f(x) ∈ B ⇒ x ∈ A (equivalently x ∈ A ⇔ f(x) ∈ B).
4. **Polynomial time:** argue f is computable in polynomial time.
**Exam tip:** The two directions of correctness are where most marks are lost – state them explicitly.

## CLIQUE
Definition: CLIQUE = {⟨G, k⟩ : G contains a clique of size k}.
- **In NP:** a certificate is a set of k vertices; checking all pairs are adjacent takes O(k²) time.
- **Reduction from 3SAT:** for a 3SAT formula with clauses C₁…Cₖ, create one vertex per literal occurrence; connect two vertices when they are in different clauses and the literals are not complementary (not x and ¬x). A k-clique picks one compatible literal per clause, giving a satisfying assignment; conversely a satisfying assignment yields a k-clique.
- **Correctness:** φ satisfiable ⇔ G has a clique of size k.
- Construction has O(k) vertices per clause, polynomial in the formula size.

## VERTEX-COVER
Definition: VERTEX-COVER = {⟨G, k⟩ : G has a vertex cover of size k}.
- **In NP:** the certificate is the cover; checking that every edge is touched is polynomial.
- **Reduction from CLIQUE:** G has a clique of size k iff its complement graph Ḡ has a vertex cover of size |V| − k. Reason: C is a clique in G exactly when V \ C is a vertex cover in Ḡ (no non-edge of G lies entirely outside C).
- **Correctness:** both implications follow from the complement identity, and the construction is linear-time.

## HAMILTONIAN-PATH
Definition: HAMILTONIAN-PATH = {⟨G⟩ : G has a simple path visiting every vertex exactly once}.
- **In NP:** a certificate is the ordered vertex sequence; checking consecutive adjacency and distinctness is polynomial.
- **Reduction from VERTEX-COVER:** for a cover of size k, build the standard "gadget" graph with k selector paths and an edge gadget for each edge (u, v) that can only be traversed when u or v is selected. A Hamiltonian path corresponds to a cover and vice versa.
- **Correctness:** G has a cover of size k ⇔ the constructed G′ has a Hamiltonian path. The gadget structure forces each edge to be "covered" by the chosen selectors.
**Exam tip:** If a reduction from VERTEX-COVER feels heavy, a reduction from HAMILTONIAN-CYCLE or from 3SAT is also standard – state which source problem you use.

## Why these results matter
- They show that a large, diverse family of practical problems (scheduling, routing, verification, packing) are all equally hard.
- An efficient algorithm for any one of them would solve all of NP, which is why heuristics, approximation and parameterised algorithms are important in practice.

## Quick self-check
1. What is the certificate for CLIQUE? *A set of k pairwise adjacent vertices.*
2. How does the CLIQUE reduction to VERTEX-COVER work? *A clique of size k in G is a vertex cover of size |V| − k in the complement graph.*
3. Which two directions must be proved for a reduction to be correct? *x ∈ A ⇒ f(x) ∈ B and f(x) ∈ B ⇒ x ∈ A.*
