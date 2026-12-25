# SIGNALS AND SYSTEMS (EC202) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module uses transforms to analyse LTI systems: transfer functions, frequency response (magnitude and phase), continuous-time analysis with Laplace and Fourier transforms, and discrete-time analysis with DTFT and Z transforms including stability and causality tests.

## Transfer function and frequency response
For an LTI system with impulse response h(t), the transfer function is **H(s) = L{h(t)}** (or H(z) = Z{h[n]} in discrete time), defined as the ratio of output to input transforms: H = Y/X.
- **Frequency response:** H(j omega) = H(s) at s = j omega (H(e^(j omega)) in DT) - the response to a sinusoid: x = A cos(omega t) gives y = A |H(j omega)| cos(omega t + angle H(j omega)).
- **Magnitude response |H|** gives gain (or attenuation) versus frequency; **phase response** gives the phase shift.
- For a rational H(s), zeros are roots of the numerator and poles of the denominator; pole locations shape the response (poles near the j omega axis cause resonance peaks).

## Analysis of continuous-time LTI systems using Laplace and Fourier transforms
- **Laplace method:** take L of the differential equation with initial conditions, Y(s) = H(s) X(s) + initial-condition terms; H(s) = Y(s)/X(s) with zero initial conditions; invert with partial fractions and the ROC.
- **Fourier method:** for stable systems with Fourier transforms, Y(j omega) = H(j omega) X(j omega); y(t) = inverse FT of the product (convolution in time).
- Example: dy/dt + a y = x gives H(s) = 1/(s + a), h(t) = e^(-a t)u(t), a stable lowpass for a > 0.
- **Stability:** an LTI system is BIBO stable iff the ROC of H(s) includes the j omega axis iff all poles lie in the left half-plane (for causal systems).
- **Causality:** h(t) = 0 for t < 0; in the Laplace domain the ROC is a right half-plane and the rational H(s) has no poles to the right of infinity (degree numerator <= degree denominator).
**Exam tip:** For a causal system, "all poles in the LHP" is both necessary and sufficient for stability - state it clearly.

## Analysis of discrete-time LTI systems using DTFT and Z transforms
- **Z-transform method:** H(z) = Y(z)/X(z); difference equations become algebraic equations in z^-1.
- **DTFT method:** Y(e^(j omega)) = H(e^(j omega)) X(e^(j omega)).
- Example: y[n] - 0.5 y[n-1] = x[n] gives H(z) = 1/(1 - 0.5 z^-1), ROC |z| > 0.5, h[n] = 0.5^n u[n].
- **Stability:** ROC includes the unit circle iff sum |h[n]| < infinity; for causal systems, all poles inside the unit circle.
- **Causality:** h[n] = 0 for n < 0; ROC is the exterior of a circle (|z| > r).
- Frequency response is evaluated on the unit circle: H(e^(j omega)) = H(z) at z = e^(j omega).
**Exam tip:** For causal DT systems, "all poles inside |z| = 1" replaces "LHP" - keep the two domains straight.

## Stability and causality using the Z transform
- Given H(z) and ROC: causal if ROC is |z| > r_max; stable if the ROC contains |z| = 1; both iff every pole satisfies |pk| < 1 for the causal case.
- Example: H(z) = 1/((z - 0.3)(z - 2)) with ROC |z| < 2 but > 0.3 contains the unit circle -> stable but non-causal; choosing |z| > 2 gives causal but unstable.
- Poles on the unit circle give marginal stability (bounded input can give unbounded output, e.g., integrator).
**Exam tip:** The same H(z) can be causal or not depending on ROC - always state the ROC to justify your conclusion.

## Quick self-check
1. Define the transfer function. - H = Y/X, the transform of the impulse response (ratio of output to input transforms for zero initial conditions).
2. How is frequency response obtained from H(s) or H(z)? - Evaluate at s = j omega or z = e^(j omega) when the ROC includes the axis/unit circle.
3. When is a causal system stable in the Z domain? - When all poles lie strictly inside the unit circle.
