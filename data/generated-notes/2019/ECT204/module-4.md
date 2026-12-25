# Signals and Systems (ECT204) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module applies the transforms of Modules 2 and 3 to the analysis of LTI systems. It introduces the transfer function and the frequency, magnitude, and phase responses, then analyses continuous-time systems with Laplace and Fourier transforms and discrete-time systems with DTFT and Z transforms, ending with stability and causality tests.

## Transfer function and frequency response
For a system with input x and output y:

- CT: H(s) = Y(s)/X(s), a ratio of polynomials in s.
- DT: H(z) = Y(z)/X(z), a ratio of polynomials in z (or z⁻¹).

The frequency response is the transfer function evaluated on the stability boundary:

H(jω) = H(s)|_{s=jω};   H(e^{jω}) = H(z)|_{z=e^{jω}}

The magnitude response |H| (often in dB, 20 log10|H|) shapes the amplitude of each frequency component, and the phase response ∠H shifts it. Poles and zeros determine both: a zero near the unit circle / jω axis notches those frequencies, while a pole near it emphasizes them.

**Exam tip:** For a first-order lowpass H(s) = ωc/(s + ωc), the cutoff is ωc and the response rolls off at −20 dB/decade per pole.

## Analysis of continuous-time LTI systems
Given an input and H(s), the response is

Y(s) = H(s) X(s),   y(t) = L⁻¹{Y(s)}

using partial fractions and the ROC to pick the causal or anti-causal part. With the CTFT, Y(jω) = H(jω)X(jω) for inputs with Fourier transforms. Zero-input response (from initial conditions) and zero-state response (from the input) can be separated when using the unilateral transform.

Example: x(t) = e^{−t}u(t), h(t) = e^{−2t}u(t) ⇒ Y(s) = 1/((s+1)(s+2)) ⇒ y(t) = (e^{−t} − e^{−2t})u(t).

## Analysis of discrete-time LTI systems
Y(z) = H(z)X(z),   y[n] = Z⁻¹{Y(z)}

and Y(e^{jω}) = H(e^{jω})X(e^{jω}) for the DTFT. The same partial-fraction technique applies, with ROC deciding between right- and left-sided sequences.

Example: x[n] = u[n], h[n] = a^n u[n] ⇒ Y(z) = 1/((1 − z⁻¹)(1 − a z⁻¹)) ⇒ y[n] = ((1 − a^{n+1})/(1 − a))u[n].

## Stability and causality using the Z transform
- Causal: the ROC is outside the outermost pole (including infinity).
- Stable: the ROC includes the unit circle.
- Causal and stable: all poles lie strictly inside the unit circle.

For continuous time, replace the unit circle by the jω axis and "inside" by the left half s-plane:
- Causal and stable CT system ⇔ all poles in Re(s) < 0.

**Exam tip:** A pole exactly on the unit circle (or jω axis) gives marginal behaviour, at best; a double pole there is unstable. A pole outside the circle is unstable if the system is causal.

## Quick self-check
1. What does the ROC containing the unit circle guarantee? BIBO stability.
2. Where must the poles lie for a causal stable discrete system? Strictly inside the unit circle.
3. How do you get y(t) from H(s) and X(s)? Multiply and apply the inverse Laplace transform, using the ROC to choose the correct time behaviour.
