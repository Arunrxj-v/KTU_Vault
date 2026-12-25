# Advanced Control Theory (EE304) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers phase-plane analysis of nonlinear systems and linear systems with static nonlinearities, the classification of singular points, definitions of stability, and Lyapunov's direct method for continuous-time linear and nonlinear systems.

## Phase-plane concepts
- For a second-order autonomous system ẋ1 = f1(x1,x2), ẋ2 = f2(x1,x2), the phase plane is the x1–x2 plane, and a trajectory is a solution curve with slope dx2/dx1 = f2/f1.
- Construction uses isoclines (lines of constant slope), the delta method and Lienard's construction; for the linear system ẋ = A x the trajectories follow from the eigenvalues.
- For a linear system with a static nonlinearity, e.g., ẍ + f(ẋ) + g(x) = 0, the slope depends only on x and ẋ, and a saturating or relay element changes the trajectory qualitatively.

## Singular points and classification
- Singular points are equilibria where f1 = f2 = 0; the system is linearised about each point using the Jacobian.
- The eigenvalues of the Jacobian classify the equilibrium:
  - real, same sign: **node** (stable if negative, unstable if positive)
  - real, opposite sign: **saddle point** (unstable)
  - complex conjugate: **focus** (stable spiral if the real part is negative, unstable if positive)
  - purely imaginary: **centre** (marginally stable, closed orbits)
- Higher-order and nonlinear cases can also have limit cycles, not just equilibria.

## Stability definitions
- **Stability (Lyapunov):** for every ε > 0 there is δ > 0 such that ||x(0)|| < δ ⇒ ||x(t)|| < ε for all t ≥ 0.
- **Asymptotic stability:** stability plus x(t) → 0 as t → ∞ (attractivity).
- **Instability:** not stable; some initial state arbitrarily close to the origin diverges.
- Variants include asymptotic stability in the large (global), exponential stability and uniform stability.

## Lyapunov's direct method
- Let V(x) be a scalar function with V(0) = 0 and V(x) > 0 for x ≠ 0 (positive definite), with continuous partial derivatives.
- Compute V̇ along the trajectories: V̇ = (∂V/∂x)·f(x).
- If V̇ ≤ 0, the origin is stable; if V̇ < 0 (negative definite), it is asymptotically stable; if V̇ > 0, it is unstable. If V is radially unbounded and V̇ < 0 globally, the system is globally asymptotically stable.
- The method gives sufficient conditions; a failed V does not prove instability (except with additional Chetaev-type arguments).

## Linear systems
- For ẋ = A x, choose V = x^T P x with P positive definite; then V̇ = x^T(A^T P + P A)x.
- A is stable iff for every positive definite Q there is a positive definite P solving the Lyapunov equation A^T P + P A = −Q.
- This is necessary and sufficient for linear systems; for nonlinear systems it is only sufficient and gives a local or global estimate of the domain of attraction.

**Exam tip:** For a nonlinear example, pick V = ½x1² + ½x2², compute V̇ and show negative definiteness; state the global condition when V is radially unbounded.

## Quick self-check
1. Classify an equilibrium with real eigenvalues of opposite sign. — A saddle point.
2. Define asymptotic stability. — Stability plus convergence to the equilibrium as t → ∞.
3. What does the Lyapunov equation A^T P + P A = −Q test? — Stability of the linear system, with P positive definite for a positive definite Q.
