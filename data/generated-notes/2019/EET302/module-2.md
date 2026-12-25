# LINEAR CONTROL SYSTEMS (EET302) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module analyses system performance in the time domain. It covers the response of first- and second-order systems to standard inputs, time-domain specifications, steady-state error, Routh stability, and the root locus. These techniques let an engineer predict transient behaviour and stability directly from the transfer function.

## Impulse and Step Responses of First-Order Systems
- First-order system G(s) = K/(Ts + 1); for a unit step, c(t) = K(1 − e^(−t/T)).
- Impulse response: c(t) = (K/T)e^(−t/T).
- Time constant T: the response reaches 63.2% of its final value in one T.
- Rise time (10–90%) ≈ 2.2T; settling time (2% band) ≈ 4T.

## Step Response of Second-Order Systems
- Standard form: G(s) = ωn²/(s² + 2ζωns + ωn²).
- Underdamped (0 < ζ < 1): damped oscillations at ωd = ωn√(1 − ζ²).
- Critically damped (ζ = 1): fastest non-oscillatory response.
- Overdamped (ζ > 1): slow, non-oscillatory response.
- Undamped (ζ = 0): sustained oscillation at ωn.

**Exam tip:** Sketch the four cases and explain how ζ changes overshoot.

## Pole Dominance for Higher-Order Systems
- The closed-loop pole pair nearest the imaginary axis dominates the transient response.
- Poles far to the left decay quickly and can be neglected; a zero near a pole cancels its effect.
- A higher-order system can then be approximated by a dominant second-order model.
- The approximation is justified when non-dominant poles have real parts at least five times larger.

## Time-Domain Specifications
- Delay time td: time to reach 50% of the final value.
- Rise time tr: time to go from 0 to 100% (or 10% to 90%).
- Peak time tp = π/ωd.
- Maximum overshoot Mp = e^(−πζ/√(1 − ζ²)) × 100%.
- Settling time ts ≈ 4/(ζωn) for a 2% tolerance.
- Steady-state error ess.

## Steady-State Error Analysis and Static Error Constants
- ess = lim(s→0) sE(s), with E(s) = R(s)/(1 + G(s)H(s)).
- Position constant Kp = lim(s→0) G(s)H(s); velocity constant Kv = lim(s→0) sG(s)H(s); acceleration constant Ka = lim(s→0) s²G(s)H(s).
- Type 0 system: finite error for a step, infinite for a ramp.
- Type 1: zero error for a step, finite for a ramp; Type 2: zero for a ramp, finite for a parabola.

**Exam tip:** Identify the system type from the number of integrators in the loop transfer function.

## Characteristic Equation and Routh Stability Criterion
- Characteristic equation: 1 + G(s)H(s) = 0.
- The Routh array is formed from the characteristic-polynomial coefficients; all first-column entries must be positive for stability.
- Special cases: a zero in the first column (replace it by ε) and a row of zeros (use the auxiliary equation).
- The number of sign changes in the first column equals the number of right-half-plane poles.

**Exam tip:** Count sign changes carefully; that count is exactly the number of unstable poles.

## Root Locus Technique
- The root locus is the path of the closed-loop poles as a parameter (usually K) varies from 0 to ∞.
- It starts at open-loop poles (K = 0) and ends at zeros or infinity (K → ∞); the number of branches equals the number of poles.
- A point on the real axis belongs to the locus if the number of poles and zeros to its right is odd.
- Asymptotes meet at σa = (Σp − Σz)/(n − m), at angles (2q + 1)180°/(n − m).
- Breakaway points satisfy dK/ds = 0; the locus is symmetric about the real axis.

## Stability Analysis Using Root Locus
- The system is stable for values of K for which all branches lie in the left half-plane.
- The crossing of the locus with the imaginary axis (via Routh or s = jω) gives the limiting K.
- The angle and magnitude criteria follow from 1 + G(s)H(s) = 0.

## Effect of Addition of Poles and Zeros
- Adding a pole pulls the locus toward the right half-plane and typically reduces stability.
- Adding a zero pulls the locus to the left, generally improving stability and speed.
- Extra poles add asymptotes and branches that may bend into the right half-plane.

## Effect of Positive Feedback on Root Locus
- Positive feedback uses 1 − G(s)H(s) = 0, giving the 0° root locus.
- Branches tend to move toward the right half-plane, making the system less stable.
- The angle criterion changes from 180° to 0°.

## Quick self-check
1. Peak time of a second-order system? → tp = π/ωd.
2. What does a Routh first-column sign change indicate? → A pole in the right half-plane.
3. Where does a root locus begin and end? → At open-loop poles (K = 0) and at zeros or infinity (K → ∞).
