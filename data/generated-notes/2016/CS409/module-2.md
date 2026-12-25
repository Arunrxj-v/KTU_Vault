# Cryptography and Network Security (CS409) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module moves from principles to ciphers: how cryptosystems are classified and attacked, the properties a good cipher needs, the classical substitution and transposition ciphers, and the modern block ciphers DES and AES. It shows the evolution from simple hand ciphers to carefully engineered product ciphers.

## Principles of cryptography
**Kerckhoffs's principle:** the security must rest on the key, not on the secrecy of the algorithm. Cryptosystems are classified by the key type (symmetric/secret-key vs asymmetric/public-key), by the operation (substitution, transposition, product), and by how plaintext is processed (block vs stream).

**Cryptanalytic attacks** are classified by what the attacker has: ciphertext-only, known-plaintext, chosen-plaintext, chosen-ciphertext, and chosen-text. A cipher is secure against a given attack if it resists it computationally.

**Confusion** makes the relation between key and ciphertext complex; **diffusion** spreads each plaintext/key bit over many ciphertext bits. Substitution gives confusion; transposition gives diffusion.

**Exam tip:** A one-time pad has perfect secrecy (Shannon) only if the key is truly random, as long as the message, used once, and kept secret.

## Traditional secret-key ciphers
**Substitution ciphers** replace symbols:
- **Monoalphabetic:** Caesar ($c=(p+k)\bmod26$), affine ($c=(ap+b)\bmod26$ with $\gcd(a,26)=1$), autokey (key extends with plaintext), Playfair (digraph substitution on a 5x5 square), Vigenère ($c_i=(p_i+k_i)\bmod26$), Hill (matrix multiplication $C=KP \bmod 26$).
- **Transposition ciphers:** rail fence (write in zigzag rows and read off) and keyed transposition (permute columns by a keyword).
- **Stream ciphers** encrypt symbol by symbol with a keystream; **block ciphers** encrypt fixed-size blocks.

Monoalphabetic ciphers fall to frequency analysis; Vigenère falls to Kasiski/frequency per key stream; Hill falls to known-plaintext linear algebra.

## Modern secret-key ciphers
Modern block ciphers are **product ciphers** combining **S-boxes** (nonlinear substitution), **P-boxes** (permutation), and key mixing, iterated over rounds - achieving Shannon's confusion and diffusion.

**DES (Data Encryption Standard)** is a 64-bit block cipher with a 56-bit effective key and 16 rounds. It is a **Feistel** structure: each round splits the block into halves, applies $F$ to one half and XORs with the other, then swaps. $F$ expands 32 to 48 bits, XORs the round key, passes through eight S-boxes (the nonlinear heart), then a P-box. Decryption uses the same structure with round keys reversed. Attacks: exhaustive key search ($2^{56}$), differential and linear cryptanalysis (theoretical weaknesses). 2-DES (double encryption) is vulnerable to meet-in-the-middle ($2^{56}$ work and storage); 3-DES with two or three keys extends security but is slow. Non-Feistel designs (like AES) can have different round structures because every bit is transformed.

**AES (Advanced Encryption Standard)** is a 128-bit block cipher with key sizes 128/192/256 and 10/12/14 rounds. It is a substitution-permutation network over a state of 4x4 bytes with four operations per round: `SubBytes` (S-box, nonlinearity), `ShiftRows` (diffusion across columns), `MixColumns` (linear mixing within columns), and `AddRoundKey` (key XOR). The first round omits `MixColumns`, and key expansion derives all round keys. Its analysis focuses on resisting differential/linear cryptanalysis through careful S-box and diffusion design.

**Exam tip:** In DES the Feistel structure makes encryption and decryption nearly identical; AES's SPN requires a separate inverse round sequence.

## Quick self-check
1. Which property does a P-box provide?
   - Diffusion (it permutes bits), while substitution gives confusion.
2. Why is 2-DES little better than DES?
   - Meet-in-the-middle reduces its effective security to about $2^{56}$.
3. What key size and block size does AES-128 use?
   - A 128-bit key and a 128-bit block, with 10 rounds.
