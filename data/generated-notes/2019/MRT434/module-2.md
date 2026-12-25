# Special Electrical Machines And Application (MRT434) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers servo motors and the closed-loop control that makes precise positioning possible. It discusses DC and AC servo motors, feedback devices, control structures, performance measures and typical industrial applications.

## What is a servo motor?
A servo motor is part of a closed-loop system: the motor, the feedback device and the controller together follow a commanded position, speed or torque.

Key points:
- The word "servo" refers to the system, not only the motor.
- High torque-to-inertia ratio gives fast response.
- Overload capability is specified for short periods.

## DC servo motors
- **Brushed DC:** permanent-magnet stator, wound rotor, mechanical commutator. Simple control, but brush wear and sparking.
- **Torque:** T = k(t) * I, speed approximately proportional to voltage.

Key points:
- The commutator limits speed and requires maintenance.
- Low rotor inertia (printed motors, coreless rotors) improves acceleration.
- The back-emf constant and torque constant are numerically related in SI units.

## AC servo motors
- **Permanent-magnet synchronous motors (PMSM)** with sinusoidal back emf, driven by field-oriented control.
- **Brushless DC (trapezoidal) motors** with Hall sensors.

Key points:
- Higher efficiency and power density than brushed motors.
- No brushes means long life and quiet operation.
- Requires rotor position information for commutation.

## Feedback devices
- **Incremental encoder:** A/B channels with a marker pulse; position by counting.
- **Absolute encoder:** reports the absolute position immediately at power-up, via serial or fieldbus.
- **Resolver:** analog rotary transformer, very robust.
- **Hall sensors:** coarse commutation signals.

Key points:
- Resolution, accuracy and repeatability are distinct specifications.
- Absolute feedback avoids homing after power loss.

**Exam tip:** distinguish single-turn from multi-turn absolute encoders.

## Servo control structure
A typical servo drive has three nested loops:
1. **Current/torque loop** (fastest): regulates I(d), I(q) in FOC.
2. **Velocity loop:** PI controller producing the torque reference.
3. **Position loop:** P controller producing the velocity reference, often with feedforward.

Key points:
- Feedforward (velocity and acceleration) reduces following error.
- Anti-windup and notch filters improve stability.
- Tuning balances speed of response against overshoot and vibration.

Performance measures: settling time, rise time, overshoot, steady-state error and following error under a ramp.

## Motion profiles
Point-to-point moves use acceleration-limited profiles: trapezoidal (constant acceleration) or S-curves (jerk-limited) for smoother motion.

Key points:
- Jerk limiting reduces mechanical wear and excitation of resonances.
- Electronic gearing and cam profiles couple axes.

## Applications
Robotics, CNC machine axes, packaging, semiconductor manufacturing, textile and printing, automated warehouses and medical devices.

**Exam tip:** explain why a servo is preferred over a stepper when the load varies or high speed and accuracy are needed.

## Quick self-check
1. What forms a servo system? Answer: motor + feedback + controller in closed loop.
2. Why are absolute encoders convenient? Answer: position is known at power-up without homing.
3. Name the three nested servo loops. Answer: current, velocity and position.
