# CONTROL SYSTEMS (ECT307) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module presents the state-space approach: representing a system by state variables and first-order equations, finding its transfer function, solving the state equations via the state transition matrix, and testing controllability and observability with Kalman's rank tests.

## State Variables and State Equations
The state space describes a system by first-order differential equations:
- ẋ = Ax + Bu (state equation); y = Cx + Du (output equation).
- x is the n×1 state vector, u the r×1 input, y the m×1 output; A (n×n) the system matrix, B (n×r) the input matrix, C (m×n) the output matrix and D the feedthrough matrix.
- The state vector summarizes all past information needed to predict the future response given the future inputs.
- State variables must be linearly independent and sufficient in number (n = order of the system).

## State Variable Representation of Electrical Systems
- Choose inductor currents and capacitor voltages as state variables (energy-storage elements) - n equals the number of independent energy storage elements.
- Write KCL/KVL to obtain first-order equations in these variables, then express the output.
- Example - series RLC with input v and output v_C: i_L and v_C as states gives A = [[0, 1/L], [−1/C, −R/L]] depending on the chosen arrangement, B = [0; 1/L], C = [1, 0].
- State models are not unique - different state choices give similar realizations related by a transformation.

## Transfer Function from State Equation
- Take the Laplace transform with zero initial conditions: sX(s) = AX(s) + BU(s) → X(s) = (sI − A)⁻¹BU(s).
- Hence G(s) = Y(s)/U(s) = C(sI − A)⁻¹B + D.
- The poles are the eigenvalues of A (roots of |sI − A| = 0).
- **Exam tip:** compute |sI − A| carefully - a sign slip changes every pole.

## Solution of State Equations and the State Transition Matrix
- Homogeneous solution: x(t) = e^{At}x(0), where Φ(t) = e^{At} = L⁻¹[(sI − A)⁻¹] is the state transition matrix.
- Complete response: x(t) = e^{At}x(0) + ∫₀ᵗ e^{A(t−τ)}Bu(τ)dτ.
- Properties of Φ(t): Φ(0) = I; Φ(t1 + t2) = Φ(t1)Φ(t2); Φ⁻¹(t) = Φ(−t); dΦ/dt = AΦ.
- The output: y(t) = Cx(t) + Du(t).

## Controllability and Observability - Kalman's Test
- Controllability: an input can drive every state from any initial state to any desired state in finite time.
  - Controllability matrix Q_c = [B : AB : A²B : ... : A^{n−1}B]; the system is controllable if rank(Q_c) = n.
- Observability: every state can be determined from output measurements.
  - Observability matrix Q_o = [C; CA; CA²; ...; CA^{n−1}]; the system is observable if rank(Q_o) = n.
- Kalman's tests are the standard algebraic checks; a system may be controllable but not observable (or vice versa).
- **Exam tip:** compute the determinant/rank of the two matrices for a given (A, B, C) - a common 9-mark question.

## Quick self-check
1. What is the state transition matrix? - Φ(t) = e^{At}, the solution operator of ẋ = Ax.
2. How is the transfer function obtained from (A, B, C, D)? - G(s) = C(sI − A)⁻¹B + D.
3. State Kalman's condition for controllability. - rank[B AB ... A^{n−1}B] = n.
