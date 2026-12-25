# Digital Signal Processing (EE407) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces the digital signal processing chain and the frequency-domain tools that underpin it: the DTFT, the DFT and the FFT. It covers sampling in frequency, DFT properties, circular convolution, and the FFT algorithms that make practical spectral analysis efficient.

## Basic elements of a DSP system
A DSP system contains: **input transducer** → **anti-aliasing filter** → **ADC** (sampling, quantisation, coding) → **digital processor** (hardware/software) → **DAC** → **reconstruction filter** → output.

Advantages over analog processing: programmability, accuracy, repeatability, storage and immunity to component drift. Applications: audio and voice, image and video, radar, communications (modems, equalisers), biomedical (ECG filtering), control and instrumentation.

**Exam tip:** Remember the anti-aliasing filter must precede sampling, and the reconstruction filter follows the DAC.

## DTFT and its properties
For a sequence x[n], the Discrete-Time Fourier Transform is:
**X(e^{jω}) = Σ x[n] e^{−jωn}**, with inverse x[n] = (1/2π) ∫_{−π}^{π} X(e^{jω}) e^{jωn} dω.

It is periodic in ω with period 2π and represents a discrete signal by a continuous, periodic spectrum. Key properties: linearity, time shift (factor e^{−jωk}), frequency shift, convolution (time convolution ↔ frequency multiplication), and Parseval's relation.

## Frequency-domain sampling and the DFT
If X(e^{jω}) is sampled at N equally spaced frequencies ω_k = 2πk/N, the implied time sequence is periodic with period N. This gives the DFT pair:
**X[k] = Σ_{n=0}^{N−1} x[n] W_N^{kn}**, **x[n] = (1/N) Σ_{k=0}^{N−1} X[k] W_N^{−kn}**, with **W_N = e^{−j2π/N}**.

DFT properties: linearity, periodicity, circular shift, conjugate symmetry, and Parseval. Circular convolution in time corresponds to multiplication of DFTs; multiplication in time corresponds to circular convolution in frequency.

## Circular convolution and linear filtering using DFT
**Circular convolution:** y[n] = Σ_{m=0}^{N−1} x[m] h[(n−m) mod N] - indices wrap around.

To obtain ordinary linear convolution from the DFT, zero-pad both sequences so N ≥ L + M − 1; then the N-point circular convolution equals the linear convolution. This is the basis of fast convolution (overlap-add and overlap-save) used for FIR filtering.

## FFT: radix-2 algorithms
The DFT costs N² complex multiplications; the FFT reduces this to roughly (N/2) log₂N butterflies for N = 2^r.
- **Decimation in time (DIT):** split x[n] into even and odd subsequences and combine with butterflies:
 **X[k] = E[k] + W_N^k O[k]**, **X[k + N/2] = E[k] − W_N^k O[k]**.
- **Decimation in frequency (DIF):** butterfly the input pair first, then recurse on the halves.
- **IDFT via FFT:** x[n] = (1/N)[DFT{X*[k]}]* or conjugate-twiddle-conjugate.

The butterfly is the building block; bit-reversal ordering is needed at the input for DIT or the output for DIF.

## Quick self-check
1. With what period is the DFT X[k] periodic? - Period N.
2. How do you avoid circular-convolution aliasing? - Zero-pad to at least L + M − 1 points.
3. FFT complexity for N = 2^r? - About (N/2) log₂ N butterflies.
