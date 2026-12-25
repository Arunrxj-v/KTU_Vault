# Cryptographic Algorithms (CST393) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Cryptography is useless without key management. This module covers distributing symmetric keys with symmetric and asymmetric encryption, distributing public keys, and the full key life cycle - generation, transfer, verification, update, storage, backup and compromise - ending with Public Key Infrastructure.

## Symmetric Key Distribution using Symmetric Encryption
If two parties already share a secret, a **Key Distribution Center (KDC)** can generate session keys:
1. A and B share master keys `K_A`, `K_B` with the KDC.
2. A requests a session key for B; the KDC creates `K_S` and sends `E_{K_A}(K_S, ID_B, N_1, ...)`.
3. B receives `E_{K_B}(K_S, ID_A, ...)`.
Variants include nonce/ challenge-response to prevent replay (Needham-Schroeder, Kerberos). This scales to `n` master keys for `n` users, but the KDC is a single point of trust and failure.

## Symmetric Key Distribution using Asymmetric Encryption
A hybrid scheme removes the shared-secret requirement:
1. A knows B's authentic public key.
2. A generates a random session key `K_S`, sends `E_{KU_B}(K_S)`.
3. Both use `K_S` with a fast symmetric cipher for bulk data.
This is how TLS works (with ephemeral DH often replacing RSA key transport). The remaining problem is authenticating the public key, solved by certificates or a trusted directory.

## Distribution of Public Keys
- **Public announcement:** the key is posted openly - vulnerable to forgery.
- **Publicly available directory:** dynamic registry, but still needs protection of entries.
- **Public-key authority:** requests to a trusted authority are answered with verified keys (classical, but a bottleneck).
- **Public-key certificates:** a certificate authority signs `(ID, public key, validity, ...)`. The certificate can be distributed without protection because it is signed; anyone who trusts the CA can verify it.

## Key Life Cycle
- **Generating keys:** use a cryptographically secure random number generator seeded by sufficient entropy; key length according to the algorithm and expected lifetime; derive keys with KDFs (HKDF, PBKDF2, Argon2) from passwords.
- **Transferring keys:** never in plaintext; use TLS, key wrap (`AES-KW`, RSA-OAEP), or physical channels (smart cards, HSM).
- **Verifying keys:** check fingerprints, certificate chains, signatures and trust settings.
- **Updating keys:** rotation limits exposure; rekey before the cryptoperiod ends (e.g. session keys per connection, data keys annually).
- **Storing keys:** HSMs, secure enclaves, OS keychains, encrypted at rest; never hard-code in source or repositories.
- **Backup keys:** escrow or M-of-N shares (Shamir secret sharing) so data is recoverable after loss; backups must be as protected as the keys themselves.
- **Compromised keys:** detect (alerts, revocation requests), revoke immediately, re-issue, re-encrypt affected data, and inspect for damage. Keep a compromise-response plan.

## Public Key Infrastructure (PKI)
PKI is the set of policies, roles, hardware and procedures for managing certificates.
Components:
- **CA (Certificate Authority):** issues and signs certificates (root and intermediate CAs).
- **RA (Registration Authority):** verifies identity before issuance.
- **Certificate repository/directory** and **CRL/OCSP** services for status.
- **Certificate policy (CP)** and **certification practice statement (CPS)**.
- **End entities:** servers, clients, code publishers.
Trust models: hierarchical (a root CA), cross-certification, mesh/web-of-trust (PGP). Certificate life cycle: request -> identity proof -> issue -> use -> renew -> revoke. The weakest point is often the CA or the endpoint, not the cryptography - a compromised CA can issue false certificates.
**Exam tip:** Draw the PKI entity diagram and explain certificate generation and validation step by step.

## Practical Notes
- Use distinct keys per purpose (signing vs encryption) and per application.
- Prefer forward secrecy (ephemeral key exchange) so a long-term key compromise does not decrypt recorded sessions.
- Rotate and revoke; monitor certificate expiry.
- Password-based keys need slow, memory-hard KDFs and salting.

## Quick self-check
1. *What role does a KDC play?* - It generates and distributes session keys to parties that each share a master key with the center.
2. *Why can a public-key certificate be distributed openly?* - Because it is signed by a CA; tampering is detectable when the signature is verified.
3. *What should be done first when a private key is suspected compromised?* - Revoke the corresponding certificate/key immediately, then replace and assess what was protected by it.
