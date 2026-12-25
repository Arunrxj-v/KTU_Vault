# Secure Communication (ECT434) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces the vocabulary of network security - attacks, services and mechanisms - and then the classical symmetric encryption techniques: the symmetric cipher model, substitution ciphers such as the Hill cipher and one-time pad, and transposition ciphers.

## OSI security architecture, attacks and services
- The OSI security architecture (ITU-T X.800) organises security around attacks, mechanisms and services.
- **Passive attacks:** release of message contents and traffic analysis. They are hard to detect, so encryption is the main defence.
- **Active attacks:** masquerade, replay, modification of messages and denial of service. They are detectable but not always preventable, so detection and recovery matter.
- **Security services:** authentication, access control, data confidentiality, data integrity, non-repudiation and availability.
- **Mechanisms** that implement them include encipherment, digital signatures, access control, data integrity, authentication exchange, traffic padding, routing control and notarisation.

**Exam tip:** Classify an attack as passive or active first - it decides whether prevention or detection is the appropriate response.

## Model for network security and the symmetric cipher model
- The general model: a sender applies a security-related transformation, using secret information such as a key, over an insecure channel watched by an opponent; the receiver applies the inverse transformation. A trusted third party may distribute keys.
- **Symmetric cipher model:** C = E(K, P) and P = D(K, C) use the same secret key. The algorithm must be strong even if known, and the key must be shared in advance.
- Cryptography designs ciphers; cryptanalysis breaks them; cryptology covers both.
- Cipher attacks: ciphertext-only, known-plaintext, chosen-plaintext and chosen-ciphertext.

## Substitution techniques - Hill cipher and one-time pad
- Substitution replaces symbols by other symbols.
- **Hill cipher:** a polygraphic cipher based on matrix multiplication modulo 26: C = K·P mod 26 and P = K⁻¹·C mod 26. The inverse exists only when det(K) is coprime to 26. Example: with K = [[6, 24], [1, 13]], "HI" maps to "ZC" after mod-26 multiplication.
- The Hill cipher is linear, so known plaintext-ciphertext pairs allow an attacker to solve for K.
- **One-time pad (Vernam):** C_i = P_i ⊕ K_i, with a truly random key as long as the message used only once. It has perfect secrecy (Shannon) if the key is random, as long as the message, and never reused. Key distribution is impractical.

**Exam tip:** The Hill cipher's weakness is linearity; the one-time pad's is key management - a reused pad leaks P_1 ⊕ P_2.

## Transposition techniques
- Transposition rearranges symbols without changing them.
- **Rail fence:** write the message along a zig-zag of rows and read row by row.
- **Columnar transposition:** write plaintext in rows under a keyword, permute the columns in keyword order, and read out column by column.
- **Double transposition** repeats the process with a second key for strength.
- Weakness: symbol frequencies are preserved, so anagramming with probable words breaks them.

## Quick self-check
1. Which attacks are passive? - Eavesdropping on message contents and traffic analysis.
2. Why is the one-time pad impractical? - The random key must be as long as the message and securely distributed for every use.
3. What is the security condition for the Hill cipher key matrix? - Its determinant must be coprime to the alphabet size.
