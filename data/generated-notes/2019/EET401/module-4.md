# Advanced Control Systems (EET401) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Real systems are nonlinear, so stability must be analysed beyond eigenvalues. This module covers nonlinear phenomena, phase-plane analysis with singular points, and Lyapunov's direct method for nonlinear and linear systems.

## Types and characteristics of nonlinear systems
Nonlinearities include saturation, backlash, dead zone, stiction, relay and Coulomb friction. Characteristics: superposition fails, the response depends on amplitude, and new phenomena appear - **frequency entrainment** (oscillation locks to an input frequency), **jump resonance** (amplitude jumps as frequency varies in a nonlinear resonant system), and **limit cycles** (self-sustained oscillations).

## Phase plots and singular points
For a second-order system ẋ₁ = x₂, ẋ₂ = f(x₁, x₂), plot x₂ against x₁ - the phase portrait. A **singular point** is an equilibrium where both derivatives vanish. Classification by the linearised eigenvalues:
- **Node** (stable or unstable): real eigenvalues of the same sign.
- **Focus** (stable or unstable): complex conjugate eigenvalues.
- **Saddle point:** real eigenvalues of opposite sign.
- **Centre:** purely imaginary eigenvalues - sustained oscillation in the linear approximation.

## Stability definitions
- **Stability (Lyapunov sense):** trajectories stay arbitrarily close to the equilibrium for sufficiently small initial deviations.
- **Asymptotic stability:** trajectories converge to the equilibrium as t → ∞.
- **Instability:** at least one trajectory leaves.

## Isocline method for phase trajectories
Isoclines are curves of constant trajectory slope: dx₂/dx₁ = f(x₁, x₂)/x₂ = c. Draw isoclines for several values of c and sketch trajectories following the marked slopes. For linear systems the isoclines are straight lines through the origin; for nonlinear systems they curve, and closed trajectories reveal limit cycles.

## Lyapunov stability analysis
- **Lyapunov function V(x):** a positive-definite scalar function with V(0) = 0.
- **Direct method:** if V is positive definite and **V̇ = (∂V/∂x)·f(x) ≤ 0**, the origin is stable; if **V̇ < 0** for all x ≠ 0, it is asymptotically stable; if V̇ > 0, unstable.
- **For LTI systems ẋ = Ax:** take V = xᵀPx with P positive definite; then V̇ = xᵀ(AᵀP + PA)x. Choose Q positive definite and solve **AᵀP + PA = −Q** (the Lyapunov equation). The system is asymptotically stable iff the solution P is positive definite (equivalently, all eigenvalues of A have negative real parts).
- **Nonlinear systems:** find V by trial (energy functions, Krasovskii's method, variable gradient). One valid V proves stability; failing to find one proves nothing.

**Exam tip:** An energy-based V is usually quickest - kinetic plus potential energy for mechanical systems.

## Quick self-check
1. What is a limit cycle? - An isolated closed trajectory representing a sustained oscillation.
2. Eigenvalues of a saddle point? - Real eigenvalues with opposite signs.
3. Lyapunov equation for LTI stability? - AᵀP + PA = −Q with P, Q positive definite.
