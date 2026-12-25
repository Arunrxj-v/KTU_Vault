# Secure Communication (ECT434) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module moves from classical ciphers to modern symmetric block ciphers: the principles behind block and stream ciphers, the Feistel structure and its decryption, the Data Encryption Standard with the avalanche effect, and the Advanced Encryption Standard with its main transformations.

## Stream and block ciphers
- **Block cipher:** encrypts a fixed-size block (64 or 128 bits) under a key - DES and AES. The same block always maps to the same ciphertext with the same key, so modes of operation are needed: ECB (leaks patterns), CBC, CFB, OFB, CTR.
- **Stream cipher:** encrypts a bit or byte stream by XOR with a generated keystream - RC4, ChaCha. It is the practical form of the one-time pad.
- Stream ciphers suit low-latency, continuous data; block ciphers are more versatile and are used in many modes.

## Feistel cipher and decryption
- Split the block into halves L and R. Each round:
  L_{i+1} = R_i, R_{i+1} = L_i ⊕ F(R_i, K_i).
- After n rounds the halves are swapped; parameters are block size, key size, number of rounds and the key schedule.
- The round function F need not be invertible, because decryption reuses it: running the same network with round keys in reverse order recovers the plaintext.
- This symmetry is why Feistel ciphers need only one implementation for both encryption and decryption.

**Exam tip:** Be able to show one round of Feistel decryption and explain why F need not be invertible.

## DES and the avalanche effect
- DES: 64-bit block, 56-bit key (64 bits with parity), 16 Feistel rounds.
- Initial permutation IP; each round expands the 32-bit right half to 48 bits (E), XORs the 48-bit subkey, passes through eight 6-to-4-bit S-boxes, and applies permutation P. The subkeys come from the key via PC-1, PC-2 and left shifts. The final swap is followed by IP⁻¹.
- Decryption is the same algorithm with the subkeys in reverse order.
- **Avalanche effect:** changing one plaintext bit or one key bit flips about half the ciphertext bits - a measure of diffusion. DES shows it well.
- Weaknesses: the 56-bit key is too short, alongside weak keys and the complementation property.

## AES transformations
- AES: 128-bit block; 128-, 192- or 256-bit key; 10, 12 or 14 rounds; the state is a 4×4 byte matrix.
- **Substitute bytes (SubBytes):** each byte is replaced through an S-box built from the multiplicative inverse in GF(2^8) and an affine transform - the nonlinear step.
- **Shift rows:** rows are cyclically shifted left by 0, 1, 2 and 3 bytes - diffusion across columns.
- **Mix columns:** each column is multiplied by a fixed matrix over GF(2^8) - diffusion within a column.
- **Add round key:** XOR with the round key; the key schedule expands the key into round keys.
- Decryption applies the inverse operations (InvSubBytes, InvShiftRows, InvMixColumns) in reverse order.

## Quick self-check
1. Why can a Feistel cipher use a non-invertible round function? - Decryption uses the same round function with reversed subkeys.
2. What does the avalanche effect measure? - How widely one input bit change spreads through the ciphertext.
3. Which AES step provides nonlinearity? - SubBytes, via the S-box.
