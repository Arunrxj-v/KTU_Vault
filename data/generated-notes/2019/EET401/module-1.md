# Advanced Control Systems (EET401) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Modern control represents a system by its internal state variables rather than a single transfer function. This module develops the state-space model for continuous-time systems, shows matrix representations with circuit and motor examples, and covers canonical forms and similarity transformations.

## Introduction to state space
The state is the minimum set of variables x₁...xn that, together with the input, fully determines future behaviour. The state model is:
**ẋ = Ax + Bu** (state equation), **y = Cx + Du** (output equation).
For SISO nth-order systems, A is n×n, B is n×1, C is 1×n and D is a scalar. Advantages: handles MIMO systems, initial conditions and internal states, and extends to nonlinear and time-varying systems.

## State equation of linear continuous systems and matrix representation
For a circuit, choose capacitor voltages and inductor currents as states (the energy-storage elements), apply KCL/KVL, and arrange into ẋ = Ax + Bu. An RLC network gives a 2×2 A matrix; a DC servomotor with armature and mechanical dynamics gives states of armature current, speed and position.

## Examples: electrical circuits and DC servomotors
For a series RLC circuit with input v and output capacitor voltage, with x₁ = i_L and x₂ = v_C:
ẋ₁ = (−R/L)x₁ − (1/L)x₂ + v/L; ẋ₂ = x₁/C.
For a DC servomotor: armature ẋ₁ = −(Ra/La)x₁ − (Kb/La)x₂ + va/La; mechanical ẋ₂ = (Kt/J)x₁ − (B/J)x₂; position adds ẋ₃ = x₂. This shows how physical laws directly give A, B and C.

## Phase variable forms
For G(s) = (b₁s + b₀)/(s² + a₁s + a₀), the controllable canonical (phase-variable) form is:
A = [[0, 1], [−a₀, −a₁]], B = [[0], [1]], C = [b₀, b₁].
The state variables are the output and its derivatives - hence "phase variables". This form makes pole-placement design straightforward.

## Diagonal canonical form
If the poles (eigenvalues) λ₁, λ₂ are distinct, a similarity transformation puts A in diagonal form: A = diag(λ₁, λ₂), decoupling the modes. Repeated eigenvalues produce a Jordan block instead.

## Similarity transformations
Let x = Pz. Then **ż = P⁻¹AP z + P⁻¹B u**, y = CP z + Du. Eigenvalues are invariant under similarity transformation (P⁻¹AP has the same eigenvalues as A). Choosing P as the eigenvector matrix diagonalises A - this is the transformation to diagonal canonical form.

**Exam tip:** Verify a canonical form by checking that det(sI − A) matches the original characteristic polynomial.

## Quick self-check
1. Natural state variables in an electrical circuit? - Capacitor voltages and inductor currents.
2. What is invariant under similarity transformation? - The eigenvalues (and the transfer function).
3. Controllable canonical form uses which matrix shape? - Companion form with a 0/1 structure in A and B = [0 ... 1]ᵀ.
