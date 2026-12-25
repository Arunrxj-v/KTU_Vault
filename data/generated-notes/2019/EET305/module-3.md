# Signals and Systems (EET305) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module treats sampled-data systems and the Z-transform. It covers impulse-train sampling and the sampling theorem with aliasing, zero-order and first-order hold reconstruction, the Z-transform with its ROC and properties, inverse Z-transform, the pulse transfer function, difference equations and their solution, and the impulse and step response of discrete-time systems.

## Sampling and aliasing
Sampling converts a continuous signal into a sequence: x_s(t) = x(t)·Σδ(t − nT), or x[n] = x(nT), with sampling frequency f_s = 1/T.

- Sampling theorem: a band-limited signal with maximum frequency f_m can be reconstructed exactly if f_s > 2f_m (Nyquist rate = 2f_m).
- In the frequency domain, sampling repeats the spectrum every f_s; spectra overlap if f_s < 2f_m.
- Aliasing: overlapping high-frequency content folds into low frequencies and corrupts the signal; an anti-aliasing low-pass filter before sampling prevents it.
Tiny example: a 3 kHz tone sampled at 5 kHz appears as a 2 kHz alias (|5 − 3| kHz).

**Exam tip:** Sketch the repeated spectra before and after sampling - it explains aliasing in one diagram.

## Hold circuits and signal reconstruction
- Zero-order hold (ZOH): holds each sample constant for T; frequency response H(jω) = T·sinc(ωT/2)e^(−jωT/2) - a sinc-shaped envelope with droop.
- First-order hold (FOH): linear interpolation between samples; better high-frequency reconstruction but harder to implement.
- Reconstruction: an ideal low-pass filter with cutoff f_s/2 recovers the original signal; practical reconstructors use a hold circuit followed by a smoothing filter.

## Z-transform
X(z) = Σ x[n]z^(−n), with ROC (region of convergence) defined by annulus r₁ < |z| < r₂.

- ROC contains no poles; right-sided sequences have ROC outside the outermost pole, left-sided inside the innermost, two-sided an annulus.
- Properties: linearity, time shift (z^(−k)), scaling (z₀^n x[n] ↔ X(z/z₀)), convolution ↔ multiplication, differentiation (n x[n] ↔ −z dX/dz).
- Common pairs: δ[n] ↔ 1; u[n] ↔ 1/(1 − z^(−1)), |z| > 1; aⁿu[n] ↔ 1/(1 − az^(−1)), |z| > |a|.
- Inverse Z-transform: partial fractions, long division (power series), or contour integration.

**Exam tip:** Always state the ROC with the transform - the same X(z) can correspond to different sequences depending on it.

## Pulse transfer function and difference equations
- A discrete LTI system obeys y[n] = Σ aₖy[n−k] + Σ bₖx[n−k].
- Taking transforms with zero initial conditions gives the pulse transfer function H(z) = Y(z)/X(z) = B(z)/A(z).
- Difference equations are solved by: Z-transform both sides, insert initial conditions, solve for Y(z), apply inverse Z-transform.
Tiny example: y[n] − 0.5y[n−1] = x[n] has H(z) = 1/(1 − 0.5z^(−1)), pole at z = 0.5 (stable).

## Impulse and step response of discrete-time systems
- Impulse response: h[n] = Z⁻¹{H(z)}; the step response is the unit step convolved with h, s[n] = Σ h[k].
- Stability: all poles strictly inside the unit circle; BIBO stability iff Σ|h[n]| < ∞.
- Causality: ROC outside the outermost pole and h[n] = 0 for n < 0.
- Transient and steady-state behaviour follow from pole locations: real poles give exponential decay, complex pairs give oscillation.

## Quick self-check
1. What is the minimum sampling rate for a 4 kHz band-limited signal? - 8 kHz (Nyquist rate).
2. What defines the ROC of a causal sequence? - It lies outside the outermost pole, including infinity.
3. When is a discrete LTI system stable? - When all poles are inside the unit circle.
