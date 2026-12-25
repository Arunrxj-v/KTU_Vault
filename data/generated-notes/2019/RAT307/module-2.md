# Control Systems (RAT307) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module analyses system behaviour in the time domain: how a system responds to standard test signals, how second-order systems are characterised by rise time, overshoot and settling time, and how steady-state accuracy is expressed through error coefficients. These tools let you predict both the transient quality and the final accuracy of a control loop.

## Standard test signals
Because real inputs are arbitrary, systems are assessed with standard signals: impulse δ(t), step u(t), ramp t·u(t), parabolic (acceleration) t²/2·u(t), and sinusoidal inputs. Their Laplace transforms are 1, 1/s, 1/s², 1/s³ and ω/(s² + ω²) respectively.

Key points: the step is the most common test because it represents a sudden set-point change; the ramp models tracking a constant-velocity target; the impulse gives the system's weighting function. The response to any input can be built from these by superposition in LTI systems.

**Exam tip:** remember that the impulse is the derivative of the step, so the impulse response is the derivative of the step response - a common short-answer question.

## Response of systems to standard test signals
For a first-order system G(s) = K/(Ts + 1), the step response is c(t) = K(1 − e^(−t/T)): the time constant T sets how quickly it responds (63.2% in one T, 98% in about 4T).

For a second-order system, G(s) = ω_n²/(s² + 2ζω_n s + ω_n²), the poles s = −ζω_n ± jω_n√(1 − ζ²) depend on the damping ratio ζ: undamped (ζ = 0), underdamped (0 < ζ < 1), critically damped (ζ = 1) and overdamped (ζ > 1).

## Step response of second-order systems
For the underdamped case the step response is c(t) = 1 − (e^(−ζω_n t)/√(1 − ζ²)) sin(ω_d t + φ), where ω_d = ω_n√(1 − ζ²) is the damped frequency and φ = cos⁻¹ ζ.

Key points: peak overshoot occurs at t_p = π/ω_d; increasing ζ reduces overshoot and slows response; the envelope e^(−ζω_n t)/√(1 − ζ²) governs decay. Setting dc(t)/dt = 0 gives the peak time, and c(t) = 1 at the settling instants.

**Exam tip:** you must be able to derive M_p = e^(−ζπ/√(1 − ζ²)) and t_p = π/ω_d; they are asked both as derivations and as numerical problems.

## Time domain specifications
For a unit step response of a second-order system the standard specifications are:

- **Delay time** t_d: time to reach 50% of the final value, ≈ (1 + 0.7ζ)/ω_n.
- **Rise time** t_r: time to rise from 10% to 90% (or 0-100%) of the final value; ≈ (π − φ)/ω_d for underdamped systems.
- **Peak time** t_p: time to the first peak = π/ω_d.
- **Maximum percentage overshoot** M_p = [c(t_p) − 1] × 100% = e^(−ζπ/√(1 − ζ²)) × 100%.
- **Settling time** t_s: time for the response to stay within a tolerance band (±2% or ±5%); ≈ 4/(ζω_n) for the 2% criterion.

Key points: ζ controls overshoot, ω_n controls speed; the specifications trade off against each other, which is exactly what controller design exploits.

## Steady-state response and steady-state error
The steady-state value follows from the final-value theorem: lim t→∞ c(t) = lim s→0 s C(s), valid only if all poles of sC(s) lie in the left half-plane.

Error for unity feedback: E(s) = R(s)/(1 + G(s)). Steady-state error e_ss = lim s→0 s E(s) = lim s→0 s R(s)/(1 + G(s)).

Key points: a type-0 system has finite error to a step and infinite error to a ramp; type-1 tracks a step with zero error and a ramp with finite error; type-2 tracks a ramp with zero error.

## Static and dynamic error coefficients
For unity feedback define the static error constants:

- Position constant K_p = lim s→0 G(s) → e_ss for a step = 1/(1 + K_p).
- Velocity constant K_v = lim s→0 s G(s) → e_ss for a ramp = 1/K_v.
- Acceleration constant K_a = lim s→0 s² G(s) → e_ss for a parabola = 1/K_a.

Dynamic error coefficients describe the error for a general input by a series expansion, 1/(1 + G(s)) = 1/K_p − s/K_v + s²/K_a − ...

**Exam tip:** always check the type of the system first - it instantly tells you which error constants are finite and which are infinite.

## Quick self-check
1. What are the five standard time-domain specifications? - Delay time, rise time, peak time, maximum overshoot and settling time.
2. For ζ = 0.5, what is the percentage overshoot? - M_p = e^(−0.5π/√0.75) × 100% ≈ 16.3%.
3. Steady-state error of a type-1 system to a unit ramp? - e_ss = 1/K_v with K_v = lim s→0 sG(s), a finite non-zero value.
