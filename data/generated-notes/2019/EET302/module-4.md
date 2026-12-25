# LINEAR CONTROL SYSTEMS (EET302) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module presents the state-space approach to dynamic systems. It covers state-variable modelling, conversion between transfer-function and state equations, canonical forms, solutions of LTI systems using the state transition matrix, and controllability and observability. The approach extends naturally to multivariable and nonlinear systems in modern control.

## State Variables and State Equations
- State variables (x1, ..., xn) are the minimal set that, together with the inputs, completely determines future behaviour.
- State equations: ẋ = Ax + Bu; output equation: y = Cx + Du.
- A, B, C and D are the system, input, output and feedthrough matrices.
- The state vector is a point in state space; its trajectory describes the system evolution.

## State Variable Representation of Electrical Systems
- For an RLC circuit, choose capacitor voltage and inductor current as state variables.
- Write KVL/KCL as first-order differential equations and collect coefficients into A and B.
- Example (series RLC, input vi, output vc), x1 = vc, x2 = i: ẋ1 = x2/C; ẋ2 = −x1/L − (R/L)x2 + vi/L; y = x1.
- The matrices follow directly from the circuit equations.

**Exam tip:** The number of state variables equals the number of independent energy-storage elements.

## Relationship Between State Space and Transfer Function Models
- With zero initial conditions: Y(s) = [C(sI − A)⁻¹B + D]U(s).
- So G(s) = C(sI − A)⁻¹B + D, with denominator |sI − A| and numerator obtained from the adjoint.
- The eigenvalues of A are the poles of G(s), i.e. the roots of |sI − A| = 0.
- State-space models represent strictly proper (D = 0) or proper (D ≠ 0) systems.

## Controllable, Observable and Diagonal/Jordan Canonical Forms
- Controllable canonical form: companion matrices built from the characteristic-polynomial coefficients.
- Observable canonical form: the dual of controllable form (A → Aᵀ, B → Cᵀ, C → Bᵀ).
- Diagonal (parallel) form: for distinct eigenvalues, A is diagonal with the eigenvalues on its diagonal.
- Jordan form: repeated eigenvalues produce Jordan blocks; used when A is not diagonalisable.
- Canonical forms simplify analysis and controller/observer design.

## Similarity Transformation (Concept Only)
- A similarity transformation x = Pz with P nonsingular changes coordinates without changing input–output behaviour.
- Transformed matrices: Ã = P⁻¹AP, B̃ = P⁻¹B, C̃ = CP.
- Eigenvalues and the characteristic polynomial are invariant under the transformation.
- It converts a general model into a canonical form.

## Solution of LTI Systems
- Autonomous system ẋ = Ax: x(t) = e^(At)x(0).
- Forced system: x(t) = e^(At)x(0) + ∫0ᵗ e^(A(t−τ))Bu(τ)dτ.
- The matrix exponential e^(At) is the state transition matrix Φ(t).
- The Laplace transform gives the transfer relationship in the s-domain.

**Exam tip:** Distinguish the zero-input (natural) response from the zero-state (forced) response.

## State Transition Matrix
- Φ(t) = e^(At) satisfies Φ̇ = AΦ and Φ(0) = I.
- Properties: Φ(t1 + t2) = Φ(t1)Φ(t2) and Φ⁻¹(t) = Φ(−t).
- Laplace method: Φ(t) = L⁻¹[(sI − A)⁻¹].
- Cayley–Hamilton method: e^(At) = α0I + α1A + ... + αn−1A^(n−1), with coefficients from the eigenvalues.

## Controllability and Observability: Kalman's Test
- Controllability: inputs can drive the state to any value in finite time.
- Kalman controllability matrix Qc = [B AB A²B ... A^(n−1)B]; the system is controllable if rank(Qc) = n.
- Observability: the state can be determined from output measurements.
- Kalman observability matrix Qo = [C; CA; CA²; ...; CA^(n−1)]; observable if rank(Qo) = n.
- Controllability enables pole placement; observability enables observer design.

**Exam tip:** Compute the rank carefully; a full-rank square matrix means the property holds.

## Quick self-check
1. Write the state equations of an LTI system. → ẋ = Ax + Bu, y = Cx + Du.
2. How is the transfer function obtained from state space? → G(s) = C(sI − A)⁻¹B + D.
3. State Kalman's controllability condition. → rank[B AB ... A^(n−1)B] = n.
