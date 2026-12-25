# Industrial Hydraulics & Pneumatics (MRT306) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Fluid power systems are controlled systems: valves, cylinders and loads form a plant whose pressure, flow or position must be regulated. This module covers open- and closed-loop concepts, PID control and proportional band, feedback, dead band, and frequency-response analysis with Bode diagrams.

## Open-loop and closed-loop control

- **Open-loop** - the controller acts without measuring the output: command -> actuator -> process. Example: a solenoid valve switched for a fixed time to fill a tank. Cheap and simple, but errors from load, friction and pressure variation are uncorrected.
- **Closed-loop** - a sensor measures the output and the error `e = r - y` drives the controller. Example: a cylinder with a position transducer and a servo valve.

Closed-loop advantages: accuracy despite disturbances, reduced sensitivity to parameter changes, faster settling with good tuning. Disadvantages: cost, complexity, stability risk and the need for sensors.

**Past KTU question:** Explain the concepts of open-loop and closed-loop control systems with examples and suitable diagrams, and discuss their advantages and disadvantages.

## PID control

The PID controller output is

`u(t) = Kp e(t) + Ki ∫e dt + Kd de/dt`.

- **Proportional (P)** - fast response, but leaves steady-state offset; too high a gain causes oscillation.
- **Integral (I)** - removes steady-state error, but adds lag and can cause windup/overshoot.
- **Derivative (D)** - anticipates, damps, improves stability, but amplifies noise.

In practice: anti-windup, filtered derivative, and output clamping are essential. Tuning methods include Ziegler-Nichols (ultimate gain/period) and trial tuning.

**Past KTU question:** Explain the working of a PID controller; identify the function of proportional band.

## Proportional band

Proportional band is the range of error over which the controller output changes from 0 to 100 %, expressed in percent of the measurement span:

`PB% = 100 / Kp` (with the controller gain normalised to the span).

A narrow band means high gain, a fast but oscillatory response; a wide band means low gain, a sluggish response with large offset. It is the proportional controller's tuning parameter expressed in engineering units.

**Past KTU question:** Define the function of proportional band.

## Feedback: positive and negative

- **Negative feedback** subtracts the output from the reference, reducing error and stabilising the loop - the basis of control.
- **Positive feedback** adds the output, increasing the error and driving the system to saturation or oscillation - used deliberately in oscillators and latches, but usually undesirable in fluid control.

With loop gain `G·H`, the closed-loop transfer function is `G/(1+GH)` for negative feedback and `G/(1-GH)` for positive feedback; positive feedback can make the denominator zero (instability).

**Past KTU question:** Relate positive feedback and negative feedback in control systems with schematic diagrams.

## Frequency response and Bode diagrams

For a linear system, the frequency response `G(jω)` gives magnitude and phase versus frequency. A **Bode diagram** plots `20 log|G(jω)|` in dB and phase in degrees against `log ω` on two semi-log graphs.

Key features: corner frequencies (from poles/zeros), roll-off of `-20 dB/decade` per pole, phase lag per pole (from 0 to -90°), gain crossover frequency (where magnitude is 0 dB) and phase margin (how far phase is from -180° at crossover). Phase margin and gain margin indicate relative stability; a servo-hydraulic system typically shows a hydraulic resonance peak and a -40 dB/decade roll-off above it.

**Past KTU question:** Explain Bode diagrams and their use in control system operation; explain frequency response analysis of open-loop systems.

## Dead band

Dead band (dead zone) is the range of input for which the output does not change - caused by valve overlap, friction, hysteresis or backlash. It reduces sensitivity, creates steady-state error and can cause limit cycles with an integral controller. It is deliberately added in some valve centres to reduce leakage, but must be compensated in precision control.

**Past KTU question:** Define dead band.

## Quick self-check

1. Give one advantage and one disadvantage of closed-loop control.
Answer: Accurate despite disturbances, but more complex and potentially unstable.
2. What is the proportional band if the controller gain is 5?
Answer: `PB = 100/5 = 20 %`.
3. What does a phase margin of 30° indicate?
Answer: A relatively low stability margin - expect overshoot or oscillation; more than about 45° is usually desired.
