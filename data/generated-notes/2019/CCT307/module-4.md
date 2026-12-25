# Applied Cryptography (CCT307) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers security in electronic transactions and advanced cryptographic applications: e-commerce payment protocols, homomorphic encryption, zero-knowledge proofs, quantum cryptography, and cryptography in cloud computing and IoT.

## E-commerce Security Requirements
- Requirements: confidentiality of payment data, integrity of orders, authentication of buyer and merchant, non-repudiation, availability and privacy.
- Threats: phishing, card-not-present fraud, man-in-the-middle, replay, and injection attacks.
- Controls: TLS, tokenization, 3-D Secure, digital certificates and PCI DSS compliance.

## Payment Protocols: SET, 3-D Secure, Cryptographic Tokens
- SET (Secure Electronic Transaction): an early Visa/Mastercard protocol using dual signatures and certificates for cardholder, merchant and payment gateway; it was complex and largely abandoned.
- 3-D Secure: adds issuer authentication (redirect/OTP or in-app), shifting liability; it trades friction for security.
- Cryptographic tokens: replace card data with a token; network tokenization (EMVCo) and device tokens (Apple/Google Pay) reduce exposure.
- Contactless payments use dynamic cryptograms, so captured data is hard to replay.

## Homomorphic Encryption and Zero-Knowledge Proofs
- Homomorphic encryption allows computation on ciphertexts: E(a) ⊙ E(b) = E(a + b) or E(a · b); partially vs fully homomorphic; uses include privacy-preserving cloud computation.
- Zero-knowledge proof (ZKP): prove a statement true without revealing why; properties: completeness, soundness and zero-knowledge; examples: Schnorr proofs and zk-SNARKs; uses: privacy and blockchain scaling.

## Quantum Cryptography: Basics and Algorithms
- Quantum mechanics: superposition, measurement collapse and the no-cloning theorem.
- QKD (BB84): encode bits in non-orthogonal bases; eavesdropping disturbs the states and is detected; the resulting key can be used with a one-time pad.
- Shor's algorithm breaks RSA and ECC by factoring and solving discrete logs on a quantum computer; Grover's algorithm halves symmetric key security, so double the key sizes.
- Post-quantum cryptography (e.g. lattice-based schemes) is being standardized; "harvest now, decrypt later" is the immediate threat.

## Cloud Computing Security Challenges and Cryptographic Solutions
- Challenges: shared infrastructure, data remanence, key custody, insider risk, multi-tenancy, compliance and insecure APIs.
- Solutions: encryption at rest and in transit (TLS), key management services and HSMs, client-side encryption, envelope encryption, secure multiparty computation, access control, tokenization and integrity via AEAD and signatures.
- Trust model matters: provider-managed vs customer-managed keys (BYOK, HYOK).

## IoT Security Challenges and Cryptographic Solutions
- Challenges: constrained CPU, memory and battery; physical exposure; weak defaults; a huge attack surface; botnets such as Mirai; long lifetimes and patchability.
- Solutions: lightweight cryptography (e.g. ASCON), secure boot and attestation, device identity (certificates, physical unclonable functions), secure key storage, TLS/DTLS, over-the-air updates and network segmentation.
- Design principles: least privilege, defence in depth and updateability.

## Quick self-check
1. What does homomorphic encryption enable? Computation on encrypted data, producing an encrypted result.
2. What does 3-D Secure add to a card payment? Issuer-side authentication of the cardholder.
3. Why is Shor's algorithm a threat to RSA? It can factor large integers efficiently on a quantum computer.
