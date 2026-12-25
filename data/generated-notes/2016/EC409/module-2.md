# Control Systems (EC409) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module studies how a system responds in time to standard inputs. It covers standard test signals, first- and second-order responses, damping ratio and time-domain specifications, and steady-state error analysis with static error constants. These results form the vocabulary of control-system performance.

## Standard test signals
Definition: Idealised inputs used to compare systems.
- Impulse delta(t): unit area, excites all modes.
- Step 1/s: the most common; tests settling and steady-state error.
- Ramp 1/s^2: tests velocity error.
- Parabola 1/s^3: tests acceleration error.
- Sinusoid: steady-state frequency response (Bode and Nyquist).
**Past KTU question:** Explain about the standard test signals.

## First-order response
Definition: Systems with one pole, e.g. C(s)/R(s) = 1/(Ts + 1).
- Step response: c(t) = 1 - e^(-t/T), reaching 63.2% at t = T.
- Settling time (2% band) is about 4T; the time constant T is the dominant descriptor.
- The ramp response has a steady-state lag of T.
**Past KTU question:** Find the response of a first order system for a unit step input.

## Second-order response and specifications
Definition: Systems with a complex pole pair, characterised by natural frequency wn and damping ratio zeta.
- Standard form: wn^2/(s^2 + 2 zeta wn s + wn^2).
- Underdamped (0 < zeta < 1) is oscillatory; critically damped (zeta = 1); overdamped (zeta > 1); undamped (zeta = 0).
- Damped frequency wd = wn sqrt(1 - zeta^2); peak time tp = pi/wd.
- Percentage overshoot = exp(-pi zeta/sqrt(1 - zeta^2)) x 100%.
- Settling time ts is about 4/(zeta wn) for the 2% band.
- Example: s^2 + 9.6s + 144 gives wn = 12 rad/s and zeta = 0.4, so wd = 11 rad/s, tp = 0.29 s and overshoot is about 25%.
**Past KTU question:** Obtain the time response of a second order under-damped system for a step input and mark all its time-domain specifications; find the frequencies of undamped and damped oscillation, rise time and peak time.

## Steady-state error and error constants
Definition: The residual error after transients decay, for a given input.
- ess = lim s->0 s R(s)/(1 + G(s)H(s)).
- Position constant Kp = lim G(s)H(s); velocity Kv = lim s G(s)H(s); acceleration Ka = lim s^2 G(s)H(s).
- Type 0 has finite Kp; type 1 has infinite Kp and finite Kv; type 2 has infinite Kp and Kv with finite Ka.
- Example: r(t) = a0 + a1 t + t^2 gives ess = a0/(1 + Kp) + a1/Kv + 2/Ka.
- Static coefficients apply to step; dynamic error coefficients handle arbitrary inputs.
**Past KTU question:** Determine all the error constants and steady-state error for r(t) = 3 + 2t + t^2; evaluate the static error constant of the servo system and obtain the steady-state error for r(t) = a0 + a1 t + 7t^2.

## Type and order
Definition: Order is the highest power of s in the closed-loop denominator; type is the number of integrators in the open-loop transfer function.
- Type controls steady-state error; order controls transient shape.
- Increasing type reduces error but can destabilise the loop; extra poles add lag.
- Type affects low-frequency accuracy, while order affects stability margin.
**Past KTU question:** Differentiate between type and order of a system and how it relates to stability.

## Quick self-check
1. What are the peak time and overshoot for zeta = 0.5, wn = 4 rad/s?
   Answer: wd = 3.46 rad/s, tp = 0.91 s; overshoot = 16.3%.
2. What is the steady-state error of a type-1 system to a step input?
   Answer: Zero, because Kp is infinite.
3. Define damping ratio.
   Answer: zeta is the ratio of actual damping to critical damping; it sets how fast oscillations decay.
