# Applied Cryptography (CCT307) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces cryptography, its terminology and attack models, then covers classical substitution and transposition ciphers, steganography versus digital watermarking, and the number theory needed later: primes, modular arithmetic, GCD, Fermat's and Euler's theorems and the Chinese Remainder Theorem.

## Introduction to Cryptography
- Cryptography is the science of secure communication in the presence of adversaries; its history runs from the Caesar cipher to public-key and post-quantum cryptography.
- Security goals: confidentiality, integrity, authentication and non-repudiation.
- Applications: HTTPS/TLS, secure messaging, banking, digital signatures, blockchain and IoT.
- Key terms: plaintext, ciphertext, encryption, decryption, key, cipher, cryptanalysis and protocol.
- Kerckhoffs's principle: security should depend on the key, not on the secrecy of the algorithm.
- Types of attacks: ciphertext-only, known-plaintext, chosen-plaintext and chosen-ciphertext; passive vs active; brute force, cryptanalysis, side-channel and social engineering.

## Classical Substitution Ciphers
- Substitution replaces symbols according to a key.
- Caesar cipher: C = (P + k) mod 26; broken by trying 26 shifts or by frequency analysis.
- Monoalphabetic cipher: an arbitrary permutation of the alphabet; broken by frequency analysis (E, T, A, ...) and pattern words.
- Playfair: digraph substitution using a 5×5 key square; pairs are encrypted by rectangle, row or column rules; stronger than monoalphabetic but still breakable.
- Hill cipher: C = K·P mod 26 using matrix multiplication; vulnerable to known-plaintext attacks because it is linear.
- Polybius square: a 5×5 grid giving letter coordinates; the basis of fractionating ciphers.
- Example: Caesar with k = 3 turns "CAT" into "FDW".

## Transposition Ciphers
- Transposition permutes the plaintext letters without substituting them.
- Rail fence: write the text zig-zag over k rails and read row by row; k is the key.
- Columnar transposition: write rows under a keyword and read columns in keyword order; broken by anagramming.
- Combining substitution and transposition gives stronger classical ciphers.

## Steganography and Digital Watermarking
- Steganography hides the existence of a message inside a cover medium (image, audio, text, video).
- Types: text, image, audio, video and network steganography; common techniques include LSB insertion and spread spectrum.
- Steganography vs watermarking: steganography aims at covert communication; watermarking embeds a mark related to the cover for ownership or authentication.
- Types of watermarking: visible/invisible, robust/fragile/semi-fragile, spatial/transform domain.
- Goals: robustness, imperceptibility, capacity and security.

## Number Theory Review
- Prime numbers: divisibility, unique factorization and primality testing.
- Modular arithmetic: a ≡ b (mod n); an inverse a⁻¹ exists iff gcd(a, n) = 1.
- GCD: the Euclidean algorithm; the extended Euclidean algorithm finds inverses.
- Fermat's little theorem: a^(p−1) ≡ 1 (mod p) for prime p with p ∤ a.
- Euler's theorem: a^φ(n) ≡ 1 (mod n) when gcd(a, n) = 1, where φ(n) is Euler's totient.
- Chinese Remainder Theorem: a system of congruences with pairwise coprime moduli has a unique solution modulo their product; it also speeds up RSA decryption.
- Example: 3^100 mod 7 = 3^(100 mod 6) = 3^4 = 81 ≡ 4 (mod 7) by Fermat.

## Quick self-check
1. What is Kerckhoffs's principle? The cipher must stay secure even if everything except the key is public.
2. How does a Hill cipher fail? Its linearity lets a known-plaintext attack solve for the key matrix.
3. What is the difference between steganography and watermarking? Steganography hides a message's existence; watermarking embeds a mark about the cover's owner or integrity.
