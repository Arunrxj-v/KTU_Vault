# Digital Signal Processing (EC301) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module reviews sampling, the Z-transform and the DTFT, then develops the Discrete Fourier Transform as a linear transformation, its properties, circular convolution, fast convolution of long sequences, and the use of the DFT for frequency analysis.

## Review of sampling, Z-transform and DTFT
- **Sampling:** `x[n] = xa(nT)`; the spectrum repeats every `fs`, and `X(e^{jω}) = (1/T) Σ Xa(j(Ω − 2πk/T))`. To avoid aliasing, `fs > 2 fmax` (Nyquist).
- **DTFT:** `X(e^{jω}) = Σ x[n] e^{−jωn}`; inverse `x[n] = (1/2π) ∫ X(e^{jω}) e^{jωn} dω`. It is periodic with period 2π.
- **Z-transform:** `X(z) = Σ x[n] z^{−n}`; ROC matters. The DTFT is the Z-transform evaluated on the unit circle `z = e^{jω}`.
- **Exam tip:** a table of standard pairs (`a^n u[n] ↔ 1/(1 − a z^{−1})`, `δ[n] ↔ 1`, `u[n] ↔ 1/(1 − z^{−1})`) saves time.

## DFT as a linear transformation
- For an N-point sequence: `X[k] = Σ_{n=0}^{N−1} x[n] W_N^{kn}`, where `W_N = e^{−j2π/N}`.
- In matrix form `X = W x`, with `W` the `N × N` Vandermonde-like matrix of twiddle factors. **IDFT:** `x[n] = (1/N) Σ X[k] W_N^{−kn}`.
- The DFT is the sampled version of the DTFT at `ω = 2πk/N`, and is periodic in `k` with period `N`.
- Complexity of direct DFT: `N²` complex multiplications (plus additions); this motivates the FFT in Module 4.

## Properties of the DFT
Examples (proofs not required): linearity, periodicity, circular shift `x[n−m] ↔ W_N^{km} X[k]`, duality, conjugation, and the circular convolution theorem `x[n] ⊛ h[n] ↔ X[k]H[k]`.
- **Parseval:** `Σ |x[n]|² = (1/N) Σ |X[k]|²`.
- Multiplication of sequences corresponds to circular convolution of their DFTs - the key to filtering with the DFT.

## Circular convolution and linear convolution via circular convolution
- **N-point circular convolution:** `y[n] = Σ_{m=0}^{N−1} x[m] h[(n − m) mod N]`. It wraps around, unlike linear convolution.
- If `x[n]` has length L and `h[n]` length P, zero-pad both to `N ≥ L + P − 1`; then the N-point circular convolution equals the linear convolution.
- **Exam tip:** when a numerical question says "using circular convolution", state the zero-padding length `N = L + P − 1` explicitly.

## Overlap-save and overlap-add
For filtering long data by a short impulse response:
- **Overlap-add:** split the long input into blocks of length L, filter each block of `L + P − 1` points, and add the overlapping tails.
- **Overlap-save:** take blocks with `P − 1` points of overlap with the previous block; discard the first `P − 1` (aliased) output points and save the rest.
- **Exam tip:** both methods avoid the wraparound error; know which part of the output each one discards or adds.

## Frequency analysis using DFT (concept)
- The DFT approximates the DTFT at `N` equally spaced frequencies; zero-padding interpolates the spectrum but does not improve resolution.
- **Resolution** improves with longer observation time: `Δf ≈ fs/N`. Windowing reduces leakage at the cost of widening the main lobe.
- The FFT computes all N points efficiently, which is why spectrum analysers use it.

## Quick self-check
1. What is the zero-padding length to get linear convolution from circular convolution? - `N ≥ L + P − 1`.
2. Where does the DTFT sit relative to the Z-transform? - On the unit circle, `z = e^{jω}`.
3. Why does the DFT have period N in k? - Because `W_N` is periodic, `W_N^{k+N} = W_N^k`.
