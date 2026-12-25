# DIGITAL SIGNAL PROCESSING (ECT303) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module reviews sampling, the Z-transform and the DTFT, then develops the discrete Fourier transform (DFT) as a linear transformation. It covers DFT properties, circular convolution and its use for linear filtering, fast algorithms for long sequences (overlap-save/add), and frequency analysis of signals using the DFT.

## Review: Sampling, Z-Transform and DTFT
- Sampling: x_s(t) = x(t)·Σδ(t − nT); the spectrum repeats every f_s = 1/T. Nyquist condition: f_s > 2f_max to avoid aliasing.
- Z-transform: X(z) = Σ x[n] z⁻ⁿ; the ROC determines uniqueness. Used for system analysis: H(z) = Y(z)/X(z).
- DTFT: X(e^{jω}) = Σ x[n] e^{−jωn}; it equals X(z) evaluated on the unit circle z = e^{jω}.
- Stability of an LTI system: all poles inside the unit circle.

## The DFT as a Linear Transformation
For a length-N sequence, the DFT is X[k] = Σ_{n=0}^{N−1} x[n] W_N^{nk}, k = 0..N−1, with twiddle factor W_N = e^{−j2π/N}.
- Matrix relation: X = W x, where W is the N×N DFT matrix with entries W_N^{nk}; the IDFT is x = (1/N) W* X.
- IDFT: x[n] = (1/N) Σ_{k=0}^{N−1} X[k] W_N^{−nk}.
- The DFT is a linear, invertible transformation; X[k] samples the DTFT at ω = 2πk/N.
- **Exam tip:** for N = 4, write the 4×4 matrix with powers of W₄ = −j - a common short question.

## Properties of DFT
- Linearity, periodicity (X[k+N] = X[k]), circular time/frequency shift, conjugate symmetry for real signals.
- Circular convolution property: y[n] = x[n] Ⓝ h[n] ↔ Y[k] = X[k]H[k].
- Parseval's theorem: Σ|x[n]|² = (1/N) Σ|X[k]|².
- Multiplication of sequences corresponds to circular convolution of their DFTs.
- Proofs are not required - be able to state and use each property.

## Circular Convolution and Linear Convolution via Circular Convolution
- Circular convolution: y[n] = Σ_{m=0}^{N−1} x[m] h[(n − m) mod N] - indices wrap around.
- Linear convolution of lengths L and M has length L + M − 1; to compute it with N-point circular convolution, choose N ≥ L + M − 1 (zero-pad both sequences).
- If N < L + M − 1, time-domain aliasing corrupts the result.
- **Exam tip:** work a 4-point circular convolution by the table/matrix method.

## Filtering Long Data Sequences
- Overlap-add: split x into non-overlapping blocks of length L; convolve each with h (length M) using N ≥ L + M − 1; each output block has length L + M − 1; add the M − 1 overlapping samples between consecutive outputs.
- Overlap-save: take blocks of length N with the last M − 1 samples repeated from the previous block; N-point circular convolution with h; discard the first M − 1 aliased samples of each block and concatenate the valid N − M + 1 samples.
- Both replace a huge linear convolution with many small FFT-based ones; overlap-save needs fewer input-data operations, overlap-add is simpler to buffer.
- **Exam tip:** compare the two methods in a table (block length, discarded samples, output length).

## Frequency Analysis of Signals Using the DFT
Conceptually, the DFT gives equally spaced samples of the spectrum at ω_k = 2πk/N.
- Spectral resolution is approximately f_s/N; zero-padding interpolates the spectrum but does not add true resolution.
- Windowing reduces leakage at the cost of wider main lobes.
- The FFT makes this analysis efficient for spectral estimation, filter design and measurement.

## Quick self-check
1. What minimum DFT length computes the linear convolution of lengths 8 and 5 exactly? - N ≥ 8 + 5 − 1 = 12.
2. In overlap-save, what is done with the first M − 1 output samples of each block? - They are discarded because they are aliased.
3. What is W_N? - e^{−j2π/N}, the fundamental twiddle factor.
