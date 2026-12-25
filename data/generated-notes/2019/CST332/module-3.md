# Foundations Of Security In Computing (CST332) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module extends modular arithmetic to systems of congruences and prime moduli (including the Chinese Remainder Theorem, pseudoprimes and primitive roots), then introduces discrete logarithms and elliptic-curve arithmetic used in modern cryptographic protocols.

## Linear Congruence
A congruence ax ≡ b (mod m) is a linear equation in Zₘ. It is solvable iff d = gcd(a, m) divides b; then it has exactly d solutions modulo m. Reducing by d gives (a/d)x ≡ (b/d) (mod m/d), where a/d is invertible, so x ≡ (a/d)⁻¹(b/d) (mod m/d), and adding multiples of m/d yields all d solutions.
**Exam tip:** Worked examples usually ask both the condition and all solutions - give the d solutions, not just one.

## Simultaneous Linear Congruences and the Chinese Remainder Theorem
For the system x ≡ a₁ (mod m₁), ..., x ≡ aₖ (mod mₖ) with pairwise coprime moduli mᵢ, CRT guarantees a unique solution modulo M = Π mᵢ.
Construction: x = Σ aᵢ · Mᵢ · yᵢ mod M, where Mᵢ = M/mᵢ and yᵢ = Mᵢ⁻¹ mod mᵢ.
Without pairwise coprimality, a solution exists iff aᵢ ≡ aⱼ (mod gcd(mᵢ, mⱼ)) for all pairs. CRT underpins RSA decryption, secret sharing and mixed-radix computation.

## Congruence with a Prime Modulus
For prime p, Zₚ is a field, so every non-zero element is invertible: ax ≡ b (mod p) has the unique solution x ≡ b·a⁻¹ (mod p).
- **Power modulus:** exponents reduce modulo p - 1 by Fermat: a^k ≡ a^(k mod (p-1)) (mod p) for p ∤ a.
- **Arithmetic modulo p:** polynomial identities hold; a polynomial of degree d has at most d roots mod p.
- **Pseudoprimes and Carmichael numbers:** a composite n is a pseudoprime to base a if a^(n-1) ≡ 1 (mod n); a Carmichael number (e.g. 561 = 3·11·17) satisfies this for every a coprime to n.
- **Congruences modulo prime powers:** solve first mod p, then lift solutions to p², p³, ... (Hensel lifting).

## Primitive Roots and Discrete Logarithms
For prime p, a primitive root g generates Zₚ* cyclically: every non-zero element is g^k for some k, and the order of g is p - 1. Primitive roots exist for every prime p (and for moduli 2, 4, pᵏ, 2pᵏ).
The **discrete logarithm** log_g(a) is the exponent k with g^k ≡ a (mod p). Computing it is believed hard in general (no polynomial-time classical algorithm), which is the basis of Diffie-Hellman and ElGamal. Fermat reduces exponents mod p - 1; Baby-step giant-step computes a discrete log in O(√p).

## Elliptic Curve Arithmetic
An elliptic curve over a field is y² = x³ + ax + b (with 4a³ + 27b² ≠ 0), plus a point at infinity O that acts as the identity.
- **Prime curves:** coefficients and coordinates in GF(p) - e.g. secp256k1.
- **Binary curves:** coordinates in GF(2ⁿ) with equation y² + xy = x³ + ax² + b.
- **Addition of two points:** for P = (x₁, y₁), Q = (x₂, y₂) with P ≠ ±Q, the line through them meets the curve at a third point, reflected over the x-axis: λ = (y₂ - y₁)/(x₂ - x₁), x₃ = λ² - x₁ - x₂, y₃ = λ(x₁ - x₃) - y₁.
- **Doubling:** the tangent line is used, with λ = (3x₁² + a)/(2y₁).
- **Scalar multiplication:** kP = P + P + ... (k times), computed by double-and-add in O(log k) point operations.
**Exam tip:** Points form an abelian group under addition with O as identity and -P = (x, -y). Elliptic-curve discrete logs are even harder than classical ones, so smaller keys give equal security.

## Quick self-check
1. When does ax ≡ b (mod m) have solutions? - Exactly when gcd(a, m) divides b.
2. What does CRT guarantee for coprime moduli? - A unique solution modulo the product of the moduli.
3. Give the addition formula's slope for P + Q on y² = x³ + ax + b. - λ = (y₂ - y₁)/(x₂ - x₁).
