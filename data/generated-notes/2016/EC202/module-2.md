# SIGNALS AND SYSTEMS (EC202) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module represents continuous-time signals in the frequency domain using the Fourier series, Fourier transform and bilateral Laplace transform. It covers convergence issues, transform properties and the region of convergence, and links Laplace and Fourier representations.

## Continuous-time Fourier series
A periodic CT signal x(t) with period T can be expanded as a sum of harmonically related exponentials:
**x(t) = sum_{k=-inf}^{inf} c_k e^(j k omega0 t)**, with **c_k = (1/T) integral over one period x(t) e^(-j k omega0 t) dt**, and omega0 = 2 pi/T.
- Exponential series is the compact form; trigonometric series separates cos and sin terms.
- c_k are the harmonic (spectral) coefficients; |c_k| is the magnitude spectrum and angle(c_k) the phase spectrum.
- For real x(t), c_-k = conjugate(c_k) (conjugate symmetry).
- Parseval: average power = sum |c_k|^2.
**Exam tip:** For a square wave of amplitude A and duty cycle, the coefficients follow sinc - a standard derivation.

## Continuous-time Fourier transform
For aperiodic signals:
**X(j omega) = integral x(t) e^(-j omega t) dt**, and **x(t) = (1/2 pi) integral X(j omega) e^(j omega t) d omega**.
- **Convergence:** Dirichlet conditions - absolutely integrable, finite maxima/minima and discontinuities in a finite interval. At a discontinuity the inverse transform converges to the midpoint.
- **Gibbs phenomenon:** truncating the series/transform produces overshoot (about 9% of the jump) near discontinuities that does not vanish as more terms are added.
- Standard pairs: rectangular pulse <-> A tau sinc(omega tau/2); delta(t) <-> 1; e^(-a t) u(t) <-> 1/(a + j omega); cos(omega0 t) <-> pi[delta(omega - omega0) + delta(omega + omega0)].

## Properties of the CT Fourier transform
- Linearity: a x1 + b x2 <-> a X1 + b X2.
- Time shift: x(t - t0) <-> X(j omega) e^(-j omega t0).
- Frequency shift: x(t) e^(j omega0 t) <-> X(j(omega - omega0)).
- Time scaling: x(at) <-> (1/|a|) X(j omega/a).
- Duality, differentiation (d x/dt <-> j omega X), integration, convolution (x * h <-> X H), multiplication.
- Parseval: integral |x(t)|^2 dt = (1/2 pi) integral |X(j omega)|^2 d omega.
**Exam tip:** Use the properties rather than recomputing integrals - e.g., a shifted pulse is a sinc multiplied by a phase factor.

## Bilateral Laplace transform
**X(s) = integral_{-inf}^{inf} x(t) e^(-s t) dt**, with s = sigma + j omega, and inverse **x(t) = (1/2 pi j) integral X(s) e^(s t) ds** along a contour in the ROC.
- **ROC (region of convergence):** the set of s where the integral converges; properties: strips in the s-plane, bounded by poles, no poles inside it.
- Right-sided signals have ROC to the right of the rightmost pole; left-sided to the left; two-sided signals have a strip; finite-duration signals have the whole plane (possibly except 0 or infinity).
- Example: e^(-a t) u(t) <-> 1/(s + a), ROC Re(s) > -a.
**Exam tip:** Always state the ROC with the transform - the same X(s) corresponds to different signals depending on ROC.

## Relation between Laplace and Fourier transforms
- X(j omega) = X(s) evaluated at s = j omega, provided j omega lies in the ROC (i.e., ROC includes the imaginary axis).
- If the ROC includes the j omega axis, the Fourier transform exists and the system is stable; if not, the Laplace transform still exists but the Fourier transform does not converge.
- Example: u(t) has Laplace 1/s, ROC Re(s) > 0, which excludes the j omega axis; its Fourier transform exists only in the generalised sense: pi delta(omega) + 1/(j omega).
**Exam tip:** Stability of an LTI system = ROC includes the j omega axis - the crucial exam link.

## Quick self-check
1. Write the exponential Fourier series pair. - x(t) = sum c_k e^(j k omega0 t), c_k = (1/T) integral x(t) e^(-j k omega0 t) dt.
2. What is the Gibbs phenomenon? - Persistent overshoot near discontinuities when a Fourier representation is truncated.
3. How do Laplace and Fourier transforms relate? - Fourier is Laplace evaluated at s = j omega when the ROC includes the imaginary axis.
