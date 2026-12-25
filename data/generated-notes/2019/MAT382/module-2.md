# Algebra And Number Theory (MAT382) - Module 2
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*
## Module overview
This module moves from one operation to two: rings, integral domains and fields. Ideals and quotient rings are the algebraic machinery behind modular arithmetic and finite fields, which are central to cryptography and coding theory.

## Rings and Integral Domains
**Definition.** A ring (R, +, ·) has an abelian group (R, +) and an associative multiplication distributive over addition.
- Commutative ring with unity: multiplication commutes and has identity 1.
- Integral domain: a commutative ring with unity and no zero divisors.
- A unit is an element with a multiplicative inverse; the units form a group.
Examples: Z is an integral domain; Z_6 is not, since 2·3 = 0.
**Exam tip:** "No zero divisors" is the key phrase distinguishing an integral domain from a general ring.

## Ideals and Quotient Rings
**Definition.** A nonempty I ⊆ R is an ideal if I is an additive subgroup and rI ⊆ I, Ir ⊆ I for all r.
- Principal ideal ⟨a⟩ = aR.
- R/I is a ring with (a + I) + (b + I) = (a + b) + I and (a + I)(b + I) = ab + I.
- Z/nZ ≅ Z_n.
Example: nZ is an ideal of Z, and Z/nZ is the ring of residues mod n.
**Exam tip:** In a quotient ring, arithmetic is done on representatives and then reduced.

## Polynomial Rings
**Definition.** R[x] is the ring of polynomials over R with the usual addition and multiplication.
- Division algorithm over a field: f = qg + r with deg r < deg g.
- A root a of f corresponds to the factor (x − a).
- Over a field, ideals of F[x] are principal.
Example: over Q, x^3 − 1 = (x − 1)(x^2 + x + 1).
**Exam tip:** Remainder on division by (x − a) is f(a) - the factor theorem.

## Fields and Field Extensions
**Definition.** A field F is a commutative ring with unity in which every nonzero element is a unit.
- Examples: Q, R, C, Z_p for prime p.
- Characteristic: least n with n·1 = 0; a field has characteristic 0 or a prime.
- Extension K/F: K is a field containing F; [K:F] = dimension of K over F.
- F[x]/⟨p(x)⟩ is a field when p is irreducible.
**Exam tip:** Z_n is a field iff n is prime - check for zero divisors otherwise.

## Finite Fields
- A finite field has q = p^n elements for a prime p.
- F_q* is cyclic of order q − 1.
- For each prime power q there is exactly one field with q elements, up to isomorphism, denoted GF(q).
- GF(p) ≅ Z_p.
Example: GF(4) = GF(2)[x]/⟨x^2 + x + 1⟩.
**Exam tip:** Finite fields power Reed-Solomon codes and elliptic-curve cryptography.

## Quick self-check
1. Give a zero divisor in Z_6. → 2, since 2·3 = 0.
2. When is F[x]/⟨p(x)⟩ a field? → When p(x) is irreducible over F.
3. How many elements does GF(8) have? → 2^3 = 8.
