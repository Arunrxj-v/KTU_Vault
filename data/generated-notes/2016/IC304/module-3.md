# Discrete Time Signal Processing (IC304) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

The discrete Fourier transform converts a finite sequence to the frequency domain, and the FFT computes it efficiently. This module covers the DFT and its properties, circular convolution, and the radix-2 FFT algorithm.

## The DFT

For a length-N sequence:

X[k] = Σ_{n=0}^{N-1} x[n] W_N^{nk},  W_N = e^{-j2π/N},  k = 0,...,N-1

Inverse: x[n] = (1/N) Σ X[k] W_N^{-nk}.

- The DFT samples the DTFT at N equally spaced frequencies ω_k = 2πk/N.
- X[k] is periodic with period N.
- Resolution in frequency is f_s/N; a longer record gives better resolution.
- Spectral leakage occurs when the record length is not an integer number of signal periods; windowing (Hann, Hamming, Blackman) reduces it at the cost of a wider main lobe.

Properties: linearity, periodicity, time shift (phase factor), circular convolution (multiplication), Parseval's relation, conjugate symmetry for real x[n].

## Circular convolution

The DFT of the product of two DFTs corresponds to circular convolution:

y[n] = x[n] ⊛ h[n] = Σ_{m=0}^{N-1} x[m] h[(n-m) mod N]

For filtering we need linear convolution. Zero-pad to at least N = L + M - 1 so that circular convolution equals linear convolution. Example: x and h of length 4 each need N ≥ 7.

## The FFT

The radix-2 decimation-in-time FFT splits the N-point DFT into two N/2-point DFTs (even/odd samples), using the butterfly:

X[k] = E[k] + W_N^k O[k],  X[k+N/2] = E[k] - W_N^k O[k]

- Complexity falls from N² complex multiplications to (N/2) log₂ N.
- Requires N a power of 2; otherwise zero-pad.
- Decimation-in-frequency is the dual, splitting output indices instead.
- Twiddle factors W_N^k have symmetry that reduces storage and computation.
- Bit-reversal reordering is needed for the in-place decimation-in-time algorithm, since inputs are indexed in bit-reversed order while outputs come out in natural order.

**Exam tip:** Draw an 8-point butterfly diagram with correct twiddles - the same diagram is asked almost every year.

## Quick self-check

1. What length is needed for linear convolution of lengths 4 and 5? - N ≥ 8.
2. FFT complex multiplications for N = 64? - (64/2)·6 = 192.
3. Why window a signal before DFT? - To reduce spectral leakage.
4. Why is bit-reversal needed in the DIT FFT? - The decimation splits inputs into even/odd groups recursively, so the input order becomes bit-reversed.
