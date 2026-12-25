# Linear Control Systems (MR301) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module analyses the time response of continuous systems. It introduces standard test signals, transient and steady-state response, first- and second-order systems with their damping cases, time-domain specifications, and steady-state error constants.

## Standard test signals
Step r(t) = A·u(t) ↔ A/s; ramp At ↔ A/s²; parabolic (acceleration) At²/2 ↔ A/s³; impulse δ(t) ↔ 1. These signals are used because they are easy to generate and compare, and the response to them reveals speed, damping and accuracy.

## Transient and steady-state response
The total response c(t) = transient part (decaying, from the poles) + steady-state part (particular solution, from the input). In a stable linear system the transient decays, leaving the steady-state response. Stability requires every pole to have a negative real part.

## First-order systems
G(s) = K/(1+Ts) has time constant T. For a unit step: c(t) = K(1 − e^(−t/T)). At t = T the response is 63.2% of the final value; rise time ≈ 2.2T; settling time (2% band) ≈ 4T; the initial slope is K/T. The time constant therefore measures the speed of response, and a smaller T gives a faster system.

## Second-order systems
Standard form: ωn²/(s² + 2ζωn s + ωn²), with natural frequency ωn and damping ratio ζ. The poles are s = −ζωn ± jωn√(1−ζ²). For ζ < 1 (underdamped), the damped frequency is ωd = ωn√(1−ζ²) and the step response is c(t) = 1 − e^(−ζωn t)[cos ωd t + (ζ/√(1−ζ²)) sin ωd t]. For ζ = 1 (critically damped): c(t) = 1 − e^(−ωn t)(1 + ωn t). For ζ > 1 (overdamped) the response is the sum of two decaying exponentials. ζ = 0 gives sustained oscillation.

## Time-domain specifications
- Delay time td: time to reach 50% of the final value.
- Rise time tr: 0-100% (or 10-90%) rise.
- Peak time tp = π/ωd.
- Maximum overshoot Mp = e^(−πζ/√(1−ζ²)) × 100%.
- Settling time ts ≈ 4/(ζωn) for a 2% band, or 3/(ζωn) for 5%.

**Exam tip:** ζ fixes overshoot and ωn fixes speed; for a given overshoot, a larger ωn shortens both peak and settling times.

## Steady-state error and static error constants
For a unity-feedback system with input R(s): ess = lim s→0 sR(s)/(1 + G(s)). The position, velocity and acceleration error constants are Kp = lim G(s), Kv = lim sG(s), Ka = lim s²G(s). Hence for a step input ess = 1/(1+Kp); for a ramp ess = 1/Kv; for a parabola ess = 1/Ka. A type-0 system has finite Kp and zero Kv; type-1 has zero step error and finite ramp error; type-2 has zero ramp error and finite acceleration error. **Exam tip:** the system type equals the number of open-loop poles at the origin.

## Quick self-check
1. What does the time constant mean in a first-order system? - In one time constant the response reaches 63.2% of its final value.
2. Give the formula for maximum overshoot. - Mp = e^(−πζ/√(1−ζ²)) × 100%.
3. What is the steady-state error of a type-1 system for a step input? - Zero.
