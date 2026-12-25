# Discrete Mathematical Structures (MAT203) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module connects set theory to algebra. It reviews sets, relations and functions, studies equivalence relations and ordered structures (posets, lattices), and then classifies algebraic systems from semigroups up to fields.

## Sets, relations and functions
A relation R from A to B is a subset of A×B; a function is a relation where each a ∈ A appears exactly once.
- Properties of relations on a set: reflexive, symmetric, antisymmetric, transitive.
- Functions: injective (one-to-one), surjective (onto), bijective (both, hence invertible).
- Composition and inverse: (f∘g)⁻¹ = g⁻¹∘f⁻¹ for bijections.
**Exam tip:** Test properties on a small example relation - classify before naming.

## Equivalence relations
R is an equivalence relation if reflexive + symmetric + transitive.
- Equivalence class [a] = {x | xRa}; classes are disjoint and partition the set.
- Examples: congruence mod n; "same age"; equality of fractions.
- Quotient set A/R = set of all classes.
**Exam tip:** Show the three properties explicitly and list the classes for a mod-n example.

## Posets, lattices and Hasse diagrams
- A partial order is reflexive, antisymmetric and transitive; a poset is (P, ≤).
- Hasse diagram: omit self-loops and transitive edges, draw larger elements above.
- Maximal/minimal (no larger/smaller neighbours) differ from greatest/least (compare with all).
- A lattice: every pair has a least upper bound (join ∨) and greatest lower bound (meet ∧).
- Example: (P(A), ⊆) is a lattice with join = union, meet = intersection.
**Exam tip:** Draw the diagram for a divisor set and then read off elements - usually several marks bundled in one question.

## Complemented and distributive lattices
- A lattice is distributive if ∧ distributes over ∨ (and vice versa): a∧(b∨c) = (a∧b)∨(a∧c).
- A lattice is complemented if it has 0 and 1 and every element a has a complement b with a∨b = 1, a∧b = 0.
- Boolean algebra = distributive + complemented + bounded lattice; (P(A), ⊆) is the standard example.
- Non-example: the diamond lattice M₃ is complemented but not distributive.
**Exam tip:** Check distributivity by testing the identity on the Hasse diagram, or cite the forbidden sublattices M₃/N₅.

## Structured sets for binary operations
A binary operation *: S×S → S may be closed, associative, commutative, have an identity, and admit inverses.
- These properties classify structures: closure is the minimum requirement.
- Example: subtraction on integers is closed but neither associative nor commutative; addition is all three.
**Exam tip:** Build a property table for a given operation - this is the standard exam format.

## Semigroups, monoids, groups, rings, fields
- **Semigroup:** a set with a closed associative operation.
- **Monoid:** semigroup with identity (e.g., (ℕ₀,+), string concatenation).
- **Group:** monoid with inverses for every element (e.g., (ℤ,+), (ℤ_p*,×)).
- **Ring:** a set with two operations: an abelian group under addition and a monoid (with distributivity) under multiplication (e.g., ℤ, ℤ_n).
- **Field:** a commutative ring where every non-zero element has a multiplicative inverse (e.g., ℚ, ℝ, ℤ_p for prime p).
- Hierarchy: semigroup ⊃ monoid ⊃ group; ring and field add a second operation.
**Exam tip:** Memorise the inclusion diagram and one example per level - definitions alone rarely earn the full marks.

## Quick self-check
1. **Why is divisibility on ℕ⁺ a partial order?** It is reflexive, antisymmetric (a|b and b|a ⇒ a=b) and transitive.
2. **When is a lattice distributive?** When meet distributes over join (and vice versa) for all elements.
3. **Give a field example with finitely many elements.** ℤ_p with prime p under addition and multiplication mod p.
