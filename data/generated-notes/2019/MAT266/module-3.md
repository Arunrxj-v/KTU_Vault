# Mathematical Foundations For Security Systems (MAT266) - Module 3
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*
## Module overview
This module applies the number theory of Module 1 to congruences and to classical and public-key ciphers. The Chinese Remainder Theorem, the Fermat-Euler results and RSA are the core exam items.

## Linear Congruences and Modular Inverses
**Definition.** A linear congruence ax ≡ b (mod n) is solved by finding x.
- It has a solution iff d = gcd(a,n) divides b; then there are d solutions modulo n.
- If d = 1, x ≡ a^(−1)b (mod n), with a^(−1) from extended Euclid.
Example: 3x ≡ 4 (mod 7), so x ≡ 3^(−1)·4 ≡ 5·4 ≡ 20 ≡ 6 (mod 7).
**Exam tip:** Always state the gcd condition before solving.

## Chinese Remainder Theorem (CRT)
**Theorem.** If n_1, ..., n_k are pairwise coprime, the system x ≡ a_i (mod n_i) has a unique solution modulo N = n_1···n_k.
Algorithm: x = Σ a_i N_i y_i mod N, where N_i = N/n_i and y_i = N_i^(−1) mod n_i.
Example: x ≡ 2 (mod 5), x ≡ 3 (mod 7): N = 35, N_1 = 7, y_1 = 3 (7·3 ≡ 1 mod 5), N_2 = 5, y_2 = 3 (5·3 ≡ 1 mod 7), so x = 2·7·3 + 3·5·3 = 42 + 45 = 87 ≡ 17 (mod 35).
**Past KTU question:** Using the Chinese Remainder Theorem solve x ≡ 2 (mod 5), x ≡ 3 (mod 7).
**Exam tip:** CRT also justifies speeding up RSA decryption by working modulo p and q separately.

## Fermat's and Euler's Theorems
- Fermat: if p is prime and p does not divide a, then a^(p−1) ≡ 1 (mod p).
- Euler: if gcd(a,n) = 1, then a^φ(n) ≡ 1 (mod n).
- Consequence: exponents can be reduced modulo φ(n) when gcd(a,n) = 1.
Example: 3^100 mod 7: φ(7) = 6 and 100 = 6·16 + 4, so 3^100 ≡ 3^4 = 81 ≡ 4.
**Exam tip:** Reduce the exponent modulo φ(n) before computing the power.

## RSA Public-Key Cryptosystem
Algorithm: choose primes p, q; n = pq; φ(n) = (p−1)(q−1); choose e with gcd(e,φ) = 1; d ≡ e^(−1) mod φ. Public key (e,n), private key d. Encrypt C = M^e mod n; decrypt M = C^d mod n.
- Correctness follows from Euler's theorem.
- Security rests on the difficulty of factoring n.
- CRT gives faster decryption.
**Exam tip:** Signing is "encrypt with d"; verification applies e.

## Diffie-Hellman and Discrete Logarithms
- Key exchange over (Z_p*, ×): A = g^a, B = g^b, shared key K = g^(ab).
- Security rests on the discrete logarithm problem: given g and g^a, find a.
- g should be a primitive root and p a safe prime.
**Exam tip:** Compare RSA (factorisation) with Diffie-Hellman (discrete log) in a small table.

## Quick self-check
1. Solve 5x ≡ 2 (mod 11). → x ≡ 2·9 = 18 ≡ 7 (mod 11), since 5^(−1) = 9.
2. Solve x ≡ 1 (mod 3), x ≡ 2 (mod 5). → x ≡ 7 (mod 15).
3. Why is e kept coprime to φ(n) in RSA? → So that e has an inverse d modulo φ(n).
