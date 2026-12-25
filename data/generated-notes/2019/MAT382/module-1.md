# Algebra And Number Theory (MAT382) - Module 1
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*
## Module overview
This module introduces groups, the most basic algebraic structure used in number theory and cryptography. It covers subgroups, cosets, normal subgroups, quotient groups and homomorphisms, with cyclic and permutation groups as running examples.

## Groups and Binary Operations
**Definition.** A group (G, *) is a nonempty set with a binary operation that is associative, has an identity e, and gives every element an inverse.
- Abelian group: a * b = b * a for all a, b.
- The order of g is the least n > 0 with g^n = e.
- Examples: (Z, +), (Q\{0}, ×), (Z_n, +), the units Z_n* under multiplication.
**Exam tip:** To test a candidate group, check closure first - associativity is usually inherited.

## Subgroups and Cosets
**Definition.** H ≤ G is a subgroup if H is nonempty, closed under the operation and closed under inverses.
- Subgroup test: e ∈ H, and a, b ∈ H imply ab^(−1) ∈ H.
- Left coset aH = {ah : h ∈ H}; cosets partition G.
- Lagrange's theorem: for finite G, |G| = [G:H]·|H|.
Example: in Z_12 under addition, H = {0,4,8} has order 3 and index 4.
**Exam tip:** Lagrange's theorem rules out many subgroups - a group of order 12 cannot have a subgroup of order 5.

## Normal Subgroups and Quotient Groups
**Definition.** H is normal in G (H ◁ G) if gHg^(−1) = H for every g.
- Every subgroup of an abelian group is normal.
- When H is normal, G/H = {gH} forms a group with (aH)(bH) = abH.
- The kernel of any homomorphism is normal.
**Exam tip:** In a nonabelian group, check normality with a conjugate test, not just index.

## Homomorphisms and the Isomorphism Theorems
**Definition.** φ: G → H is a homomorphism if φ(ab) = φ(a)φ(b).
- ker φ ◁ G and im φ ≤ H.
- First isomorphism theorem: G/ker φ ≅ im φ.
- φ is injective iff ker φ = {e}.
Example: φ: Z → Z_n, k ↦ k mod n, is onto with kernel nZ, so Z/nZ ≅ Z_n.
**Exam tip:** A homomorphism problem usually reduces to identifying kernel and image.

## Cyclic and Permutation Groups
- G is cyclic if G = ⟨g⟩; every cyclic group is abelian and is isomorphic to Z_n or Z.
- Subgroups of cyclic groups are cyclic; the number of generators is φ(n).
- The symmetric group S_n has n! elements; every permutation is a product of disjoint cycles.
- Cayley's theorem: every finite group embeds in some S_n.
**Exam tip:** Cycle decomposition gives the order of a permutation as the lcm of its cycle lengths.

## Quick self-check
1. State Lagrange's theorem. → |H| divides |G| for finite G.
2. Is every subgroup of an abelian group normal? → Yes.
3. What is the order of (1 2)(3 4 5) in S_5? → lcm(2,3) = 6.
