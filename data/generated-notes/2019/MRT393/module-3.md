# Drives And Control System For Automation (MRT393) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers AC motor drives: the induction motor and the synchronous motor, the scalar and vector control strategies used with them, and the voltage-source inverter that feeds them. AC drives dominate modern automation because of robustness and low maintenance.

## Induction motor fundamentals
The three-phase induction motor has a rotating stator field at synchronous speed n(s) = 120 f / p. Slip is:

s = (n(s) - n(r)) / n(s)

The torque-speed curve has a low-slip linear region, a breakdown (maximum) torque, and a high-slip region.

Key points:
- Rotor frequency is s*f, which determines rotor losses.
- Torque is proportional to the square of stator voltage in the normal region.
- The motor is simple and rugged but its speed is not naturally adjustable.

## Scalar (V/f) control
Keeping the voltage-to-frequency ratio constant maintains approximately constant stator flux:

V / f = constant

Key points:
- Simple, cheap, open-loop; adequate for fans and pumps.
- At low speed, the stator resistance drop reduces flux, so voltage boost is added.
- Does not control torque directly, so dynamics are sluggish.

**Exam tip:** explain why constant V/f keeps flux constant using the emf equation E = 4.44 * f * N * phi.

## Vector (field-oriented) control
Field orientation resolves the stator current into a flux-producing component I(d) and a torque-producing component I(q):

T = k * phi(r) * I(q)

Key points:
- Rotor flux angle is estimated from measured currents and speed, or measured directly.
- With I(d) fixed for flux and I(q) commanding torque, an induction motor behaves like a separately excited DC motor.
- Requires fast current control and accurate angle estimation.

## Synchronous motor and PMSM drives
The synchronous motor runs at exactly synchronous speed; torque is controlled through the torque angle or, in PMSM drives, through I(q) with the rotor position known.

Key points:
- Permanent-magnet motors give high efficiency and torque density.
- Position sensors (encoder/resolver) or sensorless estimation are required for vector control.
- Field weakening extends speed range above base speed.

## Voltage-source inverter
A three-phase VSI converts the DC link into PWM waveforms using six switches.

- **Sinusoidal PWM:** compares a sinusoidal reference with a triangular carrier.
- **Space-vector PWM:** selects among eight switching vectors; better DC utilization.
- **Multilevel inverters:** reduce harmonics for medium-voltage drives.

Key points:
- Modulation index controls the fundamental voltage.
- Dead time prevents shoot-through but distorts low-voltage output.
- Braking is handled by a chopper and resistor or by regeneration to the DC link.

## Quick self-check
1. Define slip. Answer: (n(s) - n(r)) / n(s).
2. Why keep V/f constant? Answer: to keep stator flux approximately constant.
3. What does field orientation control separately? Answer: flux current I(d) and torque current I(q).
