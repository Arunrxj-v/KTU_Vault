# SIGNALS AND SYSTEMS (EC202) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module converts continuous-time signals to discrete time by sampling, then develops frequency-domain tools for discrete signals: the discrete-time Fourier series, the discrete-time Fourier transform and the Z transform. The sampling theorem and aliasing are the bridge between the two worlds.

## Sampling of continuous-time signals
Sampling takes x(t) to x[n] = x(n Ts), with sampling frequency fs = 1/Ts and sampling interval Ts.
- **Impulse-train model:** xs(t) = x(t) sum delta(t - nTs); the spectrum is periodic repetition: Xs(j omega) = (1/Ts) sum X(j(omega - k omega_s)).
- **Sampling theorem (lowpass):** to reconstruct x(t) exactly, fs > 2 f_max (Nyquist rate = 2 f_max); the signal must be band-limited.
- **Nyquist criterion:** fs >= 2 f_max; fs/2 is the Nyquist frequency.
- **Aliasing:** when fs < 2 f_max, spectral copies overlap and high frequencies masquerade as low ones; the anti-aliasing filter must precede the sampler.
- Reconstruction uses an ideal lowpass filter (sinc interpolation).
**Exam tip:** Sketch the repeated spectrum and show how aliasing appears as overlap - the standard 5-mark answer.

## Discrete-time Fourier series (DTFS)
For a periodic DT signal x[n] with period N:
**x[n] = sum_{k=<N>} c_k e^(j k (2 pi/N) n)**, and **c_k = (1/N) sum_{n=<N>} x[n] e^(-j k (2 pi/N) n)**.
- The DT spectrum is periodic with period N in k (only N independent coefficients).
- Properties mirror the CT series: linearity, shift, modulation, and conjugate symmetry for real signals.
**Exam tip:** Note the key difference from CT: the DTFS is a finite sum with a periodic spectrum.

## Discrete-time Fourier transform (DTFT)
For aperiodic DT signals:
**X(e^(j omega)) = sum_{n=-inf}^{inf} x[n] e^(-j omega n)**, and **x[n] = (1/2 pi) integral over 2 pi X(e^(j omega)) e^(j omega n) d omega**.
- **Convergence:** absolutely summable signals converge uniformly; finite-energy signals converge in the energy sense; the transformed spectrum is periodic with period 2 pi.
- Standard pairs: delta[n] <-> 1; a^n u[n] (|a| < 1) <-> 1/(1 - a e^(-j omega)); u[n] <-> 1/(1 - e^(-j omega)) + pi delta(omega) (generalised); rectangular pulse <-> Dirichlet kernel (periodic sinc).
- Properties: linearity, time shift, frequency shift, convolution (x * h <-> X H), Parseval, and periodicity.
**Exam tip:** Remember the spectrum is always periodic for DT signals - examiners test this contrast with CT.

## Z transform
**X(z) = sum_{n=-inf}^{inf} x[n] z^(-n)**, with z = r e^(j omega) and inverse x[n] = (1/2 pi j) contour integral X(z) z^(n-1) dz.
- **ROC:** an annulus in the z-plane, bounded by poles; right-sided sequences: |z| > r_max; left-sided: |z| < r_min; two-sided: strip r1 < |z| < r2.
- Standard pairs: delta[n] <-> 1 (all z); u[n] <-> 1/(1 - z^-1), |z| > 1; a^n u[n] <-> 1/(1 - a z^-1), |z| > |a|; -a^n u[-n-1] <-> 1/(1 - a z^-1), |z| < |a|.
- **Properties (proof not needed):** linearity, time shift (multiply by z^-k), scaling, convolution, differentiation, initial/final value theorem.
- **Inverse transform methods:** partial fractions with the ROC deciding the sequence type; long division; contour integration.
**Exam tip:** Partial-fraction inversion plus ROC reasoning is the standard numerical question.

## Relation between DTFT and Z transform
- X(e^(j omega)) = X(z) evaluated at z = e^(j omega), provided the ROC includes the unit circle.
- ROC includes |z| = 1 iff the sequence is absolutely summable (and an LTI system is stable).
- A pole inside the unit circle with right-sided ROC gives a decaying (stable) sequence; outside gives growth.

## Quick self-check
1. State the sampling theorem. - A band-limited signal can be reconstructed exactly if sampled above twice its highest frequency.
2. What causes aliasing and how is it prevented? - Sampling below the Nyquist rate; prevent with an anti-aliasing lowpass filter before sampling.
3. What is the ROC of the Z transform of a^n u[n]? - |z| > |a|.
