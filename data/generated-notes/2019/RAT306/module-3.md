# Signals and Systems (RAT306) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module develops the discrete Fourier transform and its inverse, their properties, circular convolution, and linear filtering methods based on the DFT - linear convolution through circular convolution, and the overlap-save and overlap-add methods.

## DFT and IDFT
- For a length-N sequence: X[k] = Σ_{n=0}^{N−1} x[n] e^(−j2πkn/N), k = 0, 1, ..., N−1.
- IDFT: x[n] = (1/N) Σ_{k=0}^{N−1} X[k] e^(j2πkn/N).
- The DFT samples the DTFT at N equally spaced frequencies Ω_k = 2πk/N.
- Example: for x = [1, 1, 0, 0], X = [2, 1−j, 0, 1+j].
**Exam tip:** Compute small DFTs by hand using the twiddle factors W_N = e^(−j2π/N).

## Properties of DFT
- Linearity and periodicity: X[k + N] = X[k].
- Circular time shift corresponds to multiplication by a phase factor.
- Multiplication in time corresponds to circular convolution in frequency (scaled by 1/N), and vice versa.
- Conjugate symmetry for real sequences.
- Parseval: Σ |x[n]|² = (1/N) Σ |X[k]|².

## Circular convolution
- y[n] = Σ_{m=0}^{N−1} x[m] h[(n − m) mod N], n = 0, ..., N−1.
- It equals IDFT{DFT{x} · DFT{h}}.
- It is periodic: results wrap around, unlike linear convolution.
- The N-point DFT treats x[n] as one period of a periodic sequence - this is exactly why convolution wraps.
- Example: x = [1, 1, 0, 0] and h = [1, 2, 0, 0] give the 4-point circular convolution [1, 3, 2, 0], which equals the zero-padded linear convolution.

## Linear filtering methods based on the DFT
- Linear convolution of lengths L and M is obtained from N-point circular convolution if N ≥ L + M − 1, by zero padding.
- Overlap-add: split the long input into blocks of length L, convolve each block with h, and add the overlapping tails.
- Overlap-save: take blocks of length N with M−1 overlapping samples, discard the wrapped part and save the valid outputs.
**Exam tip:** Explain why zero padding avoids time-domain aliasing.

## Quick self-check
1. What is the main difference between linear and circular convolution? - Circular convolution wraps around; linear convolution does not.
2. When does circular convolution equal linear convolution? - When N ≥ L + M − 1 with zero padding.
3. Which method discards the first M−1 samples of each block? - Overlap-save.
