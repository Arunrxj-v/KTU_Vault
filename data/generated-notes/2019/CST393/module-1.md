# Cryptographic Algorithms (CST393) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces security: why it is needed, the principles that guide it, the attack models, and the OSI security architecture. It then covers classical ciphers (substitution and transposition), the stream/block distinction, symmetric versus public-key cryptography, and how communication channels are protected in practice.

## Need for Security
Computer communication faces adversaries who can eavesdrop, modify, replay or block traffic. Security is needed to protect confidentiality (secrecy of data), integrity (data is unchanged and authentic), availability (services remain usable), and accountability (who did what). Legal requirements (privacy, financial, health) and trust in commerce add to the technical need.

## Security Approaches and Principles
Security can be built into design ("security by design"), added through policies and procedures, and enforced with cryptography, access control and monitoring. The classic CIA triad plus supporting properties:
- **Confidentiality:** only authorized parties can read.
- **Integrity:** only authorized parties can modify.
- **Availability:** authorized parties can access when needed.
- **Authentication:** verify identity; **authorization:** grant permissions.
- **Non-repudiation:** prevent denial of an action (digital signatures).
- **Accountability and auditability.**
Defense in depth, least privilege, fail-safe defaults, separation of duties, minimisation of secrets, and open design (Kerckhoffs's principle: security should rest on the key, not on the algorithm's secrecy) are enduring principles.

## Types of Attacks
- **Passive:** eavesdropping/interception, traffic analysis - hard to detect, so prevention (encryption) is the main defense.
- **Active:** modification, fabrication, replay, masquerade, denial of service, interruption - detectable but require authentication and integrity mechanisms.
Attacks can also be classified by target: ciphertext-only, known-plaintext, chosen-plaintext, chosen-ciphertext; and by adversary capability (e.g. brute force, cryptanalysis, social engineering, side-channel).

## OSI Security Architecture
ITU-T X.800 organizes security into:
- **Security attacks:** actions compromising information (the types above).
- **Security mechanisms:** encryption, digital signature, access control, data integrity, authentication exchange, traffic padding, routing control, notarization; plus pervasive mechanisms such as trusted functionality, event detection, audit trail and recovery.
- **Security services:** authentication (peer entity, data origin), access control, data confidentiality, data integrity, non-repudiation, and availability.
The architecture separates *what* is required (services) from *how* it is achieved (mechanisms) and *what opposes it* (attacks).

## Classical Encryption Techniques
### Substitution
Each symbol is replaced by another while order is preserved.
- **Caesar cipher:** `C = (P + 3) mod 26`.
- **Monoalphabetic:** arbitrary permutation of the alphabet; broken by frequency analysis.
- **Playfair:** digraph substitution using a 5x5 key matrix; encrypts pairs with row/column rules.
- **Vigenere:** polyalphabetic, `C_i = (P_i + K_i) mod 26`; resists simple frequency analysis but is broken by Kasiski examination.
- **Hill cipher:** linear algebra over Z_26, `C = KP mod 26`; vulnerable to known-plaintext attacks.
- **One-time pad:** `C = P ⊕ K` with a truly random key as long as the message, used once - information-theoretically secure, but key distribution is impractical.
### Transposition
Symbols keep their identity but change position: rail fence and columnar transposition (write in rows under a key, read in key order). Often combined with substitution for strength.

## Stream Cipher and Block Cipher
- **Stream cipher:** encrypts one symbol/bit at a time with a key stream, `C_i = P_i ⊕ K_i`; stateful, low latency, no padding, suitable for real-time streams. Must never reuse a key stream (nonce).
- **Block cipher:** processes fixed-size blocks (64/128 bits) with a keyed permutation; modes of operation extend it to arbitrary messages. Slower than stream ciphers for bit streams but easier to build with strong diffusion.

## Public Key vs Symmetric Key Cryptosystems
| | Symmetric | Public-key |
|---|---|---|
| Keys | one shared secret | key pair (public, private) |
| Speed | fast | slow |
| Scalability | `n(n-1)/2` keys | `2n` keys |
| Uses | bulk encryption | key exchange, signatures |
Public-key systems solve key distribution but are often combined with symmetric encryption in hybrid schemes.

## Encrypting Communication Channels
- **TLS/HTTPS:** handshake authenticates the server (certificate), agrees a session key (ephemeral Diffie-Hellman), then encrypts with symmetric ciphers (AES-GCM, ChaCha20).
- **SSH:** host and user authentication, then a symmetric channel.
- **IPsec/VPN:** encrypts at the network layer (ESP, IKE for keys).
- **Wireless:** Wi-Fi WPA2/WPA3 use four-way handshakes and AES-CCMP/SAE.
The pattern is always: asymmetric or pre-shared secrets establish keys, then fast symmetric ciphers protect the data, with MAC/AEAD for integrity.
**Exam tip:** Draw the hybrid model (public-key exchange + symmetric data encryption) and explain why both are needed.

## Quick self-check
1. *Difference between passive and active attacks?* - Passive attacks only observe traffic; active attacks modify, inject or disrupt it.
2. *Why is the one-time pad perfectly secure but rarely used?* - It is information-theoretically secure if the key is truly random, as long as the message and used once, but secure key distribution and storage are impractical.
3. *What are the three axes of the OSI security architecture?* - Security attacks, security mechanisms and security services.
