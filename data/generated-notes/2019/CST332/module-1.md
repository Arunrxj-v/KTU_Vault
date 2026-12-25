# Foundations Of Security In Computing (CST332) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the mathematical foundations of security: integer arithmetic (division, divisibility, GCD and its algorithms, Diophantine equations), modular arithmetic with its operations and properties, and algebraic structures (groups, rings, fields and finite fields GF(p) and GF(2ⁿ)).

## Integer Arithmetic: Division and Divisibility
For integers a and b (b > 0), integer division gives unique q (quotient) and r (remainder) with a = q·b + r, 0 ≤ r < b. We say b divides a (b | a) if a = k·b for some integer k.
- If a | b and a | c then a | (b + c) and a | (b - c).
- Transitivity: a | b and b | c imply a | c.
- Division algorithm is the basis of modular reduction and of all the algorithms that follow.

## Greatest Common Divisor and Euclid's Algorithm
gcd(a, b) is the largest positive integer dividing both. It is also the smallest positive integer expressible as a linear combination ax + by.
**Euclid's algorithm** uses gcd(a, b) = gcd(b, a mod b), with gcd(a, 0) = a:
```
gcd(a, b):
  while b ≠ 0:
    (a, b) ← (b, a mod b)
  return a
```
Complexity is O(log min(a, b)) steps.

## Extended Euclid's Algorithm
The extended version also returns x, y with ax + by = gcd(a, b) (Bézout's identity). It back-substitutes the quotients from Euclid's algorithm, or iteratively maintains coefficients:
```
(old_r, r) = (a, b); (old_s, s) = (1, 0); (old_t, t) = (0, 1)
while r ≠ 0: q = old_r div r
  (old_r, r) = (r, old_r - q·r)   ... similarly for s and t
```
**Exam tip:** The extended algorithm is the standard way to find a modular inverse: if gcd(a, m) = 1, then x satisfies ax ≡ 1 (mod m).

## Linear Diophantine Equations
ax + by = c has integer solutions iff gcd(a, b) | c. If (x₀, y₀) is one solution, all solutions are x = x₀ + (b/d)k, y = y₀ - (a/d)k for integer k, where d = gcd(a, b). Use the extended Euclid result and scale it by c/d.

## Modular Arithmetic: Operations and Properties
a ≡ b (mod n) iff n | (a - b). Equivalence classes modulo n are the residues 0..n-1.
- Addition, subtraction and multiplication are compatible with congruence: if a ≡ b and c ≡ d, then a+c ≡ b+d, ac ≡ bd (mod n).
- Properties: commutativity, associativity, distributivity; 0 is the additive identity, 1 the multiplicative identity.
- Division is not automatic: a·x ≡ a·y (mod n) implies x ≡ y only when gcd(a, n) = 1.
**Exam tip:** ax ≡ b (mod n) is solvable iff gcd(a, n) | b, and then it has gcd(a, n) solutions modulo n.

## Algebraic Structures
- **Group (G, ·):** a set with a binary operation that is closed, associative, has an identity, and every element has an inverse. Abelian if commutative.
- **Ring (R, +, ·):** an abelian group under addition, a monoid (or semigroup) under multiplication, with multiplication distributing over addition.
- **Field (F, +, ·):** a ring in which every non-zero element has a multiplicative inverse; equivalently both operations form abelian groups.
- **Finite fields:** a field with finitely many elements. GF(p) for prime p is the integers modulo p. GF(2ⁿ) is built from polynomials modulo an irreducible polynomial of degree n over GF(2) (e.g. AES uses GF(2⁸) with x⁸+x⁴+x³+x+1).
**Exam tip:** Zₙ is a field iff n is prime; Z₈ is a ring but not a field because 2 has no inverse mod 8. In GF(2ⁿ), addition is bitwise XOR and multiplication is polynomial multiplication modulo the irreducible polynomial.

## Quick self-check
1. Compute gcd(48, 18). - 6 (48 = 2·18 + 12, 18 = 1·12 + 6, 12 = 2·6).
2. When is ax ≡ b (mod n) solvable? - When gcd(a, n) divides b.
3. Why is Z₆ not a field? - 2 and 3 have no multiplicative inverses modulo 6 (6 is not prime).
