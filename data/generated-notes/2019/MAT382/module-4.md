# Algebra And Number Theory (MAT382) - Module 4
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*
## Module overview
This module studies multiplicative number theory: arithmetic functions, the order of an element, primitive roots and quadratic residues. These ideas explain the structure of the unit group Z_n* and appear in primality testing and cryptography.

## Arithmetic Functions
**Definition.** A function f: N → C is arithmetic; it is multiplicative if f(mn) = f(m)f(n) whenever gcd(m,n) = 1.
- φ(n): number of integers up to n coprime to n.
- τ(n): number of divisors; σ(n): sum of divisors.
- Möbius μ(n): 1 for squarefree n with an even number of primes, −1 with an odd number, 0 if not squarefree.
Formulas: φ(n) = n·Π(1 − 1/p), τ(n) = Π(e_i + 1), σ(n) = Π(p_i^(e_i+1) − 1)/(p_i − 1).
**Exam tip:** Compute these from the prime factorisation n = Π p_i^e_i.

## Order of an Element and Primitive Roots
**Definition.** ord_n(a) is the least k > 0 with a^k ≡ 1 (mod n).
- ord_n(a) divides φ(n).
- a is a primitive root mod n if ord_n(a) = φ(n), i.e. a generates Z_n*.
- Primitive roots exist for n = 1, 2, 4, p^k, 2p^k (p odd prime).
- The number of primitive roots mod n, when they exist, is φ(φ(n)).
Example: mod 7, 3 has order 6, so 3 is a primitive root.
**Exam tip:** To test g, check g^(φ(n)/q) ≠ 1 for each prime q | φ(n).

## Quadratic Residues and the Legendre Symbol
**Definition.** a is a quadratic residue mod p if x² ≡ a (mod p) has a solution.
- Legendre symbol (a/p) = 1 for a nonzero residue, −1 for a nonresidue, 0 if p | a.
- Euler's criterion: (a/p) ≡ a^((p−1)/2) (mod p).
- Exactly (p−1)/2 of the nonzero residues are quadratic residues.
Example: mod 7, squares are 1, 2, 4; so (3/7) = −1.
**Exam tip:** The symbol is multiplicative in the numerator.

## Quadratic Reciprocity and Applications
**Theorem.** For distinct odd primes p, q: (p/q)(q/p) = (−1)^((p−1)(q−1)/4).
- Supplementary laws: (−1/p) = (−1)^((p−1)/2) and (2/p) = (−1)^((p²−1)/8).
- Reciprocity speeds up deciding whether a is a square mod p.
Example: (5/13) = (13/5) = (3/5) = −1 since 3 is not a square mod 5.
**Exam tip:** Flip the symbol when both primes are ≡ 3 mod 4; otherwise keep the sign.

## Applications
- Primitive roots give complete residue systems for Diffie-Hellman.
- Quadratic residues appear in the Solovay-Strassen primality test.
- Arithmetic functions count keys and totients in RSA.
**Exam tip:** Link each definition to a cryptographic use for long-answer questions.

## Quick self-check
1. Compute φ(12). → 4 (1,5,7,11).
2. Is 3 a primitive root mod 7? → Yes, its order is 6 = φ(7).
3. How many quadratic residues mod 7 are nonzero? → 3 (1, 2, 4).
