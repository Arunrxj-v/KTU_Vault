# Signals and Systems (EET305) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module characterises signals and systems in the frequency domain. It covers the Fourier transform, its existence and properties, the concept of frequency response and its relation to Fourier series, a review of Laplace transforms, differential-equation and transfer-function representations of LTI systems, and mathematical modelling of electrical and mechanical systems with force-voltage and force-current analogies.

## Continuous-time Fourier transform
The Fourier transform represents aperiodic signals as a continuum of frequencies:
X(jω) = ∫ x(t)e^(−jωt)dt, with inverse x(t) = (1/2π)∫ X(jω)e^(jωt)dω.

Existence (Dirichlet-type conditions): x(t) is absolutely integrable (∫|x|dt < ∞) and has finite discontinuities; in general, the transform exists in the limit sense for finite-energy signals.

Properties: linearity, time shift (e^(−jωt₀)), frequency shift, scaling, differentiation (jω), convolution in time ↔ multiplication in frequency, Parseval's theorem (energy preservation).

Tiny example: x(t) = e^(−at)u(t), a > 0 gives X(jω) = 1/(a + jω).

**Exam tip:** Memorise the transform pairs (rect ↔ sinc, impulse ↔ 1, exponential) and the convolution property - most short questions come from these.

## Frequency response and Fourier series
- For an LTI system with impulse response h(t), Y(jω) = H(jω)X(jω), where H(jω) is the frequency response: the system's gain and phase at each frequency.
- Fourier series applies to periodic signals: x(t) = Σ cₙe^(jnω₀t); it gives a discrete line spectrum, whereas the Fourier transform gives a continuous spectrum for aperiodic signals.
- Significance: frequency response tells us how a system filters each frequency (low-pass, high-pass, band-pass), and the Fourier transform turns convolution into multiplication - the basis of filter design.

## Laplace transform review and transfer function
- Two-sided Laplace: X(s) = ∫ x(t)e^(−st)dt with ROC; replaces jω by the complex s = σ + jω.
- Properties mirror the Fourier transform; differentiation multiplies by s.
- Transfer function: for a linear differential equation with zero initial conditions, H(s) = Y(s)/X(s) = N(s)/D(s).
- Poles (roots of D) and zeros (roots of N); stability requires all poles in the left half-plane.
- Fourier transform is the Laplace transform evaluated on the jω-axis when the ROC includes it.

## Differential equation representation of LTI systems
A CT LTI system is often described by:
aₙ dⁿy/dtⁿ + ... + a₀y = bₘ dᵐx/dtᵐ + ... + b₀x.
Taking Laplace transforms gives H(s) = (bₘsᵐ + ... + b₀)/(aₙsⁿ + ... + a₀). The characteristic equation is D(s) = 0; its roots determine natural response modes. The total response decomposes into zero-input (initial conditions) and zero-state (forced by input) parts.

## Modelling of LTI systems and analogies
- Electrical: RLC networks using Kirchhoff's laws; inductor V = L di/dt, capacitor i = C dv/dt.
- Translational mechanical: mass m ẍ = ΣF, spring kx, damper bẋ.
- Rotational: J θ̈ = ΣT, torsional spring kθ, damper bθ̇.
- DC servo motor: armature circuit V = R_a i + L_a di/dt + K_b θ̇; torque T = K_t i; mechanical J θ̈ + bθ̇ = T.
- Force-voltage analogy: force ↔ voltage, velocity ↔ current, mass ↔ inductance, damper ↔ resistance, spring ↔ 1/capacitance. Force-current analogy: force ↔ current, velocity ↔ voltage, mass ↔ capacitance, damper ↔ 1/resistance, spring ↔ inductance.
**Exam tip:** Draw the analogous RLC network and show the equations match term by term - it is worth most of the marks.

## Quick self-check
1. What is the Fourier transform of δ(t)? - 1 (all frequencies equally).
2. Under what condition does the Fourier transform equal H(jω) from the Laplace transform? - When the ROC of H(s) includes the jω-axis (stable system).
3. In the force-voltage analogy, what corresponds to a dashpot? - A resistor.
