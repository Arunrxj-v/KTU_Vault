# Cryptographic Algorithms (CST393) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces public-key cryptography: the principles that make it possible, the RSA algorithm with a worked illustration and its attacks, ElGamal, the knapsack idea, Diffie-Hellman key exchange and elliptic-curve cryptosystems.

## Principles of Public Key Cryptosystems
Each user has a key pair: a public key `KU` for encryption/verification and a private key `KR` for decryption/signing. It relies on a **trapdoor one-way function** - easy to compute one way, hard to invert without the trapdoor (e.g. multiplication vs factoring, modular exponentiation vs discrete logarithm).
Two uses:
- **Confidentiality:** `C = E_{KU}(P)`, `P = D_{KR}(C)`.
- **Authentication/signature:** `S = E_{KR}(M)`, verified with `E_{KU}(S)`.
Requirements: cheap key generation and computation, infeasible decryption without the private key, and either key can be used for one of the two operations. Public keys are distributed openly; authenticity of the key itself must still be assured (PKI).

## RSA Algorithm
Key generation:
1. Choose large primes `p` and `q` (e.g. 2048+ bits total).
2. `n = p·q`, `φ(n) = (p-1)(q-1)`.
3. Choose `e` with `1 < e < φ(n)` and `gcd(e, φ(n)) = 1` (commonly `e = 65537`).
4. Compute `d = e^{-1} mod φ(n)`.
Public key `(e, n)`; private key `(d, n)`. Encryption `C = M^e mod n`; decryption `M = C^d mod n`, which works because `M^{ed} ≡ M (mod n)` by Euler's theorem (for `gcd(M,n)=1`; CRT handles the remaining cases).
Security rests on the difficulty of factoring `n`.

## RSA Illustration
Take `p = 3`, `q = 11` (toy values only): `n = 33`, `φ = 20`, choose `e = 3` (gcd(3,20)=1), then `d = 7` since `3·7 = 21 ≡ 1 mod 20`.
Encrypt `M = 4`: `C = 4³ mod 33 = 64 mod 33 = 31`.
Decrypt: `31⁷ mod 33 = 4`. The toy modulus is trivially factorable; real RSA uses hundreds of digits.
**Exam tip:** Show the key generation, encryption and decryption steps with small numbers - a standard 5-mark question.

## RSA Attacks
- **Factoring `n`:** the direct target; feasible only for poorly chosen or small keys. Shared primes between moduli can be detected with `gcd(n1,n2)`.
- **Small `e` and small message:** if `M^e < n`, the ciphertext is just an integer power; use padding (OAEP).
- **Common modulus / related-key and broadcast attacks:** same message under several coprime exponents with Hastad's attack.
- **Chosen-ciphertext and timing/side-channel attacks:** rely on implementation behaviour; countermeasures are OAEP, constant-time code and blinding.
- **Low private exponent (`d`)** attacks (Wiener) when `d` is small.
Defenses: large random primes, proper padding, key sizes of 2048 bits or more, and secure implementations.

## ElGamal Cryptographic System
Based on the discrete logarithm problem over a cyclic group with generator `g` and prime modulus `p`.
- Key generation: private `x`, public `y = g^x mod p`.
- Encryption of `M`: choose random `k`, `C1 = g^k mod p`, `C2 = M·y^k mod p`.
- Decryption: `M = C2 · (C1^x)^{-1} mod p`.
It is randomised (different ciphertexts for the same message), and the ciphertext is twice the message size. Security relies on the discrete log; reuse of `k` leaks `M`.

## Knapsack Algorithm
The Merkle-Hellman knapsack hides an easy superincreasing knapsack inside a modular multiplication. With a superincreasing sequence `(s_i)` where each term exceeds the sum of the previous ones, subsets are recovered greedily; a modulus `m` and multiplier `a` (with `gcd(a,m)=1`) transform it into a hard-looking general knapsack. It was the first public-key encryption scheme, but it was broken by lattice-based attacks (Shamir), so it is of historical interest only.

## Diffie-Hellman Key Exchange
Enables two parties to agree on a shared secret over an insecure channel.
1. Public: large prime `q`, generator `α`.
2. Alice picks `X_A`, sends `Y_A = α^{X_A} mod q`; Bob picks `X_B`, sends `Y_B = α^{X_B} mod q`.
3. Shared secret `K = Y_B^{X_A} = Y_A^{X_B} = α^{X_A X_B} mod q`.
Security relies on the discrete logarithm problem. It is unauthenticated by itself, so it is subject to man-in-the-middle attacks unless authenticated (certificates, signatures, or STS). Ephemeral DH provides forward secrecy. It is not an encryption scheme on its own.

## Elliptic Curve Cryptosystems (ECC)
An elliptic curve `y² = x³ + ax + b (mod p)` (with discriminant non-zero) forms a group under point addition with the point at infinity as identity. Scalar multiplication `Q = k·P` is easy; recovering `k` from `P` and `Q` is the elliptic-curve discrete logarithm problem, believed much harder than in the ordinary finite-field case. Therefore ECC offers equivalent security with much shorter keys (e.g. 256-bit ECC ≈ 3072-bit RSA), which saves bandwidth and power - ideal for mobile and IoT. Uses: ECDH key agreement, ECDSA signatures, and elliptic-curve variants of ElGamal.
**Exam tip:** Compare RSA, Diffie-Hellman and ECC by underlying hard problem and key size.

## Quick self-check
1. *What hard problem does RSA rely on?* - Integer factorization of the modulus `n = p·q`.
2. *Why must `k` in ElGamal encryption be random and never reused?* - Reusing `k` lets an attacker recover the message (and private key) from two ciphertexts.
3. *What is the advantage of ECC over RSA?* - Much shorter keys for equivalent security, hence less computation and bandwidth.
