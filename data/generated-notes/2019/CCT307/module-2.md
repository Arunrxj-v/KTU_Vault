# Applied Cryptography (CCT307) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers symmetric cryptography (DES, 3DES, AES at block level, RC4 and modes of operation) and asymmetric cryptography (public-key principles, RSA, Diffie–Hellman key exchange and elliptic curve cryptography).

## Symmetric Key Cryptography: Block Ciphers DES, 3DES, AES
- Symmetric ciphers use the same secret key for encryption and decryption; they are fast, but key distribution is difficult.
- DES: 64-bit block, 56-bit effective key, 16 Feistel rounds with initial/final permutations and S-boxes; insecure against modern brute force.
- 3DES: encrypt–decrypt–encrypt with two or three keys (112/168 bits); slow but backward compatible.
- AES: 128-bit block, 128/192/256-bit keys, a substitution-permutation network with SubBytes, ShiftRows, MixColumns and AddRoundKey; 10/12/14 rounds; the current standard.
- Block ciphers rely on confusion and diffusion; a good cipher shows the avalanche effect.

## Stream Ciphers: RC4
- Stream ciphers generate a keystream and XOR it with the plaintext: C = P ⊕ KS.
- RC4: the key-scheduling algorithm initializes a permutation S, and the PRGA emits keystream bytes.
- It is fast and simple, but biases (especially in the first bytes) led to its deprecation.
- Stream ciphers suit low-latency use; never reuse a keystream.

## Modes of Operation: ECB, CBC, CFB, OFB, CTR
- ECB: blocks encrypted independently; identical plaintext blocks give identical ciphertext, so it leaks patterns; avoid for data.
- CBC: C_i = E(P_i ⊕ C_{i−1}) with a random IV; needs padding and serial encryption.
- CFB: turns a block cipher into a stream cipher, C_i = P_i ⊕ E(C_{i−1}); no padding needed.
- OFB: keystream from repeatedly encrypting the IV; low error propagation.
- CTR: C_i = P_i ⊕ E(nonce || counter); parallelizable with random access, but the nonce/counter must never repeat.
- Authenticated modes such as GCM add integrity protection.

## Asymmetric Key Cryptography: Principles
- Public-key cryptography uses a public encryption key and a private decryption key; it solves key distribution and enables signatures.
- One-way functions and trapdoor functions underpin security.
- It is much slower than symmetric cryptography, so it is used for key exchange and signatures, with hybrid encryption for bulk data.

## RSA Algorithm
- Key generation: choose primes p, q; n = pq; φ(n) = (p−1)(q−1); choose e coprime to φ; compute d ≡ e⁻¹ mod φ; public key (e, n), private key (d, n).
- Encryption C = M^e mod n; decryption M = C^d mod n.
- Security rests on the difficulty of factoring n; use OAEP padding to avoid weaknesses of raw RSA.
- Tiny example: p = 3, q = 11 → n = 33, φ = 20, e = 3, d = 7; M = 4 → C = 4³ mod 33 = 31 → 31⁷ mod 33 = 4.

## Diffie–Hellman Key Exchange
- Public parameters: a large prime p and a generator g. Alice picks a and sends g^a; Bob picks b and sends g^b; both compute g^(ab) mod p as the shared secret.
- Secure against a passive eavesdropper if the discrete logarithm is hard.
- Vulnerable to man-in-the-middle attacks unless the exchange is authenticated.

## Elliptic Curve Cryptography
- ECC uses point addition on curves y² = x³ + ax + b over finite fields; security rests on the elliptic-curve discrete logarithm problem.
- Much smaller keys give equivalent security (e.g. 256-bit ECC vs 3072-bit RSA), which suits mobile and IoT devices.
- Used in ECDSA, ECDH and modern TLS.

## Quick self-check
1. Why is ECB unsafe for encrypting data? Equal plaintext blocks produce equal ciphertext blocks, leaking patterns.
2. What makes CBC encryption non-parallelizable? Each block's encryption depends on the previous ciphertext block.
3. Which RSA property does OAEP protect against? Chosen-ciphertext and related attacks on raw (textbook) RSA.
