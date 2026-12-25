# Applied Cryptography (CCT307) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers cryptographic hash functions, message authentication codes, digital signatures and cryptographic protocols for key management, PKI and SSL/TLS.

## Hash Function Requirements and Properties
- A hash function H maps arbitrary input to a fixed-size output h = H(M); it is one-way and deterministic.
- Security properties: preimage resistance, second-preimage resistance and collision resistance, plus the avalanche effect and efficiency.
- Uses: integrity checks, password storage (salted and slow), digital signatures, MACs and Merkle trees.
- The birthday bound means collisions can be found in about 2^(n/2) operations for an n-bit hash.

## SHA-256, SHA-3, MD5
- MD5: 128-bit Merkle–Damgård hash; collisions were demonstrated, so it is not secure for signatures.
- SHA-256 (SHA-2 family): 256-bit output built from a compression function over message blocks; widely used and currently secure.
- SHA-3: based on the Keccak sponge construction, a different design from SHA-2, with 224/256/384/512 variants; a conservative alternative.
- HMAC combines a hash with a secret key for message authentication.

## Message Authentication Codes: Structure, CMAC, GMAC
- A MAC provides integrity and authenticity: T = MAC_K(M); the receiver recomputes and compares.
- HMAC: H((K ⊕ opad) || H((K ⊕ ipad) || M)).
- CMAC: a block-cipher-based MAC (CBC-MAC with subkeys), secure for variable-length messages.
- GMAC: the MAC built on GCM's GHASH, fast in hardware and used with AES-GCM.
- A MAC is not a digital signature: it is symmetric and gives no non-repudiation.

## Digital Signatures: RSA, DSA, ECDSA
- A signature is created with the private key and verified with the public key; it provides authenticity, integrity and non-repudiation.
- RSA signature: s = H(M)^d mod n, verified by s^e ≡ H(M) mod n with proper padding (e.g. PSS).
- DSA: works in a prime-order group; (r, s) depend on an ephemeral k, which must be secret and unique.
- ECDSA: DSA over an elliptic-curve group, giving shorter keys; used in TLS and Bitcoin.
- Always sign the hash of the message, not the raw message.

## Key Management and Distribution, PKI, SSL/TLS
- Key management covers generation, distribution, storage, rotation, revocation and destruction.
- Symmetric key distribution uses a KDC or key transport/agreement protocols.
- PKI: a CA hierarchy with X.509 certificates, registration authorities, CRLs or OCSP and trust anchors.
- SSL/TLS: the handshake authenticates the server (optionally the client) and negotiates session keys; the record layer encrypts and authenticates data. TLS 1.3 uses ephemeral Diffie–Hellman and AEAD ciphers.

## Quick self-check
1. Which hash property does a digital signature depend on? Collision resistance (and second-preimage resistance).
2. What is the difference between a MAC and a signature? A MAC is symmetric and provides no non-repudiation; a signature is asymmetric and does.
3. Why must DSA's ephemeral k never repeat? Reusing k reveals the private key from two signatures.
