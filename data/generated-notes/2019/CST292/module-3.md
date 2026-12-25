# Number Theory (CST292) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module studies multiplicative functions - Euler's phi, the divisor functions tau and sigma - and the classical results around them (Euler's theorem, perfect numbers, Mersenne primes). It then develops the order of an integer and primitive roots, together with primality tests.

## Multiplicative functions
- f is **multiplicative** if f(mn) = f(m)f(n) whenever gcd(m, n) = 1; it is completely multiplicative if this holds for all m, n.
- **Euler's phi function:** φ(n) counts integers 1 ≤ k ≤ n with gcd(k, n) = 1. For p prime, φ(p) = p - 1; for p^k, φ(p^k) = p^k - p^(k-1); in general φ(n) = n·Π_{p|n}(1 - 1/p). Example: φ(12) = 12·(1/2)·(2/3) = 4.
- **Euler's theorem:** if gcd(a, n) = 1 then a^φ(n) ≡ 1 (mod n). It generalizes Fermat's little theorem (n = p prime). Proof idea: multiplication by a permutes the reduced residue system modulo n.
- **Tau and sigma:** τ(n) = number of positive divisors, σ(n) = sum of divisors. For n = Π p_i^{e_i}, τ(n) = Π(e_i + 1) and σ(n) = Π(p_i^{e_i+1} - 1)/(p_i - 1); both are multiplicative.
- **Perfect numbers:** n is perfect if σ(n) = 2n (equal to the sum of its proper divisors), e.g. 6 = 1 + 2 + 3 and 28. Euclid-Euler: even n is perfect iff n = 2^(p-1)(2^p - 1) with 2^p - 1 prime.
- **Mersenne primes:** M_p = 2^p - 1 is prime only if p is prime (the converse fails: 2^11 - 1 = 2047 = 23·89). They give the even perfect numbers; odd perfect numbers are unknown.

**Exam tip:** Factor n completely before computing φ, τ or σ; every formula is built from the prime-power values.

## Primitive roots and order
- The **order** of a modulo n (gcd(a, n) = 1) is the least k > 0 with a^k ≡ 1 (mod n); it divides φ(n) (Lagrange/Euler). ord_n(a) = k implies a^i ≡ a^j iff i ≡ j (mod k).
- a is a **primitive root** modulo n if ord_n(a) = φ(n); then its powers generate all reduced residues.
- **Primitive roots of primes:** for every prime p there is a primitive root, and there are exactly φ(φ(p)) = φ(p - 1) of them. Existence relies on the fact that x^k ≡ 1 has at most k roots mod p.
- **Composites with primitive roots:** n has a primitive root iff n ∈ {1, 2, 4, p^k, 2p^k} for an odd prime p and k ≥ 1; e.g. 9, 18, 25 have primitive roots while 8 and 12 do not.
- **Primality tests:** trial division, Fermat test (a^(n-1) ≡ 1 mod n, fooled by Carmichael numbers), Miller-Rabin (strong probable prime test, fast and error-bounded), and deterministic variants for bounded n.
- Discrete logarithms (finding x with g^x ≡ h) are hard for large primes - the basis of Diffie-Hellman.

## Quick self-check
1. Compute φ(36). 12, since 36 = 2²·3² and φ = 36·(1/2)·(2/3).
2. Is 28 perfect? Yes: 1 + 2 + 4 + 7 + 14 = 28.
3. Which primes give a Mersenne prime when p = 11? None: 2^11 - 1 = 2047 = 23·89.
