# Control Engineering - II (IC302) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Digital controllers run on computers, so a continuous plant is controlled through sampling and reconstruction. This module covers the sampled-data control loop, discretisation of controllers, implementation issues, and an introduction to nonlinear systems.

## Sampled-data control loop

A digital control loop contains: plant G(s) → sampler → digital controller G_c(z) → zero-order hold → plant.

- The sampler converts the error signal to a sequence at period T.
- The ZOH reconstructs a piecewise-constant signal.
- The closed-loop pulse transfer function is G_c(z)G(z)/(1 + G_c(z)G(z)H(z)), where G(z) includes the ZOH.
- Sampling period choice: fast enough to capture the dynamics (rule of thumb 10-20 samples per fastest time constant), but not so fast that numerical precision or noise dominates.

## Discretisation of continuous controllers

Given G_c(s), obtain G_c(z) by:

- **Forward/backward difference:** s ≈ (z-1)/T or (z-1)/(Tz) - simple, distortion at high frequency.
- **Tustin (bilinear):** s ≈ (2/T)(z-1)/(z+1) - preserves stability, maps the imaginary axis onto the unit circle; frequency pre-warping corrects the compression near ω_s/2.
- **Impulse invariance:** match sampled impulse response - preserves time response but aliases.
- **Matched pole-zero:** map poles/zeros with z = e^{sT}.

**Exam tip:** For a PID, a common practical form is trapezoidal integral plus filtered derivative - mention the derivative filter as the anti-noise answer.

## Implementation issues

- **Aliasing:** pre-filter the analog signal with an anti-aliasing low-pass before sampling.
- **Quantisation and word length:** finite ADC resolution and finite-precision arithmetic add limit cycles or offset; choose adequate bits and scaling.
- **Computational delay:** one-sample delay is common in real controllers and should be included in the model.
- **Windup:** limit integrator state when the actuator saturates (anti-windup).
- **Noise:** differentiate only filtered signals.

## Introduction to nonlinear systems

- Nonlinearities: saturation, dead zone, backlash, relay, friction.
- Describing-function analysis approximates a limit cycle by replacing a nonlinear block with an equivalent gain for sinusoidal input.
- Phase-plane analysis plots x versus ẋ to show trajectories and multiple equilibria.
- Lyapunov's method: a positive-definite V(x) with negative-definite V̇ proves asymptotic stability.
- Practical approach: linearise around an operating point, then verify by simulation.

## Quick self-check

1. Which discretisation preserves stability? - Tustin (bilinear).
2. What is aliasing prevented by? - An anti-aliasing low-pass filter.
3. What causes integrator windup? - Actuator saturation while the integral keeps accumulating.
