# Digital Signal Processing (AE306) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module establishes the fundamentals of digital signal processing: system components, the discrete-time Fourier transform, and the discrete Fourier transform with its properties and applications. It closes with fast Fourier transform algorithms that make frequency-domain processing practical.

## Basic elements of a DSP system, advantages and applications
A DSP system consists of an anti-aliasing low-pass filter, an analog-to-digital converter (sampling and quantisation), a digital processor running an algorithm, a digital-to-analog converter, and a reconstruction filter. Advantages over analog processing include programmability, repeatability, stability and accuracy; applications include audio and speech, image and video, radar and sonar, communications, biomedical signals, and control. The sampling theorem requires fs > 2·f_max to avoid aliasing.

## Review of DTFT and its properties
The DTFT is X(e^{jω}) = Σ_{n=−∞}^{∞} x[n] e^{−jωn}, with inverse x[n] = (1/2π) ∫_{−π}^{π} X(e^{jω}) e^{jωn} dω. It is periodic with period 2π and continuous in ω. Key properties: linearity, time shift (e^{−jωn0} factor), frequency shift, the convolution theorem (time convolution ↔ multiplication), multiplication ↔ periodic convolution, and Parseval's relation for energy.

## Frequency-domain sampling and the DFT
Sampling the DTFT at N equally spaced frequencies ω_k = 2πk/N makes the time-domain sequence periodic with period N. This gives the N-point DFT pair X[k] = Σ_{n=0}^{N−1} x[n] e^{−j2πkn/N} and x[n] = (1/N) Σ_{k=0}^{N−1} X[k] e^{j2πkn/N}. X[k] is thus a sampled version of the DTFT, and the DFT is the computational tool for finite-length sequences.

## Properties of the DFT
Important properties: linearity, circular time shift, circular convolution (the DFT of a circular convolution is the product of DFTs), duality, conjugate symmetry for real sequences, and Parseval's theorem. Linear convolution of two length-N sequences can be obtained from circular convolution of length ≥ 2N−1 by zero padding.

## Frequency response analysis of signals using the DFT
The DFT gives the spectrum at N frequencies spaced by fs/N, so zero padding interpolates the spectrum and improves display resolution, though true spectral resolution depends on the observation length (Δf ≈ fs/N). Spectral leakage arises when the signal period is not an integer number of samples in the window; tapering windows reduce leakage at the cost of wider main lobes.

## Circular convolution using the DFT
Circular convolution wraps around: y[n] = Σ_{m=0}^{N−1} x[m] h[(n−m) mod N]. It is computed as IDFT{X[k]·H[k]}, which is efficient and exact if N ≥ L + M − 1; otherwise the tail wraps and corrupts the result. **Exam tip:** always state the zero-padding condition.

## Linear filtering based on DFT
To filter a long signal, block processing uses either overlap-save (keep the valid portion of each circular convolution) or overlap-add (accumulate overlapping outputs). FFT-based filtering costs O(N log N) per block instead of O(N·M) directly.

## FFT: introduction
The DFT costs O(N²) complex operations. The FFT exploits periodicity and symmetry of the twiddle factors W_N^{kn} = e^{−j2πkn/N} to reduce this to O(N log N), revolutionising practical signal processing.

## Radix-2 decimation-in-time FFT algorithm
DIT splits x[n] into even- and odd-indexed subsequences, forming two N/2-point DFTs that are combined by butterflies: X[k] = E[k] + W_N^k O[k] and X[k+N/2] = E[k] − W_N^k O[k]. The input is bit-reversed, the output is in natural order, and there are log2 N stages of N/2 butterflies.

## Radix-2 decimation-in-frequency FFT algorithm
DIF splits the output into even and odd frequency bins by butterfly-ing the input first; the input is in natural order and the output in bit-reversed order. It is the dual of DIT with the same N log N complexity.

## IDFT using the FFT algorithm
The IDFT resembles the DFT with conjugated twiddles and a 1/N scale: x[n] = (1/N)[DFT(X*)]*, i.e. x[n] = (1/N)·conjugate(FFT(conjugate(X))). Hence one FFT routine can compute the inverse transform.

## Quick self-check
1. What is the cost of the DFT versus the radix-2 FFT? O(N²) versus O(N log N) complex operations.
2. When does circular convolution equal linear convolution? When the transform length is at least L + M − 1 (zero padded).
3. What causes spectral leakage? The finite window length when the signal is not periodic within the window.
