# Secure Communication (ECT434) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module is the mathematical foundation of modern cryptography: groups, rings and fields, modular arithmetic and the Euclidean algorithm, finite fields GF(p), and polynomial arithmetic.

## Groups, rings and fields
- **Group (G, ·):** closure, associativity, an identity and inverses. It is abelian when the operation commutes. A finite group has |G| elements.
- **Ring (R, +, ·):** an abelian group under addition with associative multiplication and distributivity; multiplicative inverses need not exist. Example: Z_n.
- **Field (F, +, ·):** a commutative ring in which every non-zero element has a multiplicative inverse. Examples: Q, R and Z_p for prime p.
- Finite fields GF(p^n) contain p^n elements; GF(p) is called a prime field.

**Exam tip:** Learn the hierarchy group → ring → field and give one example and one missing property at each step.

## Modular arithmetic and the Euclidean algorithm
- a ≡ b mod n when n divides (a − b); Z_n = {0, 1, ..., n − 1}.
- Addition and multiplication are reduced modulo n; a has an inverse modulo n exactly when gcd(a, n) = 1.
- **Euclidean algorithm:** gcd(a, b) = gcd(b, a mod b), repeated until the remainder is zero.
- **Extended Euclidean algorithm** also finds x, y with ax + by = gcd(a, b); when gcd = 1, x = a⁻¹ mod b.

## Finite fields GF(p)
- For prime p, Z_p is a field because every non-zero element is invertible.
- Fermat's little theorem: a^{p−1} ≡ 1 mod p for p ∤ a, so a^{p−2} is the inverse of a.
- All fields with p elements are isomorphic to Z_p.
- Example: in GF(7), 3·5 = 15 ≡ 1 mod 7, so 5 is the inverse of 3.

## Polynomial arithmetic
- Polynomials over a field can be added, subtracted (coefficients modulo p), multiplied, and divided to give a quotient and remainder.
- An irreducible polynomial plays the role of a prime modulus: GF(p^n) is the set of polynomials of degree < n over GF(p) with arithmetic modulo that polynomial.
- Example: AES uses GF(2^8) with the irreducible modulus x^8 + x^4 + x^3 + x + 1 (0x11B).
- The Euclidean algorithm extends to polynomials for computing gcd and inverses.

## Quick self-check
1. What extra property turns a ring into a field? - Every non-zero element has a multiplicative inverse.
2. When does a have an inverse modulo n? - When gcd(a, n) = 1.
3. How is GF(2^8) constructed? - Polynomials of degree < 8 over GF(2), modulo an irreducible degree-8 polynomial.
