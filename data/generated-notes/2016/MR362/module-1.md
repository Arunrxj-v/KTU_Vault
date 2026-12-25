# Digital Signal Processing (MR362) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module introduces digital signal processing systems and the frequency-domain tools used to analyse them: the DTFT, the DFT and the FFT. It emphasizes frequency-domain sampling, DFT properties, circular convolution and efficient computation via radix-2 algorithms.

## Basic elements of a DSP system
A DSP system converts a continuous-time signal into a discrete sequence, processes it numerically, and reconstructs an output.
- Elements: anti-aliasing filter, sample-and-hold, ADC, digital processor, DAC, reconstruction filter.
- Advantages: programmability, repeatability, precise linear phase, easy storage and compression, and low sensitivity to component drift.
- Applications: audio and speech processing, image and video processing, radar and sonar, biomedical signals, telecommunications and control.
- Limitations: quantization effects, finite word length, and the cost of high-speed processing.
**Exam tip:** Draw the full chain and mention the anti-aliasing filter; its absence is a common exam trap.

## Review of the DTFT
The discrete-time Fourier transform of a sequence `x[n]` is `X(e^{jω}) = Σ x[n] e^{-jωn}`.
- It is periodic in `ω` with period `2π`, because discrete time implies a periodic spectrum.
- Key properties: linearity, time shift (`x[n-n0] ↔ e^{-jωn0}X`), frequency shift, convolution (`x[n]*h[n] ↔ X·H`), and Parseval's relation.
- The inverse is `x[n] = (1/2π) ∫ X(e^{jω}) e^{jωn} dω` over one period.
- The DTFT is continuous in frequency, which is inconvenient for computation.
**Exam tip:** Remember the periodicity: all DTFT spectra repeat every `2π`.

## Frequency-domain sampling and the DFT
Sampling the DTFT at `N` equally spaced frequencies yields the discrete Fourier transform pair:
- `X[k] = Σ_{n=0}^{N-1} x[n] e^{-j2πkn/N}`, `x[n] = (1/N) Σ_{k=0}^{N-1} X[k] e^{j2πkn/N}`.
- The DFT is the `N`-point sampled version of the DTFT: `X[k] = X(e^{jω})` at `ω = 2πk/N`.
- Sampling in frequency corresponds to periodic extension in time; the DFT implicitly treats `x[n]` as periodic with period `N`.
- `N` must be at least the sequence length to avoid time-domain aliasing.
**Exam tip:** The DFT is exact at the sample frequencies only; between them the DTFT may differ substantially.

## Properties of the DFT
The DFT inherits most DTFT properties in a cyclic form.
- Linearity, symmetry (conjugate, real-sequence symmetry), and periodicity in `k` with period `N`.
- Circular time shift: `x[(n-n0) mod N] ↔ e^{-j2πkn0/N} X[k]`.
- Circular convolution in time corresponds to multiplication in frequency: `x[n] ⊛ h[n] ↔ X[k]H[k]`.
- Parseval: `Σ |x[n]|² = (1/N) Σ |X[k]|²`.
**Exam tip:** Distinguish circular shift from ordinary shift; the wrap-around is the essence of DFT processing.

## Circular convolution and linear filtering using the DFT
Circular convolution of length-`N` sequences is `y[n] = Σ x[m] h[(n-m) mod N]`.
- To implement linear convolution via the DFT, zero-pad both sequences to at least `N1 + N2 - 1` points.
- Multiplication `Y[k] = X[k]H[k]` followed by IDFT then gives the linear convolution result.
- This is the basis of fast convolution and of block filtering (overlap-add, overlap-save).
- Without sufficient padding, circular wrap-around corrupts the output.
**Exam tip:** Always state the padding length `N ≥ L + M - 1`; it is worth easy marks.

## Fast Fourier transform: radix-2 algorithms
The FFT exploits symmetry and periodicity of the twiddle factors to reduce the DFT from `O(N²)` to `O(N log2 N)` complex operations.
- Decimation-in-time (DIT): split `x[n]` into even and odd samples, recursively; butterfly `X[k] = E[k] + W_N^k O[k]`, `X[k+N/2] = E[k] - W_N^k O[k]`.
- Decimation-in-frequency (DIF): split the output spectrum, using butterflies before recursive calls.
- Both require `N` a power of two; bit-reversal or equivalent reordering is needed.
- `N log2 N` complex multiplications versus `N²` for direct DFT.
**Exam tip:** Draw the butterfly and count operations; DIT uses input bit-reversal, DIF output bit-reversal.

## IDFT using the FFT
The inverse DFT can be computed with the same FFT algorithm by exploiting conjugate symmetry:
- `x[n] = (1/N) [FFT(X*[k])]*`, i.e., conjugate the input, run the forward FFT, conjugate the result, and divide by `N`.
- Alternatively, swap the roles of time and frequency and scale by `1/N`.
- This avoids writing a separate inverse algorithm.
**Exam tip:** Remember the three steps: conjugate, FFT, conjugate and scale by `1/N`.

## Quick self-check
1. Why is the DTFT periodic? Answer: Because the sequence is discrete in time, its spectrum repeats every `2π`.
2. What padding is required for linear convolution via DFT? Answer: `N ≥ L + M - 1` points.
3. What is the FFT operation count? Answer: `O(N log2 N)` complex operations versus `O(N²)` for the DFT.
