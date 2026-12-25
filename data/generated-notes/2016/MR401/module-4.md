# Advanced Automation Systems (MR401) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers the control side of automation: continuous process control and the standard control modes, computer control architectures used in manufacturing, and the advanced automation functions found in production systems.

## Continuous control systems
A continuous control system regulates a variable that can change smoothly - temperature, pressure, flow, level, speed. In **open-loop** control the controller acts without feedback; in **closed-loop** control the measured output is fed back and compared with the setpoint, and the error drives the controller. The general loop is: setpoint → comparator → controller → actuator → process → sensor → feedback.

**Past KTU question:** Write a short note on continuous control system?

## Modes of control
- **Two-position (on-off):** output is fully on or off; simple, but it cycles around the setpoint (hysteresis is added).
- **Proportional (P):** output = Kp × error; there is a steady-state offset, and too high a gain causes oscillation.
- **Integral (I):** output responds to the accumulated error; it eliminates the offset but can slow the response.
- **Derivative (D):** responds to the rate of change; it damps overshoot but amplifies noise.
- **PI and PID:** combined modes that balance speed, stability and zero offset.

The PID equation is u(t) = Kp e + Ki ∫e dt + Kd de/dt. Selection depends on the process: on-off for simple thermal control, PID for precise loops. Tuning methods include Ziegler-Nichols.

**Past KTU question:** Differentiate between different modes of control systems with help of diagrams.

## Computer control in manufacturing
Computer control appears as:
- **Supervisory control:** computer sets points and coordinates, local controllers execute.
- **Direct digital control (DDC):** the computer computes the control output.
- **CNC:** computer numerical control of machine tools.
- **PLC:** programmable logic control of discrete operations.
- **Adaptive control:** machining parameters adjusted from feedback.
- **Hierarchical control:** unit → machine → cell → plant, as in computer-integrated manufacturing.

A manufacturing computer control system also handles scheduling, production monitoring and quality data.

**Past KTU question:** Explain about Computer Control System in a Manufacturing industry.

## Advanced automation functions
Groover identifies three advanced automation functions:
1. **Safety monitoring** - checking hazardous conditions (temperature, pressure, presence, power) and taking protective action.
2. **Maintenance and repair diagnostics** - detecting faults, identifying causes and recommending repairs through status reporting, failure diagnosis and predictive maintenance.
3. **Error detection and recovery** - detecting abnormal conditions, correcting them where possible, or stopping safely and recovering.

Supervisory functions also include **quality control**, **production management** (inventory, scheduling) and **process optimization**. These functions require sensors, a computer and a control interface, and they raise system availability and safety.

**Past KTU question:** Explain each of the advanced automation function in detail.
**Past KTU question:** State the advanced automation functions used in production systems?

## Control hierarchy
The hierarchy runs from the **unit operation** (a single loop) through **machine control** (sequence of operations), **cell control** (coordination of machines), **plant control** (production scheduling) to **enterprise control**. Each level has a different time horizon - milliseconds at the device level, weeks at the plant level.

## Quick self-check
1. **Which control mode eliminates steady-state offset?** Integral.
2. **Which mode responds to the rate of change?** Derivative.
3. **Name the three advanced automation functions.** Safety monitoring, maintenance diagnostics, error detection and recovery.
