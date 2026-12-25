# Control Systems (RAT307) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module turns analysis into design: how basic control actions - two-position, proportional, integral and derivative - shape the closed-loop response, and how PI, PD and PID controllers combine them. It covers the working principle of each controller together with its advantages and disadvantages, and derives their transfer functions.

## Basic control actions and classification of controllers
A controller processes the error signal e(t) = r(t) − b(t) to produce the actuating signal u(t). Controllers are classified as:

- **Discontinuous (on-off):** two-position control.
- **Continuous linear:** proportional (P), integral (I), derivative (D) and their combinations PI, PD, PID.
- Also by implementation: hydraulic, pneumatic, electronic and digital.

Key points: the controller sits in the forward path; its transfer function multiplies the plant's; a controller can add gain (P), a pole at the origin (I) or a zero (D). The controller's job is to balance speed, accuracy and stability - each action improves one and harms another.

## Two-position (on-off) control

The controller output has only two states: full on or full off, switching when the error crosses a set threshold (often with a dead band or hysteresis to avoid chattering). A thermostat controlling a heater is the classic example.

Advantages: simplest and cheapest to build, needs no tuning, always delivers maximum corrective effort. Disadvantages: continuous oscillation about the set point, wear on switching elements, unsuitable for processes that cannot tolerate cycling.

**Exam tip:** mention hysteresis/dead band - it is what keeps an on-off system from chattering at the switching point.

## Proportional (P) controller
Control action u(t) = K_p e(t), so G_c(s) = K_p.

Advantages: simple; reduces rise time as K_p rises; error is corrected immediately. Disadvantages: leaves a steady-state error (offset) for type-0 plants; large K_p increases overshoot and can drive the system towards instability. The offset can be computed with the error-constant formulas - increasing K_p reduces but never removes it.

**Exam tip:** the classic statement "P control gives fast response but never eliminates offset" is worth a mark in every comparison question.

## Integral (I) controller
Control action u(t) = K_i ∫ e(τ)dτ, so G_c(s) = K_i/s.

Advantages: eliminates steady-state error completely (increases the system type by one); gives slow, smooth correction. Disadvantages: adds a pole at the origin, reduces relative stability, increases settling time and can cause oscillatory windup; needs anti-windup in practice.

## Derivative (D) controller
Control action u(t) = K_d de/dt, so G_c(s) = K_d s.

Advantages: anticipates the error trend, adds damping, reduces overshoot, improves transients. Disadvantages: useless for constant error; amplifies high-frequency noise; never used alone (a pure derivative is non-causal and cannot act on a steady error).

## PI, PD and PID controllers
**PI:** G_c(s) = K_p + K_i/s = K_p(s + K_i/K_p)/s. Combines fast P action with zero steady-state error from I. Adds a zero at −K_i/K_p and a pole at the origin. Used where accuracy matters more than speed.

**PD:** G_c(s) = K_p + K_d s. Adds a left-half-plane zero at −K_p/K_d, improving damping and transient response; offset remains. Used where speed and damping matter.

**PID:** G_c(s) = K_p + K_i/s + K_d s = (K_d s² + K_p s + K_i)/s. Adds two zeros and an origin pole; combines fast response, damping and zero steady-state error. Tuning methods: Ziegler-Nichols (closed-loop ultimate gain or open-loop reaction curve) or trial-and-error with the time-domain specifications from Module 2.

**Exam tip:** for a comparison table (P/I/D/PI/PD/PID vs. rise time, overshoot, settling time, steady-state error), remember the pattern: P speeds up, I removes offset but slows, D damps.

## Quick self-check
1. Which controller action eliminates steady-state error, and why? - Integral, because it adds a pole at the origin and raises the system type by one.
2. Transfer function of a PI controller? - G_c(s) = K_p + K_i/s = (K_p s + K_i)/s.
3. Why is derivative action never used alone? - It cannot act on a constant error and it amplifies high-frequency noise.
