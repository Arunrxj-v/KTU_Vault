# Cryptographic Algorithms (CST393) - Module 5

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers message authentication: what it must guarantee, the functions used (encryption, MAC, hash), the properties and security of hash functions and MACs, the specific algorithms MD5, SHA-512, HMAC and CMAC, and X.509 authentication services.

## Authentication Requirements
Authentication establishes that a message is genuine - it came from the claimed source, was not altered, and is not a replay. Requirements:
- Data origin authentication (peer entity authentication).
- Message integrity against modification, insertion, deletion and replay.
- Non-repudiation for some applications (requires digital signatures).
Threats: masquerade, content modification, sequence modification, timing modification and repudiation.

## Authentication Functions
Three families:
1. **Message encryption:** the ciphertext itself authenticates if only a key holder could have produced it (symmetric gives limited assurance; public-key signatures give non-repudiation).
2. **Message Authentication Code (MAC):** a keyed short tag `MAC = F(K, M)` appended to the message; both parties share `K`.
3. **Hash function:** a public unkeyed digest `h(M)`; authentication requires the digest itself to be protected (encrypted or signed), or combined with a key.

## Message Authentication Codes (MAC)
A MAC is a function of the message and a secret key producing a fixed-length tag, e.g. HMAC or CMAC. Properties: fast, usable with variable-length messages, and it verifies both integrity and origin for key holders. It does not provide non-repudiation (both parties know the key). Security goal: existential unforgeability under chosen-message attack - an attacker with tags for chosen messages cannot forge a tag for a new message. A MAC must resist collision-style forgery of about `2^{-t}` for a `t`-bit tag.

## Hash Functions
`h: {0,1}* -> {0,1}^n` maps arbitrary input to a fixed digest. Required properties:
- **Preimage resistance:** given `y`, hard to find `x` with `h(x)=y` (~`2^n`).
- **Second preimage resistance:** given `x`, hard to find `x' ≠ x` with `h(x')=h(x)` (~`2^n`).
- **Collision resistance:** hard to find any pair `x ≠ x'` with equal hash (~`2^{n/2}` by the birthday paradox).
- **Avalanche:** small input changes flip about half the output bits.
Hash functions are used for integrity checks, digital signatures (sign the digest), password storage (with salt and slow KDFs), and MACs (HMAC).
**Exam tip:** Explain the three properties and the birthday bound `2^{n/2}` for collisions.

## Security of Hash Functions and MAC
Security is assessed against brute force (preimage `2^n`, collision `2^{n/2}`) and cryptanalysis (structural weaknesses). MD5 and SHA-1 are broken for collisions (MD5 practically, SHA-1 with chosen prefix); SHA-256/512 remain secure. MAC security depends on key size and the PRF security of the construction; HMAC's security proof is strongest when the compression function is a PRF. Truncating tags reduces assurance, and verifying tags must be constant-time to avoid timing leaks.

## MD5
MD5 produces a 128-bit digest, padding the message to a multiple of 512 bits. It processes 512-bit blocks with a 128-bit state (four 32-bit words A, B, C, D) through 64 operations - four rounds of 16 - using non-linear functions F, G, H, I, modular addition and left rotations. Its design was comfortable but collisions were found (Wang et al., 2004) and are now trivial to generate; it is unsuitable for security.

## Secure Hash Algorithm - SHA-512
SHA-512 belongs to the SHA-2 family. It hashes a padded message (< 2^128 bits) to 512 bits using a Merkle-Damgard construction with 1024-bit blocks and 80 rounds. The state is eight 64-bit words; each round uses constants `K_t` and the message schedule `W_t`:
`T1 = h + Σ1(e) + Ch(e,f,g) + K_t + W_t`, `T2 = Σ0(a) + Maj(a,b,c)`,
then the state is shifted. The compression function is considered secure; SHA-512 is fast on 64-bit machines and used in TLS, signatures and integrity checks.

## HMAC
HMAC is a keyed hash construction that works with any hash:
`HMAC(K, M) = H((K' ⊕ opad) || H((K' ⊕ ipad) || M))`,
where `K'` is the key padded/hashed to the block size, `ipad = 0x36` repeated, `opad = 0x5c` repeated. It is secure if the compression function is a PRF, resists length-extension attacks (unlike plain `H(K||M)`), and is standardised in FIPS 198. It is widely used in TLS, JWT and API signatures.

## CMAC
CMAC (cipher-based MAC, NIST SP 800-38B) uses a block cipher (AES) in CBC mode:
`MAC = E_K(M_n ⊕ K1 or K2)` where the last block is XORed with a subkey derived from `E_K(0)` doubled in GF(2^128) (`K1`), or `K2` (doubled again) if the last block is padded. It handles messages of arbitrary length and is provably secure if the block cipher is a PRF. It is efficient in hardware where AES is.

## X.509 Authentication Services
X.509 is the ITU-T standard for public-key certificates and directory-based authentication. A certificate binds an identity (distinguished name) to a public key and contains: version, serial number, signature algorithm, issuer, validity period, subject, subject public key info, extensions (key usage, SAN, constraints) and the CA's signature.
Authentication has been done by signed timestamp/nonce exchanges using certificates in a directory (strong authentication with public key certificates), and X.509 certificates underpin TLS, S/MIME and code signing. Revocation uses CRLs or OCSP; validation builds a chain from the leaf to a trusted root and checks signatures, dates, names, usages and revocation.

## Quick self-check
1. *Why is `H(K||M)` weaker than HMAC?* - It is vulnerable to length-extension attacks; HMAC's nested construction avoids this.
2. *What is the birthday bound on collisions for a 256-bit hash?* - About `2^128` evaluations.
3. *Does a MAC provide non-repudiation?* - No, because both parties share the key; only a digital signature does.
