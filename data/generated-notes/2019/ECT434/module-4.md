# Secure Communication (ECT434) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers public-key cryptography and key management: the principles and requirements of public-key cryptosystems, the number theory behind RSA (Fermat's theorem, Euler's totient and Euler's theorem), the RSA algorithm, distribution of public and secret keys, and message authentication codes and hash functions.

## Principles of public-key cryptosystems
- Each user has a public key PU and a private key PR. Encryption uses the public key and decryption the private key; signatures reverse the roles.
- Requirements: it must be computationally infeasible to derive PR from PU, and infeasible to recover the plaintext from ciphertext plus public key, while key generation, encryption and decryption are easy.
- Applications: encryption, digital signatures and key exchange.
- Security rests on trapdoor one-way functions: integer factorisation (RSA), discrete logarithms (Diffie-Hellman, ElGamal) and elliptic curves.

## Number theory - Fermat and Euler
- **Fermat's theorem:** if p is prime and p ∤ a, then a^{p−1} ≡ 1 mod p; also a^p ≡ a mod p.
- **Euler's totient φ(n):** the count of integers in [1, n] coprime to n. For prime p, φ(p) = p − 1; for n = pq with primes p and q, φ(n) = (p − 1)(q − 1).
- **Euler's theorem:** if gcd(a, n) = 1, then a^{φ(n)} ≡ 1 mod n.
- These results justify RSA decryption, where m^{ed} ≡ m mod n.

**Exam tip:** Show the RSA correctness proof in one line using Euler's theorem with ed ≡ 1 mod φ(n).

## RSA algorithm
- **Key generation:** choose primes p and q; n = pq; φ(n) = (p − 1)(q − 1); choose e with 1 < e < φ(n) and gcd(e, φ(n)) = 1; compute d = e⁻¹ mod φ(n). Public key (e, n), private key (d, n); p and q are discarded.
- **Encryption:** c = m^e mod n. **Decryption:** m = c^d mod n.
- Toy example: p = 17, q = 11 gives n = 187 and φ = 160; with e = 7, d = 23 (7·23 = 161 ≡ 1 mod 160). m = 88 encrypts to 88⁷ mod 187 = 11, and 11²³ mod 187 = 88.
- Security depends on the difficulty of factoring n. Practical systems use large moduli (2048 bits and more), padding such as OAEP, and never reuse a modulus.

## Key management and distribution
- **Public-key distribution:** a publicly available directory; a public-key authority; or public-key certificates, in which a trusted CA signs the identity together with the key (X.509) - this avoids a real-time authority.
- **Distribution of secret keys using public-key cryptography:** a session key is sent encrypted under the recipient's public key, or established by Diffie-Hellman.
- Key management also covers generation, lifetimes, revocation and certificate validation.

## Public-key encryption, MAC and hash functions
- **Public-key encryption** gives confidentiality but is slow; in practice it wraps a symmetric session key (hybrid encryption).
- **Message authentication code (MAC):** a short tag computed with a shared secret over the message, MAC = F(K, M), giving integrity and authentication (e.g. HMAC).
- **Hash function:** maps an arbitrary message to a fixed-size digest; it must be preimage resistant, second-preimage resistant and collision resistant. Hashes are used for integrity, digital signatures (sign the hash) and password storage.
- A hash plus a public-key signature gives authenticated integrity with non-repudiation; a MAC plus encryption gives authenticated encryption.

## Quick self-check
1. What hard problem underlies RSA? - Integer factorisation of the modulus n.
2. State Euler's theorem. - If gcd(a, n) = 1, then a^{φ(n)} ≡ 1 mod n.
3. How does a MAC differ from a hash? - A MAC uses a secret key, so it authenticates as well as detects changes.
