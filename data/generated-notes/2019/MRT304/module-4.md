# Digital Image Processing & Machine Vision (MRT304) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Image compression reduces the number of bits needed to represent an image by removing redundancy. This module identifies the three redundancies, compares lossless and lossy methods, and covers entropy coding (Huffman, variable-length), predictive coding (DPCM, MPEG), transform and wavelet coding, and bit-plane coding.

## Redundancies in an image

- **Coding redundancy** - fixed-length codes waste bits when symbols have unequal probability.
- **Spatial (inter-pixel) redundancy** - neighbouring pixels are correlated.
- **Psychovisual redundancy** - the eye cannot perceive fine detail or small intensity differences, so data may be discarded invisibly.

Compression ratio `Cr = original bits / compressed bits`, and relative data redundancy `Rd = 1 - 1/Cr`.

**Past KTU question:** Explain redundancies in image compression.

## Lossless versus lossy compression

**Lossless** (reversible): Huffman, arithmetic, LZW, run-length, bit-plane coding. Used in medical and archival imaging.

**Lossy** (irreversible): JPEG (DCT + quantisation), wavelet coders, MPEG video, VQ. Much higher compression, but introduces artefacts.

**Past KTU question:** Differentiate between lossy and lossless compression.

## Entropy and variable-length coding

Information of a symbol with probability `p` is `I = -log2 p`; average entropy is `H = -Σ p log2 p`. Variable-length coding gives short codes to frequent symbols and long codes to rare ones, approaching the entropy bound.

**Huffman coding procedure:**

1. List symbols with probabilities.
2. Merge the two smallest probabilities into a combined node.
3. Repeat until one root remains.
4. Assign 0/1 to each branch; read the codeword from root to leaf.

Example: symbols `A(0.4), B(0.2), C(0.2), D(0.1), E(0.1)` merge D+E and B+C, then the two new nodes, then A. Resulting lengths: A = 1 bit, B and C = 2 bits, D and E = 3 bits; average length `= 0.4 + 0.4 + 0.4 + 0.3 + 0.3 = 2.2` bits versus 3 bits fixed.

**Past KTU question:** Explain the Huffman coding procedure with a suitable example; discuss how variable length coding compresses image pixels with examples.

## Predictive coding and DPCM

Predictive coding transmits only the difference between a pixel and its prediction from previous pixels: `e(n) = f(n) - f̂(n)`, where `f̂(n)` is the prediction (e.g. `f(n-1)` or `0.5f(n-1)+0.25f(n-2)`). The decoder reconstructs `f(n) = e(n) + f̂(n)`. Because the error signal has a much smaller dynamic range and a peaked distribution, it entropy-codes in fewer bits.

**DPCM** is the standard lossy variant: quantise the prediction error before transmission. The quantisation error appears at the decoder and can feed back into the predictor, causing slope overload or granular noise; the prediction loop limits error propagation. DPCM with a two-level quantiser is the basis of delta modulation.

**Past KTU question:** Explain how predictive coding estimates new values, with encoding and decoding block diagrams; discuss DPCM-based lossy compression, calculate its error value, and explain how noise is eliminated.

## Video and transform coding

**MPEG** uses motion-compensated prediction plus DCT coding: frames are grouped (GOP), I-frames are coded independently, P-frames use forward prediction, B-frames use bidirectional prediction; the residual is DCT-coded and entropy-coded.

**Wavelet coding** applies a discrete wavelet transform, which concentrates energy into a few low-frequency coefficients, then quantises and entropy-codes the subbands (as in JPEG 2000). Wavelets give good time-frequency localisation and avoid block artefacts.

**Past KTU question:** Narrate the basic steps in the MPEG standard; illustrate wavelet coding with sketches.

## Bit-plane coding

An 8-bit image is decomposed into 8 binary planes. The most significant planes carry structure and the least significant planes look like noise. **Gray coding** is preferred because successive gray code values differ in only one bit, so a small intensity change flips only one bit plane; with natural binary, a change such as 7->8 flips all bits and creates spurious transitions in the planes. Gray code is `g = b XOR (b >> 1)`.

**Past KTU question:** Discuss why Gray codes are preferred in bit-plane coding with an example.

## Quick self-check

1. State the information content of a symbol with probability 0.25.
Answer: `-log2(0.25) = 2` bits.
2. Why does DPCM reduce bit rate?
Answer: The prediction error has lower variance and a peaked distribution, so it needs fewer bits after quantisation and entropy coding.
3. Why use Gray code in bit-plane coding?
Answer: Adjacent intensity levels differ in a single bit, avoiding spurious bit-plane transitions.
