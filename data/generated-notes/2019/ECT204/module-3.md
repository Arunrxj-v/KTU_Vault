# Signals and Systems (ECT204) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module connects continuous-time and discrete-time worlds. It covers sampling, the sampling theorem, Nyquist criteria and aliasing, then the frequency-domain tools for discrete-time signals: the discrete-time Fourier series (DTFS), the discrete-time Fourier transform (DTFT), and the Z transform, including its ROC and relation to the DTFT.

## Sampling of continuous-time signals
An ideal sampler multiplies x(t) by an impulse train of period Ts:

x_s(t) = x(t) · Σ δ(t − nTs)

In frequency, X_s(jω) = (1/Ts) Σ_k X(j(ω − kωs)), with ωs = 2πfs. The spectrum of x(t) is replicated every fs.

**Sampling theorem:** A lowpass signal bandlimited to fm can be reconstructed exactly if fs > 2fm. The Nyquist rate is 2fm and the Nyquist interval is 1/(2fm).

**Aliasing:** If fs < 2fm, neighbouring replicas overlap and high frequencies appear as low ones. Example: sampling cos(2π·10t) at fs = 12 Hz gives an apparent frequency of 2 Hz.

Reconstruction: ideal lowpass filter with cutoff fs/2, giving the sinc interpolation x(t) = Σ x[n] sinc((t − nTs)/Ts).

**Exam tip:** Practical anti-aliasing filters must cut off before fs/2, and the sample-and-hold introduces a small amplitude droop.

## Discrete-time Fourier series (DTFS)
For an N-periodic sequence:

x[n] = Σ_{k=<N>} a_k e^{jk(2π/N)n},   a_k = (1/N) Σ_{n=<N>} x[n] e^{−jk(2π/N)n}

The coefficients a_k are periodic in k with period N, and there are only N distinct harmonics.

## Discrete-time Fourier transform (DTFT)
X(e^{jω}) = Σ_{n=−∞}^{∞} x[n] e^{−jωn},   x[n] = (1/2π) ∫_{2π} X(e^{jω}) e^{jωn} dω

- X(e^{jω}) is always 2π-periodic in ω.
- Uniform convergence holds when x[n] is absolutely summable; finite-energy signals converge in mean square.
- Pairs: δ[n] ↔ 1; a^n u[n] ↔ 1/(1 − a e^{−jω}), |a| < 1; rect in n ↔ Dirichlet kernel.
- Properties: periodicity, time shift (linear phase), convolution (product), multiplication (periodic convolution), Parseval, symmetry for real sequences.

## Z transform
X(z) = Σ_{n=−∞}^{∞} x[n] z^{−n}, with z a complex variable.

ROC rules mirror those of the Laplace transform: right-sided sequences have ROC outside the outermost pole, left-sided inside the innermost, two-sided sequences an annulus, and finite-length sequences the whole plane except possibly 0 or ∞.

Example: a^n u[n] ↔ 1/(1 − a z^{−1}), ROC |z| > |a|.

Properties (proofs not required): linearity, time shift, scaling in z, convolution (product of transforms), differentiation. Inverse transform by partial fractions (with ROC deciding right- or left-sided terms) or power-series division.

**Relation DTFT–Z:** X(e^{jω}) = X(z)|_{z=e^{jω}} when the ROC includes the unit circle.

## Quick self-check
1. What is the Nyquist rate for a signal with fm = 4 kHz? 8 kHz.
2. Over what range is the DTFT periodic? ω with period 2π.
3. For what ROC does a Z transform equal the DTFT? When the ROC includes the unit circle, |z| = 1.
