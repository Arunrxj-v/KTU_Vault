# Process Control Instrumentation (IC308) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module is about controller modes - the algorithms that turn an error into a valve command - and about loops that go beyond simple feedback, such as feedforward and ratio control.

## Discontinuous controller modes
- **Two-position (on/off):** the output is either maximum or minimum. A differential gap (hysteresis) prevents rapid chattering around the set point. Cheap and simple, but the variable cycles continuously.
- **Multi-position:** the output takes several discrete levels, giving finer control than on/off.
- **Floating control:** the output moves at a fixed rate while an error exists and stops when the error is within a dead band. It has no fixed output position and suits slow processes such as valve motors.

## Continuous controller modes
- **Proportional (P):** p = Kp e + p0. Output is proportional to error. It responds immediately but leaves a steady-state **offset**.
- **Integral (I):** p = Ki ∫e dt. The output keeps changing until the error is zero, removing offset, but it slows the response and can cause windup.
- **Derivative (D):** p = Kd de/dt. It acts on the rate of change, anticipating the future error, but amplifies noise and gives no output for a steady error.

**Composite modes:** PI combines offset removal with proportional speed; PD gives fast anticipation; PID is p = Kp(e + (1/Ti)∫e dt + Td de/dt). PID is the workhorse of process control, with tuning setting Kp, Ti and Td.

## Control systems with multiple loops
- **Feedforward control** measures a disturbance and acts before the controlled variable changes. Practical design requires identifying the disturbance, modelling its effect and adding dynamic compensation (lead-lag) so the correction arrives with the right timing.
- **Feedforward-feedback control** combines the two: feedforward handles measured disturbances and feedback trims the remaining error.
- **Ratio control** keeps two flows in a fixed proportion, for example fuel and air, or concentrate and diluent. One flow is measured and the set point of the other is computed as a ratio times it.

## Quick self-check
1. **What is offset and which mode removes it?** A steady-state error left by proportional control; integral action removes it.
2. **Why does derivative amplify noise?** It differentiates the error, and noise has a high rate of change.
3. **What does ratio control maintain?** A fixed proportion between two flow rates.
