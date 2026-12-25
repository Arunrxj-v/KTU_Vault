# ADVANCED CONTROL SYSTEMS (MRT395) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces the state-space approach: representing a system by first-order state equations in matrix form, deriving models of physical systems such as electrical circuits and DC servomotors, and converting between canonical forms using similarity transformations.

## State space concepts and state model
The state of a system is the minimal set of variables (state variables) which, together with the input for \(t\ge t_0\), completely determines the future response. The state model is

\[
\dot{x}=Ax+Bu,\qquad y=Cx+Du
\]

where A is the \(n\times n\) system matrix, B the input matrix, C the output matrix and D the direct transmission term. The number of states n equals the order of the system.

## State equation of linear continuous-time systems
For electrical circuits choose inductor currents and capacitor voltages as states and apply KVL/KCL. Example - series RLC with \(x_1=i\), \(x_2=v_C\):

\[
\dot{x}_1=-\frac{R}{L}x_1-\frac{1}{L}x_2+\frac{1}{L}v,\qquad
\dot{x}_2=\frac{1}{C}x_1
\]

For a DC servomotor with armature current, speed and position:

\[
\dot{i}_a=-\frac{R_a}{L_a}i_a-\frac{K_b}{L_a}\omega+\frac{1}{L_a}v_a,\quad
\dot{\omega}=\frac{K_t}{J}i_a-\frac{B}{J}\omega,\quad
\dot{\theta}=\omega
\]

**Exam tip:** Count the energy-storage elements to fix the state dimension before deriving equations.

## Phase variable forms
For a transfer function

\[
G(s)=\frac{b_{n-1}s^{n-1}+\dots+b_0}{s^n+a_{n-1}s^{n-1}+\dots+a_0}
\]

the controllable (phase-variable) form is

\[
A=\begin{pmatrix}0&1&0\\0&0&1\\-a_0&-a_1&-a_2\end{pmatrix},\quad
B=\begin{pmatrix}0\\0\\1\end{pmatrix},\quad
C=\begin{pmatrix}b_0&b_1&b_2\end{pmatrix}
\]

The observable form is its dual. Phase-variable form makes controllability explicit.

## Diagonal canonical form
If all eigenvalues \(\lambda_i\) are distinct, the transformation \(x=Tz\) with T formed from eigenvectors gives

\[
A_z=T^{-1}AT=\mathrm{diag}(\lambda_1,\dots,\lambda_n)
\]

so each mode is decoupled: \(\dot z_i=\lambda_i z_i+b_i u\). For repeated eigenvalues a Jordan form is used instead.

## Similarity transformations
Two state models are equivalent when related by a nonsingular T: \(z=T^{-1}x\), with \(A_z=T^{-1}AT\), \(B_z=T^{-1}B\), \(C_z=CT\). The transfer function \(C(sI-A)^{-1}B+D\) is invariant under the transformation. Procedure: find eigenvalues and eigenvectors, form \(T=[v_1\ v_2\ \dots\ v_n]\), then compute \(T^{-1}\).

## Quick self-check
1. What defines a state variable? → A variable that, with the input, fully determines the future response.
2. How many states does a series RLC circuit have? → Two (inductor current and capacitor voltage).
3. When is diagonal canonical form possible? → When eigenvalues are distinct with independent eigenvectors.
