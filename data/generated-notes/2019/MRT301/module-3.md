# Introduction to Robotics (MRT301) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers manipulator dynamics via the Lagrange formulation and the control of robots - PID, PD-gravity and computed-torque control - with a note on MATLAB simulation.

## Manipulator dynamics and the Lagrange formulation
The Lagrangian is L(q, q̇) = K − P, the difference between kinetic and potential energy. The kinetic energy is K = ½ q̇ᵀ M(q) q̇, where M(q) is the symmetric positive-definite inertia matrix obtained from the velocity Jacobian of each link. The potential energy P(q) comes from gravity and spring effects. The generalised force (joint torque) follows from the Euler-Lagrange equation:
d/dt (∂L/∂q̇i) − ∂L/∂qi = τi

Expanding gives the standard dynamic model M(q) q̈ + C(q, q̇) q̇ + g(q) = τ, where C q̇ contains Coriolis and centripetal terms and g(q) = ∂P/∂q is the gravity vector.

## Dynamic model of planar and spatial robots
For a planar 2-link arm with masses m1, m2, lengths l1, l2 and joint angles θ1, θ2, the inertia matrix elements are of the form M11 = (m1+m2)l1² + m2l2² + 2m2l1l2 cos θ2, M12 = m2l2² + m2l1l2 cos θ2, M22 = m2l2². The Coriolis terms contain m2l1l2 sin θ2 q̇2² and similar products, and the gravity terms contain gcos(θ1) etc. For spatial serial robots the model is derived link by link using DH transformations; it has the same structure but larger matrices.

## Modelling including motor and gearbox
Actuators and reducers add inertia and friction. For a motor with rotor inertia Jm, gear ratio N and load inertia Jl, the load-reflected inertia is Jl + N²Jm (or Jm + Jl/N² depending on the reference side), the motor torque is τm = τ/N and the friction includes viscous (B) and Coulomb terms. Gearboxes multiply torque and divide speed, and introduce backlash - so the full model is τ = M q̈ + C q̇ + g + F.

## Robot control - the control problem
The control problem is to make the joint variables q(t) follow a desired trajectory qd(t) despite nonlinear, coupled dynamics, unknown loads and disturbances. Control objectives are stability, tracking accuracy, disturbance rejection and robustness.

## Single-axis PID control and its disadvantages
A PID controller on each joint is τ = Kp e + Ki∫e dt + Kd ė with e = qd − q. It is simple, model-free and widely used in industry, but the gains must be de-tuned to remain stable over the whole workspace, because the inertia and gravity change with configuration; it gives steady-state error under gravity, can oscillate, and ignores coupling between joints, so tracking at high speed is poor.

## PD gravity control and computed torque control
PD gravity control compensates the known gravity: τ = Kp e + Kd ė + g(q). It removes steady-state error due to gravity and is simple and robust, but does not cancel inertia or Coriolis effects. Computed torque (inverse dynamics) control uses the model: τ = M(q)[q̈d + Kd ė + Kp e] + C(q, q̇)q̇ + g(q). If the model is exact, the error dynamics reduce to ë + Kd ė + Kp e = 0, a linear decoupled second-order system whose gains set ζ and ωn - excellent tracking, but sensitive to model errors and computationally heavier.

## Simulation of a simple robot-control system
MATLAB/Simulink is used to simulate the plant and controller: write the dynamics as a function of q, q̇ and τ, integrate with ode45, and compare PID, PD-gravity and computed-torque responses (demonstration/assignment). The simulation shows overshoot, steady-state error under gravity and improved tracking with model-based control.

## Quick self-check
1. What is the Lagrangian? - L = K − P, kinetic minus potential energy.
2. Give the standard dynamic model of a manipulator. - M(q)q̈ + C(q,q̇)q̇ + g(q) = τ.
3. What is the advantage of computed torque over PID? - It linearises and decouples the dynamics, giving better tracking at high speed.
