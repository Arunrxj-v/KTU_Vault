# Control Engineering - II (IC302) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

State-space methods describe a system by first-order differential (or difference) equations instead of a high-order transfer function. This module covers the state model, its solution, its relation to the transfer function, and the structural properties of controllability and observability.

## State model

Continuous-time linear time-invariant system:

ẋ = Ax + Bu
y = Cx + Du

- x is the state vector (n × 1), u the input, y the output; A (n×n) is the system matrix, B the input matrix, C the output matrix, D the feedthrough matrix.
- For a transfer function T(s) = b_2 s² + b_1 s + b_0 / (s³ + a_2 s² + a_1 s + a_0), a controllable canonical form uses A with the coefficients in the last row, B = [0 0 1]^T, C = [b_0 b_1 b_2].

## Solution of the state equation

x(t) = e^{At}x(0) + ∫_0^t e^{A(t-τ)}Bu(τ)dτ

- The state-transition matrix Φ(t) = e^{At} = L^{-1}[(sI - A)^{-1}].
- Properties: Φ(0) = I, Φ(t_1+t_2) = Φ(t_1)Φ(t_2), inverse Φ(-t).
- Discrete version: x(k+1) = Φx(k) + Γu(k) with Φ = e^{AT}, Γ = ∫_0^T e^{Aτ}dτ B.

## Transfer function from state space

G(s) = C(sI - A)^{-1}B + D

- The poles of G(s) are the eigenvalues of A (roots of |sI - A| = 0).
- Pole-zero cancellation reveals hidden modes - which motivates controllability/observability.

## Controllability and observability

- **Controllability:** the system can be driven from any initial state to any final state in finite time. The controllability matrix Q_c = [B AB A²B ... A^{n-1}B] has rank n.
- **Observability:** the initial state can be determined from output measurements. The observability matrix Q_o = [C; CA; ...; CA^{n-1}] has rank n.
- Kalman's test: rank of the matrix equals n. These properties decide whether pole placement or an observer is possible.
- A system that is both controllable and observable has a minimal realisation.

**Exam tip:** For a 3×3 A matrix, computing determinants of the 3×3 Q matrices is the fastest way to check rank.

## Quick self-check

1. What are the system poles in state space? - Eigenvalues of A.
2. Rank condition for controllability? - rank[B AB ... A^{n-1}B] = n.
3. What is Φ(t)? - The state-transition matrix e^{At}.
