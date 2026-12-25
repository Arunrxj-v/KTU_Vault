# ADVANCED CONTROL SYSTEMS (MRT395) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Continuing from the state model, this module computes the state transition matrix, solves the state equation, derives transfer functions from state equations, and covers discrete-time state-space representation.

## State transition matrix and its properties
The state transition matrix is \(\Phi(t)=e^{At}\). Its properties:

- \(\Phi(0)=I\)
- \(\Phi(t_1+t_2)=\Phi(t_1)\Phi(t_2)\)
- \(\Phi^{-1}(t)=\Phi(-t)\)
- \(\dot{\Phi}(t)=A\Phi(t)\)
- As a series: \(\Phi(t)=\sum_{k=0}^{\infty}\frac{A^kt^k}{k!}\)

## Computation of the state transition matrix
1. **Laplace transform method:** \(\Phi(t)=\mathcal{L}^{-1}[(sI-A)^{-1}]\). Compute \((sI-A)^{-1}=\mathrm{adj}(sI-A)/|sI-A|\), expand into partial fractions and invert.
2. **Cayley-Hamilton method:** \(e^{At}=a_0I+a_1A+\dots+a_{n-1}A^{n-1}\), where the coefficients are found from \(e^{\lambda_i t}=a_0+a_1\lambda_i+\dots+a_{n-1}\lambda_i^{n-1}\) at each eigenvalue (differentiate for repeated eigenvalues).

**Exam tip:** Problems are restricted to second-order systems; always check \(\Phi(0)=I\).

## Transfer function from state equations
\[
G(s)=C(sI-A)^{-1}B+D
\]
This bridges state-space and classical analysis. For SISO systems, expand \((sI-A)^{-1}\) and simplify.

## Solution of time-invariant systems
\[
x(t)=\Phi(t)x(0)+\int_0^t\Phi(t-\tau)Bu(\tau)\,d\tau
\]

- First term: zero-input (autonomous) response.
- Second term: zero-state (forced) response. For a step input, \(x(t)=\Phi(t)x(0)+(I-\Phi(t))A^{-1}Bu\) when A is invertible.
- Output: \(y(t)=Cx(t)+Du(t)\).

## State space analysis of discrete-time systems
Discrete model: \(x(k+1)=A_dx(k)+B_d u(k)\), \(y(k)=C_dx(k)+D_du(k)\).

- **Phase variable form:** the companion \(A_d\) matrix with characteristic polynomial \(z^n+a_{n-1}z^{n-1}+\dots+a_0\).
- **Diagonal canonical form:** \(A_d=\mathrm{diag}(\lambda_1,\dots,\lambda_n)\) for distinct eigenvalues.
- **Pulse transfer function:** \(G(z)=C_d(zI-A_d)^{-1}B_d+D_d\).
- **State transition matrix:** \(\Phi(k)=A_d^k=\mathcal{Z}^{-1}[z(zI-A_d)^{-1}]\).

**Exam tip:** Discrete-time stability requires eigenvalues inside the unit circle, unlike continuous systems where poles must lie in the left half-plane.

## Quick self-check
1. State two properties of Φ(t). → Φ(0)=I and Φ(t1+t2)=Φ(t1)Φ(t2).
2. Give the transfer function in terms of A, B, C, D. → \(C(sI-A)^{-1}B+D\).
3. What is the discrete-time stability condition? → All eigenvalues inside the unit circle.
