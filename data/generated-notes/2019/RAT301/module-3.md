# INTRODUCTION TO ROBOTICS (RAT301) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Dynamics relates torques and forces to motion. This module derives the Lagrange formulation for serial robots up to 2 DOF, including motor and gearbox effects, and introduces robot control strategies.

## Lagrange formulation
The Lagrangian is \(L=K-P\) (kinetic minus potential energy). For each generalized coordinate,

\[
\frac{d}{dt}\left(\frac{\partial L}{\partial\dot q_i}\right)-\frac{\partial L}{\partial q_i}=\tau_i
\]

Procedure:
1. Express link positions and velocities in terms of joint variables.
2. Kinetic energy \(K=\frac12\sum m_iv_i^2+\frac12\sum J_i\dot q_i^2\), written as \(K=\frac12\dot q^TM(q)\dot q\).
3. Potential energy \(P=\sum m_igh_i\).
4. Differentiate and collect terms into \(M(q)\ddot q+C(q,\dot q)\dot q+g(q)=\tau\).

The velocity Jacobian \(J_v(q)\) maps joint rates to link velocities, so \(M=\sum(m_iJ_{v,i}^TJ_{v,i}+J_{\omega,i}^TI_iJ_{\omega,i})\).

**Generalized force:** \(\tau\) is the torque/force conjugate to each joint coordinate, defined by virtual work \(\delta W=\tau^T\delta q\).

**Exam tip:** For the 2-DOF planar arm write the energy expressions carefully rather than memorizing the final matrices:

\[
M=\begin{pmatrix}m_1l_{c1}^2+m_2(l_1^2+l_{c2}^2+2l_1l_{c2}c_2)+I_1+I_2 & m_2(l_{c2}^2+l_1l_{c2}c_2)+I_2\\ \dots & m_2l_{c2}^2+I_2\end{pmatrix}
\]

plus Coriolis/centripetal terms and the gravity vector.

## Dynamic model of 2-DOF serial robots, motor and gearbox modelling
For planar and spatial serial robots up to 2 DOF, derive M, C and g as above. Including motor and gearbox with ratio r:

\[
J_{eff}=J_mr^2+J_{link},\qquad \tau_m=r\,\tau_{link}
\]

Friction \(B\dot q\) and gearbox efficiency reduce the transmitted torque. The full model becomes

\[
(M(q)+J_mr^2)\ddot q+(C+B)\dot q+g(q)=\tau_m
\]

## Robot control
The control problem: track a desired trajectory \(q_d(t)\) using measured joint positions/velocities and, optionally, the dynamic model.

- **Single-axis PID control:** an independent PID per joint. Disadvantages: it ignores coupling inertia, Coriolis and gravity, so tracking degrades at high speed and high gains may destabilize the system.
- **PD gravity control:** \(\tau=K_pe+K_d\dot e+g(q)\) - compensates gravity, simple and effective for set-point control.
- **Computed torque control:** \(\tau=M(q)(\ddot q_d+K_d\dot e+K_pe)+C(q,\dot q)\dot q+g(q)\) - feedback linearization; with an exact model the error dynamics become linear, \(\ddot e+K_d\dot e+K_pe=0\), giving excellent tracking.
- **Simulation in MATLAB:** build the model, integrate the ODEs (e.g., ode45) and plot tracking errors (demonstration/assignment only).

**Exam tip:** Compare PID (model-free but coupling-limited) with computed torque (model-based, linear error dynamics) - a standard comparison question.

## Quick self-check
1. What is L in the Lagrange formulation? → Kinetic minus potential energy.
2. Main advantage of computed torque control? → It cancels nonlinearities, leaving linear error dynamics.
3. Why does single-axis PID perform poorly? → It ignores dynamic coupling and gravity.
