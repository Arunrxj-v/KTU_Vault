# NETWORK THEORY (ECT205) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
The Laplace transform turns the differential equations of a circuit into algebraic equations in the complex variable s. This module reviews transform pairs and the initial- and final-value theorems, shows how elements and initial conditions are modelled in the s-domain, and uses the result for transient analysis of RL, RC and RLC networks driven by impulse, step and sinusoidal inputs.

## Review of Laplace and Inverse Laplace Transforms
The one-sided transform is \(F(s)=\int_0^\infty f(t)e^{-st}dt\). Standard pairs include \(1\leftrightarrow1/s\), \(t\leftrightarrow1/s^2\), \(e^{-at}\leftrightarrow1/(s+a)\), \(\sin\omega t\leftrightarrow\omega/(s^2+\omega^2)\) and \(\cos\omega t\leftrightarrow s/(s^2+\omega^2)\).
- Linearity: \(af(t)+bg(t)\leftrightarrow aF(s)+bG(s)\).
- Differentiation: \(df/dt\leftrightarrow sF(s)-f(0^-)\).
- Integration: \(\int f\,dt\leftrightarrow F(s)/s\).
Inverse transforms are usually found by partial fractions and table lookup.

## Initial and Final Value Theorems
The initial value theorem is \(f(0^+)=\lim_{s\to\infty}sF(s)\). The final value theorem is \(f(\infty)=\lim_{s\to0}sF(s)\), valid only when all poles of \(sF(s)\) lie in the left half-plane, with at most a simple pole at the origin (no proof required).
**Exam tip:** If the circuit is undamped (poles on the imaginary axis) the final value theorem fails because the response oscillates forever.

## Transformation of Circuits into the s-Domain
Each element gets an s-domain model:
- Resistor: \(R\).
- Inductor: \(sL\) in series with a voltage source \(Li(0^-)\), or \(sL\) in parallel with a current source \(i(0^-)/s\).
- Capacitor: \(1/(sC)\) in series with a voltage source \(v(0^-)/s\), or in parallel with a current source \(Cv(0^-)\).
KVL and KCL are then applied to the transformed circuit exactly as in resistive networks.

## Transient Analysis of RL, RC and RLC Circuits
- RL step response: \(i(t)=\frac{V}{R}(1-e^{-Rt/L})\).
- RC step response: \(v_C(t)=V(1-e^{-t/RC})\).
- Series RLC: the denominator is \(s^2+\frac{R}{L}s+\frac{1}{LC}\); its roots decide overdamped, critically damped or underdamped behaviour, with damping ratio \(\zeta=\frac{R}{2}\sqrt{C/L}\).
For an impulse input the excitation is 1 instead of \(1/s\), so the response is the derivative of the step response. For a sinusoidal input use \(\omega/(s^2+\omega^2)\). Initial conditions appear as extra sources in the s-domain, so circuits with and without initial conditions are handled by the same procedure.

## Analysis with Transformed Impedance and Dependent Sources
Replace each element by its impedance \(Z(s)\), keep dependent sources with their controlling variables, write mesh or node equations in s, solve for the response transform, and inverse-transform. This handles circuits that would need much longer differential-equation solutions.

## Quick self-check
1. State the initial value theorem.
   *\(f(0^+)=\lim_{s\to\infty}sF(s)\).*
2. When is the final value theorem invalid?
   *When \(sF(s)\) has poles in the right half-plane or on the imaginary axis (other than a simple pole at the origin).*
3. What is the damping ratio of a series RLC circuit?
   *\(\zeta=\frac{R}{2}\sqrt{C/L}\).*
