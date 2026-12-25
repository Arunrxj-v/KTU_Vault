# Signals and Systems (ECT204) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module moves from time to frequency domain for continuous-time signals. It develops the exponential Fourier series for periodic signals, the Fourier transform (with convergence and the Gibbs phenomenon), the properties and inverse transform, and the bilateral Laplace transform with its region of convergence and its relation to the Fourier transform.

## Continuous-time Fourier series (CTFS)
A periodic signal of period T0 with fundamental frequency ω0 = 2π/T0 is written as

x(t) = Σ_{k=−∞}^{∞} a_k e^{jkω0t},   a_k = (1/T0) ∫_{T0} x(t) e^{−jkω0t} dt

- a0 equals the average value of x(t).
- For real x(t), a_{−k} = a_k*, so the series is real.
- Parseval: average power = Σ |a_k|².
- Example: square wave (amplitude ±A) has a_k = 0 for even k and a_k = 2A/(jkπ) for odd k.

**Exam tip:** For a rectangular pulse train of width τ, the coefficient envelope is a sinc, a_k = (Aτ/T0) sinc(kτ/T0), which is a standard exam result.

## Continuous-time Fourier transform (CTFT)
X(jω) = ∫_{−∞}^{∞} x(t) e^{−jωt} dt,   x(t) = (1/2π) ∫_{−∞}^{∞} X(jω) e^{jωt} dω

Convergence: sufficient (Dirichlet) conditions are absolute integrability, a finite number of maxima and minima, and a finite number of discontinuities in any finite interval. At a jump, the inverse transform converges to the midpoint.

**Gibbs phenomenon:** truncating the series/transform near a discontinuity produces ripple whose overshoot (~9% of the jump) does not vanish as more terms are added; it only narrows.

## Standard transform pairs
- δ(t) ↔ 1; 1 ↔ 2πδ(ω)
- e^{−at}u(t) ↔ 1/(a + jω), a > 0
- rect(t/τ) ↔ τ sinc(ωτ/2)
- cos(ω0t) ↔ π[δ(ω − ω0) + δ(ω + ω0)]
- u(t) ↔ 1/(jω) + πδ(ω)

## Properties of the CTFT
Linearity; time shift x(t − t0) ↔ e^{−jωt0}X(jω); frequency shift; time scaling x(at) ↔ (1/|a|)X(jω/a); convolution x * h ↔ X·H; multiplication ↔ convolution in frequency; differentiation jωX(jω); duality; Parseval's energy theorem.

**Exam tip:** The convolution property turns LTI analysis into multiplication, which is the foundation of the transfer function in Module 4.

## Bilateral Laplace transform and ROC
X(s) = ∫_{−∞}^{∞} x(t) e^{−st} dt,  s = σ + jω

The region of convergence (ROC) is the set of s for which the integral converges. Rules:
- Right-sided signal: ROC is Re(s) > σmax (right of the rightmost pole).
- Left-sided signal: ROC is Re(s) < σmin.
- Two-sided signal: a vertical strip between poles.
- Finite-duration signal: the whole s-plane (possibly excluding z = 0 or ∞).

Example: e^{−at}u(t) ↔ 1/(s + a), ROC Re(s) > −a; −e^{−at}u(−t) ↔ 1/(s + a), ROC Re(s) < −a.

**Relation to Fourier transform:** X(jω) = X(s)|_{s=jω} only when the ROC includes the jω axis. If the ROC excludes the axis, the signal has no ordinary Fourier transform.

## Quick self-check
1. State the ROC for x(t) = e^{−2t}u(t). Re(s) > −2.
2. Why does the Gibbs overshoot not disappear? Because the truncated sum converges in the mean-square sense, not uniformly at a discontinuity.
3. When does the CTFT equal the Laplace transform evaluated at s = jω? When the ROC contains the imaginary axis.
