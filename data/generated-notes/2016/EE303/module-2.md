# Linear Control Systems (EE303) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module analyses the time response of linear continuous-time systems. It covers the standard test signals, the transient and steady-state response of first-order and second-order systems, the effect of damping on step response, standard time-domain specifications, and steady-state error using static position, velocity and acceleration error constants.

## Standard test signals
Standard inputs allow responses of different systems to be compared on a common basis.
- Impulse: r(t) = δ(t), R(s) = 1.
- Step: r(t) = u(t), R(s) = 1/s.
- Ramp: r(t) = t, R(s) = 1/s².
- Parabolic (acceleration): r(t) = t²/2, R(s) = 1/s³.

**Exam tip:** The Laplace transform of each signal is worth memorising; error-constant problems always start from them.

## First-order system response
A first-order system with time constant τ has G(s) = K/(τs + 1).

Step response: c(t) = K(1 - e^(−t/τ)).

- At t = τ the response reaches 63.2 % of its final value.
- Rise time (10-90 %) is about 2.2τ; settling time (2 % band) is about 4τ.
- The time constant τ sets the speed of response; no overshoot occurs.

## Second-order system step response
Standard form: G(s) = ωₙ²/(s² + 2ζωₙs + ωₙ²), with damping ratio ζ and natural frequency ωₙ.

Poles: s = -ζωₙ ± ωₙ√(ζ² - 1).

- Underdamped (0 < ζ < 1): complex poles, decaying oscillation; peak overshoot depends only on ζ.
- Critically damped (ζ = 1): repeated real poles, fastest response without overshoot.
- Overdamped (ζ > 1): two distinct real poles, sluggish response without overshoot.
- Undamped (ζ = 0): sustained oscillation at ωₙ.

For the underdamped case: c(t) = 1 - e^(−ζωₙt)[cos(ω_d t) + (ζ/√(1−ζ²)) sin(ω_d t)], with damped frequency ω_d = ωₙ√(1 - ζ²).

## Time-domain specifications
Defined on the unit-step response of an underdamped second-order system:
- Delay time, t_d: first time to reach 50 % of the final value.
- Rise time, t_r: 0 to 100 % for underdamped, 10 to 90 % for overdamped; t_r ≈ (π - β)/ω_d.
- Peak time, t_p = π/ω_d.
- Peak overshoot, M_p = e^(−ζπ/√(1−ζ²)); percentage overshoot = M_p × 100 %.
- Settling time, t_s ≈ 4/(ζωₙ) for a 2 % tolerance, 3/(ζωₙ) for 5 %.

**Exam tip:** Given percentage overshoot, solve for ζ first, then use t_p or t_s to find ωₙ; this chain is a frequent 9-mark question.

## Steady-state error and static error constants
For a unity-feedback system with open-loop transfer function G(s), the steady-state error to a test input is obtained with the final value theorem.

- Position error constant K_p = lim(s→0) G(s); e_ss for a unit step = 1/(1 + K_p).
- Velocity error constant K_v = lim(s→0) sG(s); e_ss for a unit ramp = 1/K_v.
- Acceleration error constant K_a = lim(s→0) s²G(s); e_ss for a unit parabola = 1/K_a.

A type-0 system has finite K_p, zero K_v and K_a; type-1 has infinite K_p, finite K_v; type-2 has infinite K_p and K_v, finite K_a.

**Exam tip:** Always check stability before quoting a steady-state error - the final value theorem is invalid for an unstable system.

## Quick self-check
1. What percentage of the final value does a first-order step response reach at t = τ? - 63.2 %.
2. Which damping ratio gives no overshoot with the fastest response? - ζ = 1 (critically damped).
3. For a type-1 system, what is the steady-state error to a unit step input? - Zero, because K_p is infinite.
