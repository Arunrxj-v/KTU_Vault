# Network Theory (PCECT205) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module applies Laplace transforms to circuit transients: transform pairs and theorems, inverse transforms, s-domain circuit models with initial conditions, and the transient analysis of RL, RC and RLC networks.
## Laplace transforms of standard signals
- L{δ(t)} = 1; L{u(t)} = 1/s; L{t} = 1/s²; L{e^(−at)} = 1/(s + a).
- L{sin ωt} = ω/(s² + ω²); L{cos ωt} = s/(s² + ω²).
## Laplace transform theorems
- Linearity: L{af + bg} = aF(s) + bG(s).
- Differentiation: L{f'} = sF(s) − f(0); L{f''} = s²F(s) − s f(0) − f'(0).
- Integration: L{∫f dt} = F(s)/s.
- Shift: L{e^(at) f(t)} = F(s − a).
- Initial and final value theorems: f(0+) = lim s→∞ sF(s); f(∞) = lim s→0 sF(s) (when the limits exist).
## Inverse Laplace transforms
- Partial fraction decomposition: distinct real roots, repeated roots and complex roots.
- Example: 1/[(s+1)(s+2)] = 1/(s+1) − 1/(s+2) gives e^(−t) − e^(−2t).
## Solving differential equations
Transform the ODE, use initial conditions, solve algebraically for Y(s), then invert.
- This converts an initial-value problem into algebra in s.
## s-domain circuit transformation
- Resistor: V(s) = R I(s).
- Inductor: V(s) = sL I(s) − L i(0) → impedance sL with a series source −L i(0); or a parallel equivalent with i(0)/s.
- Capacitor: V(s) = I(s)/(sC) + v(0)/s → impedance 1/(sC) with a series source v(0)/s.
## Transient analysis of first-order circuits
- RL with DC source: i(t) = (V/R)(1 − e^(−Rt/L)) for zero initial current; time constant τ = L/R.
- RC charging: v_C(t) = V(1 − e^(−t/RC)); τ = RC.
- Impulse input gives a pure exponential decay; step input gives the charging response; sinusoidal input is solved via the phasor part plus the transient.
## Second-order RLC circuit
The series RLC equation: L d²i/dt² + R di/dt + i/C = dV/dt; characteristic roots satisfy s² + (R/L)s + 1/(LC) = 0.
- Damping ratio ζ = (R/2)√(C/L); ω₀ = 1/√(LC).
- ζ > 1 overdamped, ζ = 1 critically damped, ζ < 1 underdamped (damped oscillation).
## Low-pass and high-pass RC circuits
- Low-pass RC (output across C): H(s) = 1/(1 + sRC), cutoff ω_c = 1/RC.
- High-pass RC (output across R): H(s) = sRC/(1 + sRC).
**Exam tip:** always find initial conditions i(0), v_C(0) before transforming.
## Quick self-check
1. Time constant of an RL circuit? L/R.
2. L{e^(−3t)}? 1/(s + 3).
3. Damping condition for RLC oscillation? ζ < 1 (underdamped).
