# Mechatronic System Design (RAT418) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces feedback control: PID control and system stability, the design considerations specific to mechatronic systems, and the practical side - implementing control algorithms on hardware and testing and validating the result through simulation and real-world experiments.

## Introduction to Control Systems
- **Open loop**: the actuator is driven without measuring the output.
- **Closed loop (feedback)**: the output is measured and compared with the reference; the error e = r - y drives the controller.
- Elements: reference, summing junction, controller, actuator, plant, sensor and disturbance.

Key points:
- Feedback reduces sensitivity to disturbances and parameter variation, but can cause instability and may inject sensor noise.
- Closed-loop transfer function: C(s) = Gc G / (1 + Gc G H).

**Exam tip:** list the three classic benefits of feedback - disturbance rejection, reduced sensitivity, improved transient response - and the cost: possible instability and added sensor expense.

## PID Control
u(t) = Kp e + Ki ∫e dt + Kd de/dt

- **P** is proportional to error; it reduces rise time but leaves a steady-state offset.
- **I** eliminates steady-state error; it can cause overshoot and integral wind-up.
- **D** anticipates future error and adds damping; it amplifies noise.

Key points:
- Practical forms add a derivative filter and integral anti-windup (clamping or back-calculation).
- Ziegler-Nichols tuning: open-loop reaction curve, or the ultimate-gain method.
- For a second-order plant, PID places poles to meet ζ and ωn specifications.

**Exam tip:** PI is used for first-order plants needing zero offset; PD suits inertia-dominated systems that need damping.

## System Stability
- A linear system is stable if all closed-loop poles lie in the left half of the s-plane.
- Routh-Hurwitz criterion, Nyquist criterion, and Bode gain and phase margins.
- Gain margin: how much the gain can rise before instability; phase margin: related to damping and overshoot.

Rule of thumb: a phase margin of 45-60° gives a well-damped response.

## Design Considerations for Mechatronic Control
- Sampling period: at least 10-20 samples per closed-loop time constant.
- Sensor resolution, noise and bandwidth; actuator saturation and rate limits.
- Microcontroller computation limits, quantisation and fixed-point arithmetic.
- Safety: travel limits, emergency stop, watchdog timer.

## Implementation and Testing
- **Implementation**: code the algorithm (C, Python, generated Simulink code), configure timers/ADC/PWM, run a real-time loop, add debounce and filtering.
- **Testing**: model-in-the-loop simulation, hardware-in-the-loop, then real-world experiments.
- **Validation**: step-response metrics - rise time, overshoot, settling time, steady-state error - plus robustness to disturbance and payload change.
- **Iteration**: tune, measure, compare with the model, and update the model.

**Exam tip:** describe the sequence simulation → HIL → hardware test; marks are awarded for validating results against the model.

## Quick self-check
1. What does the integral term remove? - Steady-state error.
2. When is a linear system stable? - When all closed-loop poles lie in the left half s-plane (negative real parts).
3. Why add a derivative filter? - To attenuate the high-frequency noise that differentiation amplifies.
