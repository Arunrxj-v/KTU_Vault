# Signals and Systems (RAT306) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the sampling of continuous-time signals and aliasing, the Z transform and its properties, the discrete-time Fourier series and transform, and the frequency-domain representation of discrete-time signals.

## Sampling of continuous-time signals
Sampling converts x(t) into x[n] = x(nT_s).
- Sampling theorem: a low-pass signal bandlimited to f_m can be reconstructed exactly if f_s ≥ 2f_m (the Nyquist rate).
- An ideal low-pass reconstruction filter removes the spectral images; practically a zero-order hold followed by a low-pass filter is used.
- Sampling produces spectral replicas at multiples of f_s.
**Exam tip:** State the sampling theorem and define the Nyquist interval (1/2f_m).

## Aliasing
If f_s < 2f_m, high-frequency components overlap with low-frequency ones and cannot be distinguished - this is aliasing.
- Remedy: an anti-aliasing low-pass filter before the sampler, or a higher sampling rate.
- Example: a 1.5 kHz sine sampled at 2 kHz appears as a 0.5 kHz sine.
**Exam tip:** Sketch the overlapping spectra to explain aliasing.

## Z transform
- Definition: X(z) = Σ_{n=−∞}^{∞} x[n] z^(−n).
- Region of convergence (ROC): the annulus where the series converges; for a right-sided sequence it lies outside the outermost pole.
- Inverse: partial fractions, tables or the contour integral.
- Properties: linearity, time shift, scaling by z0^n and convolution.
- Unilateral transform: X(z) = Σ_{n=0}^{∞} x[n] z^(−n); used for causal systems with initial conditions.
- ROC properties: it contains no poles, is a connected region, and for a finite-duration sequence it covers the whole plane except possibly z = 0 or z = ∞.
- Example: x[n] = a^n u[n] gives X(z) = 1/(1 − az^(−1)) with ROC |z| > |a|; a two-sided sequence has an annular ROC.
**Exam tip:** Always state the ROC with the transform - the algebraic expression alone is ambiguous.

## DTFS and DTFT
- DTFS for a periodic sequence: x[n] = Σ_{k=<N>} a_k e^(jkΩ0n), with Ω0 = 2π/N.
- DTFT: X(e^(jΩ)) = Σ x[n] e^(−jΩn); it is periodic in Ω with period 2π.
- DTFT properties: linearity, time shift, modulation, convolution theorem and Parseval.
- The DTFT is the Z transform evaluated on the unit circle z = e^(jΩ), where the ROC includes the unit circle.

## Quick self-check
1. State the sampling theorem. - A bandlimited signal of maximum frequency f_m can be reconstructed if sampled at f_s ≥ 2f_m.
2. What is the ROC of a causal sequence? - The region outside the outermost pole.
3. How are the DTFT and Z transform related? - The DTFT is the Z transform evaluated on the unit circle.
