# CIRCUITS & NETWORKS (EET201) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module applies the Laplace transform to the transient analysis of first- and second-order circuits. It covers RL and RC transients with DC excitation and initial conditions, the natural/forced decomposition and time constant, the damping cases of a series RLC circuit, and sinusoidal-excited RL/RC circuits with zero initial conditions.

## Laplace transform review and s-domain circuits
The Laplace transform converts time-domain differential equations into algebraic equations in s, which are solved and inverted back.
- Standard pairs: 1 ↔ 1/s, e^(-at) ↔ 1/(s+a), sin ωt ↔ ω/(s² + ω²).
- Element models: R stays R; L becomes sL in series with a source Li(0); C becomes 1/(sC) in series with v(0)/s.
- Initial conditions therefore enter automatically as sources - no separate evaluation of constants is needed.
**Exam tip:** Write the initial inductor-current and capacitor-voltage sources with correct polarity before applying mesh or nodal analysis in the s-domain.

## RL and RC transients with DC excitation
For a first-order circuit the complete response is x(t) = x(∞) + [x(0) - x(∞)]e^(-t/τ).
- Series RL: τ = L/R; series RC: τ = RC.
- x(0) is the value just after switching, using continuity of inductor current and capacitor voltage; x(∞) is the steady-state value.
- After about five time constants the transient is within roughly 1% of its final value.
**Exam tip:** Inductor current and capacitor voltage cannot change instantaneously; resistor and inductor voltages can.

## Natural response and forced response
The complete response splits into natural (source-free) and forced (particular) parts.
- Natural response: transient determined by the circuit's own poles, decaying with time constant τ.
- Forced response: steady-state response driven by the source - constant for DC, sinusoidal for AC.
- With zero initial conditions only the source excites the natural part; an initial condition adds the contribution of stored energy.
**Exam tip:** For a DC source, the forced response is simply the final steady state - often easier than solving the particular solution from scratch.

## Series RLC transient with DC excitation and damping
A series RLC circuit with DC excitation has the characteristic equation s² + (R/L)s + 1/(LC) = 0.
- α = R/(2L) is the damping factor and ω0 = 1/√(LC) the undamped natural frequency.
- **Overdamped** (α > ω0): two distinct real roots, slow monotonic response.
- **Critically damped** (α = ω0): repeated real roots, fastest response without oscillation.
- **Underdamped** (α < ω0): complex conjugate roots, decaying oscillation at ωd = √(ω0² - α²).
- **Undamped** (α = 0, R = 0): purely imaginary roots, sustained oscillation.
**Exam tip:** Identify the damping case from the discriminant before inverting the Laplace transform.

## RL and RC circuits with sinusoidal excitation
With zero initial conditions, v(t) = Vm sin ωt transforms to Vmω/(s² + ω²).
- The response contains the forced sinusoidal term at ω plus a decaying natural exponential term.
- The sinusoidal steady-state part matches the phasor solution; the transient decays with τ = L/R or RC.
- The complete solution follows by partial fractions and inverse Laplace transform.
**Exam tip:** With zero initial conditions, omit the initial-condition sources in the s-domain model to reduce algebra.

## Quick self-check
1. What is τ for a series RL circuit with L = 2 H and R = 4 Ω? - τ = L/R = 0.5 s.
2. What damping results when R = 0 in a series RLC circuit? - Undamped, with sustained oscillation.
3. What does an initial capacitor voltage become in the s-domain? - A source v(0)/s in series with 1/(sC).
