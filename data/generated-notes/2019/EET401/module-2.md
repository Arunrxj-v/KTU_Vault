# Advanced Control Systems (EET401) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Once a system is in state-space form, its time response follows from the state transition matrix. This module covers the STM - properties and computation by Laplace transform and Cayley-Hamilton - transfer functions from state equations, the forced and autonomous response, and the discrete-time counterpart.

## State transition matrix and properties
For ẋ = Ax, the solution is x(t) = e^{At}x(0), where the **state transition matrix** is φ(t) = e^{At} = L⁻¹[(sI − A)⁻¹].
Properties:
- φ(0) = I.
- φ(t) is invertible, φ⁻¹(t) = φ(−t).
- φ(t₁ + t₂) = φ(t₁)φ(t₂) (semigroup property).
- dφ/dt = Aφ(t) = φ(t)A.

The complete response is **x(t) = φ(t)x(0) + ∫₀ᵗ φ(t−τ)Bu(τ)dτ**, with y = Cx + Du.

## Computation by Laplace transform and Cayley-Hamilton
- **Laplace:** compute (sI − A)⁻¹ and take the inverse Laplace transform term by term.
- **Cayley-Hamilton:** A satisfies its own characteristic equation, so for an n×n matrix e^{At} = Σ_{k=0}^{n−1} αk(t) Aᵏ, where the αk are found by solving e^{λᵢt} = Σ αk(t) λᵢᵏ at each eigenvalue (differentiating for repeated eigenvalues).

For 2×2: e^{At} = α₀I + α₁A, with α₀ and α₁ from e^{λ₁t} and e^{λ₂t}.

## Transfer function from state equations
Taking Laplace with zero initial conditions: sX(s) = AX(s) + BU(s), so X(s) = (sI − A)⁻¹BU(s), and:
**G(s) = C(sI − A)⁻¹B + D.**
This links state space to the classical transfer function; the poles are the eigenvalues of A.

## Solution of time-invariant systems
- **Autonomous (unforced):** x(t) = e^{At}x(0) - the free response, a combination of modes e^{λᵢt}.
- **Forced:** add the convolution integral - the zero-state response to the input.
- **Stability:** asymptotic stability requires every eigenvalue of A to have a negative real part.

## Discrete-time state space
For x[k+1] = Ad x[k] + Bd u[k], y[k] = Cd x[k] + Dd u[k]:
- Ad = e^{AT} and Bd = (∫₀ᵀ e^{Aτ}dτ) B, with T the sampling period.
- **Phase variable form** and **diagonal canonical form** are the discrete analogues.
- **Pulse transfer function:** G(z) = Cd(zI − Ad)⁻¹Bd + Dd.
- **State transition matrix:** φ[k] = Adᵏ = e^{AkT}; compute from eigenvalues (diagonal) or via the z-transform: φ[k] = Z⁻¹[(zI − Ad)⁻¹ z].

**Exam tip:** For second-order problems, compute (sI − A)⁻¹ carefully by adjoint over determinant - sign errors are the usual mistake.

## Quick self-check
1. Define the state transition matrix. - φ(t) = e^{At}, mapping the initial state to the state at time t for the autonomous system.
2. Transfer function from state space? - G(s) = C(sI − A)⁻¹B + D.
3. Statement of Cayley-Hamilton? - Every square matrix satisfies its own characteristic equation.
