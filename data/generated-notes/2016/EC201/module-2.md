# NETWORK THEORY (EC201) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
The Laplace transform turns differential circuit equations into algebraic equations in the complex variable s, which are solved and inverse-transformed back to the time domain. It handles initial conditions naturally and covers RL, RC and RLC transients for impulse, step and sinusoidal inputs.

## Laplace and inverse Laplace transforms
- Definition: F(s) = ∫₀^∞ f(t) e^(−st) dt.
- Standard pairs: 1 ↔ 1/s; e^(−at) ↔ 1/(s+a); sin ωt ↔ ω/(s²+ω²); cos ωt ↔ s/(s²+ω²); δ(t) ↔ 1.
- Properties: linearity; derivative df/dt ↔ sF(s) − f(0⁻); integral ↔ F(s)/s; shift e^(−at)f(t) ↔ F(s+a).
- Inverse: partial fractions. For distinct poles, F(s) = Σ k_i/(s−p_i) gives f(t) = Σ k_i e^(p_i t).

## Initial and final value theorems
- Initial value: lim(t→0+) f(t) = lim(s→∞) sF(s).
- Final value: lim(t→∞) f(t) = lim(s→0) sF(s), valid only when all poles of sF(s) lie in the left half-plane (a simple pole at the origin is allowed).
- **Exam tip:** check stability before applying the final value theorem; applying it to an unstable response gives a wrong answer.

## s-domain circuit models
Replace each element by its transformed impedance and add initial-condition sources.
- R → R; L → sL in series with a source −L i(0⁻); C → 1/(sC) in series with V₀/s.
- Equivalent current-source forms: L → i(0⁻)/s in parallel; C → C v(0⁻) in parallel.
- Solve with mesh/node analysis or network theorems in s, then inverse-transform.
- Dependent sources remain controlled sources in the s-domain.

## Transient analysis of RL, RC and RLC circuits
For a first-order circuit with a step input: x(t) = x(∞) + [x(0) − x(∞)] e^(−t/τ), with τ = L/R or RC.
- RL: i(t) = (V/R)(1 − e^(−Rt/L)) for a step with zero initial current.
- RC: v_C(t) = V(1 − e^(−t/RC)).
- RLC: the denominator s² + (R/L)s + 1/(LC) gives roots that decide the case: overdamped (real distinct), critically damped (equal) or underdamped (complex conjugate).
- Impulse input gives the natural response scaled; sinusoidal input gives the steady-state sine plus transient terms.
- Example: series RLC with R = 2 Ω, L = 1 H, C = 1 F gives s² + 2s + 1 = 0, critically damped, v(t) = (A + Bt)e^(−t).

## Quick self-check
1. What is L{d²v/dt²} including initial conditions? - s²V(s) − s v(0⁻) − v'(0⁻).
2. When does the final value theorem fail? - When sF(s) has poles in the right half-plane or on the imaginary axis (other than a simple pole at the origin).
3. What is the time constant of an RC circuit? - τ = RC.
