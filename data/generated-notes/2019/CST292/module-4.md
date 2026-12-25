# Number Theory (CST292) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module applies number theory to cryptology: classical substitution ciphers (affine, Hill), exponentiation ciphers, the RSA public-key cryptosystem, and knapsack ciphers. It emphasizes the modular arithmetic behind encryption and decryption.

## Affine ciphers
- Encryption: C ≡ aP + b (mod 26) with a invertible modulo 26 (gcd(a, 26) = 1, e.g. a ∈ {1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25}).
- Decryption: P ≡ a^{-1}(C - b) (mod 26), where a^{-1} is found by the extended Euclidean algorithm.
- Example: a = 5, b = 8, P = 7 ("H") gives C = 43 ≡ 17 ("R").
- Keyspace is only 12·26 = 312, so it is easily broken by brute force; frequency analysis also defeats it.

## Hill ciphers
- The plaintext is grouped into blocks of n letters, treated as a vector mod 26, and multiplied by an n×n key matrix K: C = K·P (mod 26).
- Decryption uses P = K^{-1}·C, where K^{-1} exists iff det(K) is invertible modulo 26 (i.e. gcd(det K, 26) = 1).
- Example with K = [[3, 3], [2, 5]]: det = 9, 9^{-1} ≡ 3 (mod 26), so K^{-1} = 3·[[5, -3], [-2, 3]] mod 26.
- It hides single-letter frequencies but is linear, so known-plaintext attacks recover K.

## Exponentiation ciphers
- Encryption raises the message to a power modulo a prime or composite: C ≡ P^e (mod n), with decryption using an inverse exponent d such that e·d ≡ 1 (mod φ(n)).
- Security rests on the difficulty of discrete logarithms (or factoring, when n is composite).
- Requires careful choice of parameters; small exponents or shared moduli are vulnerable.

## RSA cryptosystem
- Key generation: choose large primes p ≠ q, n = pq, φ(n) = (p - 1)(q - 1); choose e with gcd(e, φ(n)) = 1; compute d ≡ e^{-1} (mod φ(n)).
- Public key (e, n), private key d. Encryption C ≡ M^e (mod n); decryption M ≡ C^d (mod n).
- Correctness: M^(ed) ≡ M (mod n) by Euler/Fermat applied to p and q separately, since ed ≡ 1 (mod φ(n)).
- Security relies on the hardness of factoring n; use padding (OAEP) against deterministic and small-message attacks, and never reuse n or share d.
- Tiny example: p = 5, q = 11, n = 55, φ = 40, e = 3, d = 27; M = 9 encrypts to 9³ mod 55 = 14, and 14^27 mod 55 = 9.

**Exam tip:** Show key generation, encryption and decryption steps with the actual modular arithmetic; examiners often award marks per verified step.

## Knapsack ciphers
- Based on the subset-sum (knapsack) problem: given weights a1, ..., an and target S, find a subset summing to S (NP-complete in general).
- Merkle-Hellman: use a superincreasing sequence (each term exceeds the sum of the previous ones) with a secret modulus m > total and multiplier w coprime to m; the public key is b_i ≡ w·a_i (mod m).
- Encrypt a binary message vector by summing the chosen b_i; decrypt by multiplying by w^{-1} mod m to recover the superincreasing instance and solving greedily.
- Security: the original Merkle-Hellman scheme was broken (Shamir, 1984) because the hidden structure can be recovered; knapsack ciphers are now of historical/educational value.

## Quick self-check
1. Why must det(K) be coprime to 26 in a Hill cipher? Only then does K have an inverse modulo 26.
2. In RSA, which value is public? (e, n); d is private.
3. Why avoid a superincreasing knapsack as the public key? Its structure is easy to exploit; the secret transformation must hide it, and Merkle-Hellman failed to do so securely.
