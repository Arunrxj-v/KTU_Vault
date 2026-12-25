# Foundations Of Security In Computing (CST332) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module treats prime numbers and their role in cryptography: prime-power factorization, special primes, Fermat's and Euler's theorems with applications, primality testing, and integer factorization methods.

## Prime Numbers and Prime-Power Factorization
A prime p > 1 has only the divisors 1 and p; composite numbers have more. The Fundamental Theorem of Arithmetic states every integer n > 1 has a unique factorization n = p₁^e₁ · p₂^e₂ · ... · pₖ^ek (up to order).
- Number of divisors: τ(n) = Π(eᵢ + 1).
- Sum of divisors: σ(n) = Π((pᵢ^(eᵢ+1) - 1)/(pᵢ - 1)).
- The number of primes is infinite (Euclid's proof by contradiction).

## Fermat and Mersenne Primes
- **Fermat primes** have the form Fₙ = 2^(2ⁿ) + 1: F₀ = 3, F₁ = 5, F₂ = 17, F₃ = 257, F₄ = 65537. F₅ = 4294967297 = 641 · 6700417 is composite, so not all are prime.
- **Mersenne primes** have the form Mₚ = 2ᵖ - 1, and require p prime. M₂ = 3, M₃ = 7, M₅ = 31, M₇ = 127; M₁₁ = 2047 = 23 · 89 is composite.
These forms matter because large primes are the raw material of public-key cryptography.

## Fermat's Theorem and Euler's Theorem
**Fermat's little theorem:** if p is prime and p ∤ a, then a^(p-1) ≡ 1 (mod p); more generally a^p ≡ a (mod p) for all a.
**Euler's theorem** generalises it: if gcd(a, n) = 1, then a^φ(n) ≡ 1 (mod n), where φ is Euler's totient.
**Euler's totient** φ(n) counts integers 1 ≤ k ≤ n with gcd(k, n) = 1: φ(p) = p - 1 for prime p, and φ(p^e) = p^e - p^(e-1); it is multiplicative for coprime factors.
Applications: reducing huge exponents modulo n (a^k mod n = a^(k mod φ(n)) when coprime), and primality tests based on the Fermat congruence.

## Primality Testing
- **Deterministic algorithms:** trial division up to √n; the AKS test (polynomial time, more theoretical than practical).
- **Probabilistic algorithms:** the Fermat test (reject n if a^(n-1) ≢ 1 mod n), the Miller-Rabin test, and the Solovay-Strassen test. Miller-Rabin is the practical standard: it declares a composite correctly with high probability, and a composite passes k rounds with probability at most 4^(-k).
**Exam tip:** The Fermat test fails for Carmichael numbers, which is why Miller-Rabin is preferred.

## Factorization: Fermat's Method
Write n = a² - b² = (a - b)(a + b). Start with a = ⌈√n⌉; if a² - n is a perfect square b², then n factors. Otherwise increase a. It is fast when the factors of n are close together, slow when they are far apart.

## Factorization: Pollard's p-1 Method
If a prime factor p of n has p - 1 with only small prime factors (smooth), then a^(M) ≡ 1 (mod p) for a suitable exponent M (e.g. LCM of 1..B), so gcd(a^M - 1, n) reveals p.
1. Choose a base a (e.g. 2) and a bound B.
2. Compute a ← a^k mod n for k = 1..B (or prime powers up to B).
3. Compute d = gcd(a - 1, n). If 1 < d < n, d is a factor.
**Exam tip:** Pollard p-1 succeeds only when p - 1 is B-smooth; if gcd equals n, reduce B and retry.

## Quick self-check
1. State Fermat's little theorem. - For prime p not dividing a: a^(p-1) ≡ 1 (mod p).
2. What is φ(10)? - 4 (the numbers 1, 3, 7, 9 are coprime to 10).
3. Why do Carmichael numbers defeat the Fermat test? - They satisfy a^(n-1) ≡ 1 (mod n) for all a coprime to n despite being composite.
