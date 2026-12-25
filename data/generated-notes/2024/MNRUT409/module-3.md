# INDUSTRIAL ROBOTICS (MNRUT409) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview

This module covers the dynamics and low-level control of manipulators. Lagrangian mechanics gives a systematic way to derive equations of motion for simple systems (spring cart, cart pendulum, polar arm, motor-driven joint), and single-axis PID control shows how a joint is made to track a reference. Together they bridge the kinematic model of Module 2 with practical robot control.

## Lagrangian Mechanics – Overview

**Definition:** The Lagrangian L = K − P is the difference between kinetic and potential energy, and the equations of motion follow from

d/dt(∂L/∂q̇ᵢ) − ∂L/∂qᵢ = Qᵢ,

where qᵢ are generalised coordinates and Qᵢ generalised forces/torques.

- Kinetic energy K = ½ m vᵀv + ½ ωᵀIω for a rigid body.
- Potential energy P comes from gravity and springs.
- Non-conservative forces (damping, actuator torque) are added on the right-hand side.
- Advantages: energy-based, avoids internal constraint forces, systematic for multi-DOF systems.

**Exam tip:** Show the four steps: choose coordinates, write K and P, form L, differentiate. Most of the marks are in the differentiation.

## 1-DOF Spring Cart System

**Definition:** A mass m on wheels pulled by force F, restrained by spring k and damper b.

K = ½mẋ², P = ½kx², L = ½mẋ² − ½kx².

d/dt(mẋ) + kx = F − bẋ ⇒ **mẍ + bẋ + kx = F**.

**Exam tip:** This is the standard second-order prototype; note ωₙ = √(k/m) and ζ = b/(2√(km)).

## 2-DOF Cart Pendulum

**Definition:** A cart (mass M, position x) carrying a pendulum (mass m, length l, angle θ).

K = ½(M+m)ẋ² + mlẋθ̇cosθ + ½ml²θ̇², P = −mgl cosθ (up to a constant).

Applying Lagrange gives the two coupled equations:

(M+m)ẍ + ml(θ̈cosθ − θ̇²sinθ) = F

ml²θ̈ + mlẍcosθ − mgl sinθ = 0

The equations are nonlinear and coupled through the θ̇² and ẍcosθ terms.

**Exam tip:** State clearly that the two coordinates are x and θ, and that the coupling terms appear because the pendulum's velocity depends on the cart velocity.

## 2-DOF Polar Robot Arm

**Definition:** A two-DOF arm using polar coordinates r (radial extension) and θ (rotation), with a point mass m.

K = ½m(ṙ² + r²θ̇²), P = m g r cosθ.

Lagrange's equations give:

m r̈ − m r θ̇² + m g cosθ = F_r

m r²θ̈ + 2m r ṙ θ̇ − m g r sinθ = τ_θ

The term m r θ̇² is the centripetal effect, and 2m r ṙ θ̇ is the Coriolis effect; both come naturally from the Lagrangian formulation.

**Exam tip:** Be able to identify centrifugal and Coriolis terms in the derived equations.

## Dynamic Modelling of a 1-DOF Robot with Motor and Gearbox

**Definition:** A servo motor drives a load through a gearbox.

Motor electrical equation (armature resistance R, inductance L, back-emf constant K_b):

V = R i + L di/dt + K_b θ̇ₘ

Motor torque: τₘ = K_t i. Rotor: Jₘθ̈ₘ + bₘθ̇ₘ = τₘ − τ_L.

Gearbox (ratio n = θₘ/θ, load angle θ): θₘ = nθ, load inertia referred to the motor = J_L/n², load torque referred to the motor = τ_L/n.

Combining: J_eq θ̈ₘ + b_eq θ̇ₘ = K_t i, with J_eq = Jₘ + J_L/n², b_eq = bₘ + b_L/n².

Neglecting L, the transfer function is

θₘ(s)/V(s) = K_t / {s[R(J_eq s + b_eq) + K_t K_b]}.

**Exam tip:** Mention that the gear ratio reduces the reflected load inertia by n² and increases the torque by n; gearing trades speed for torque.

## Robot Control: The Control Problem

**Definition:** Given a desired trajectory θ_d(t), compute actuator inputs so that the actual joint position follows it closely.

- The plant is nonlinear, coupled, time-varying (payload) and subject to disturbances and friction.
- Control may be independent-joint (decentralised) or model-based (computed torque, adaptive, robust).
- Performance is judged by stability, tracking accuracy, overshoot and disturbance rejection.

## Single-Axis PID Control

**Definition:** Each joint is controlled by a proportional–integral–derivative law:

u(t) = K_p e(t) + K_i ∫e dt + K_d de/dt, with e = θ_d − θ.

Controller transfer function: G_c(s) = K_p + K_i/s + K_d s.

Block diagram: θ_d → Σ (with θ feedback) → G_c → G_p (motor + gearbox) → θ.

With plant G_p(s) = K_m/[s(τ s + 1)], the closed-loop transfer function is

T(s) = G_cG_p/(1 + G_cG_p) = K_m(K_d s² + K_p s + K_i) / {s²(τs + 1) + K_m(K_d s² + K_p s + K_i)}.

- **P** reduces steady-state error but leaves offset; **I** removes steady-state error; **D** damps the response and reduces overshoot.

**Advantages:** simple, computationally light, no accurate model required, well understood, effective for a single axis.
**Disadvantages:** ignores coupling between joints, gains must be retuned for different payloads/configurations, derivative amplifies noise, integral windup, and it is inadequate for high-speed or high-accuracy multi-axis work.

**Exam tip:** The derivation of T(s) and the list of advantages/disadvantages are both frequent 6–9 mark items.

## Quick self-check

1. What is the Lagrangian, and what equations follow from it? — L = K − P; the Euler–Lagrange equations d/dt(∂L/∂q̇) − ∂L/∂q = Q.
2. Why does a gearbox change the reflected inertia? — The load turns slower by n, so its kinetic energy referred to the motor scales by 1/n².
3. Which PID term removes steady-state error? — The integral term.
