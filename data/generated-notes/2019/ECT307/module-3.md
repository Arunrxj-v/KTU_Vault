# CONTROL SYSTEMS (ECT307) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module addresses stability and performance in both the s-plane and frequency domain: Routh-Hurwitz, root locus, Bode and Nyquist methods, and the design of P/PI/PID controllers and lead/lag compensators.

## Stability of Linear Control Systems
- BIBO stability: every bounded input produces a bounded output - equivalent to all closed-loop poles in the left half of the s-plane.
- Absolute stability: whether the system is stable at all. Relative stability: how far the poles are from the imaginary axis (margin).
- Routh-Hurwitz criterion: build the Routh array from the characteristic polynomial; the number of sign changes in the first column equals the number of right-half-plane poles.
- Special cases: a zero first element is replaced by a small ε; an all-zero row uses the auxiliary polynomial's derivative to continue.
- **Exam tip:** apply Routh's criterion to find the range of K for stability - a standard 9-mark problem.

## Root Locus Techniques
The root locus plots the closed-loop poles as the gain K varies from 0 to ∞ for 1 + KG(s)H(s) = 0.
- Angle condition: ∠G(s)H(s) = ±180°(2k + 1); magnitude condition: |KG(s)H(s)| = 1 - a point is on the locus if it satisfies the angle condition, with K from the magnitude.
- Construction rules: starts at open-loop poles (K = 0), ends at zeros or infinity (K → ∞); number of branches = number of poles; loci are symmetric about the real axis; segments exist on the real axis to the left of an odd number of poles/zeros; asymptote angles = (2k+1)180°/(n − m) and centroid σ = (Σp − Σz)/(n − m); breakaway points satisfy dK/ds = 0; crossing of the imaginary axis via Routh or s = jω substitution.
- Root locus reveals how K affects damping, speed and stability.
- **Exam tip:** sketch the locus with all rules labelled - examiners award marks per rule.

## Frequency Domain Analysis and Specifications
- Frequency domain specifications: resonant peak M_r, resonant frequency ω_r, bandwidth ω_b, cutoff frequency, gain and phase margins.
- For a second-order system: M_r = 1/(2ζ√(1−ζ²)), ω_r = ω_n√(1 − 2ζ²), and bandwidth increases as ζ falls.
- Relative stability is measured by gain margin (GM) and phase margin (PM).
- Gain crossover frequency ω_gc: |G(jω_gc)| = 1; phase crossover ω_pc: ∠G(jω_pc) = −180°.
- Gain margin: GM = −20 log₁₀|G(jω_pc)| dB; phase margin: PM = 180° + ∠G(jω_gc).
- For good transient response PM is typically 30°-60° and GM > 6 dB.

## Bode Plot and Nyquist Stability Criterion
- Bode plot: magnitude (dB) and phase vs log ω, drawn from standard factors - constant K, integrators (1/s), differentiators (s), first-order poles/zeros (1 + s/ω_c), quadratic pairs under poles.
- Asymptotes have slopes in multiples of ±20 dB/decade; corner frequencies occur at pole/zero values.
- Nyquist criterion: Z = N + P, where Z = closed-loop poles in the RHP, P = open-loop RHP poles, N = net encirclements of −1 + j0 (clockwise positive). For stability with P = 0, the Nyquist plot must not encircle −1.
- Nyquist plot is the polar plot of G(jω) over −∞ < ω < ∞, with the mirror image for negative frequencies.
- **Exam tip:** construct a Bode plot from the transfer function and read off GM and PM.

## P, PI and PID Controllers
- P: G_c = K_p - reduces error but leaves offset; increases speed but may destabilize.
- PI: G_c = K_p(1 + 1/(T_i s)) - eliminates steady-state error for step inputs; adds a pole at origin and lowers phase margin.
- PID: G_c = K_p(1 + 1/(T_i s) + T_d s) - combines fast response, zero offset and damping; derivative term improves stability but amplifies noise.
- Ziegler-Nichols tuning (open/closed-loop methods) is a standard practical approach.

## Design of Compensators
- Need: modify the open-loop response to meet stability and transient specifications.
- Lead compensator: G_c = (1 + αTs)/(1 + Ts), α > 1 - adds phase lead near the corner, improves phase margin and speed.
- Lag compensator: G_c = (1 + Ts)/(1 + βTs), β > 1 - attenuates high frequency, improves steady-state accuracy at some bandwidth cost.
- Design using Bode plots follows these steps: determine K for the required error, evaluate PM of the uncompensated system, compute the needed phase lead, choose α from the lead angle, place the corner frequencies around ω_gc, then verify GM/PM.
- **Exam tip:** memorize the lead design steps and show the Bode plot before and after compensation.

## Quick self-check
1. How many RHP poles does a system have if the first column of the Routh array shows two sign changes? - Two.
2. What is the phase margin? - PM = 180° + ∠G(jω_gc) at the gain crossover frequency.
3. Why does a PI controller eliminate offset? - The integrator gives infinite DC gain, forcing zero steady-state error for a step.
