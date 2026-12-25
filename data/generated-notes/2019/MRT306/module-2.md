# Industrial Hydraulics & Pneumatics (MRT306) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Pneumatics uses compressed air; hydraulics uses pressurised oil. This module compares the two, explains metering circuits for speed control, and works through typical circuits: limit-switch cylinder control, pressure-switch reciprocation and dual-cylinder sequencing.

## Hydraulic versus pneumatic systems

| Aspect | Hydraulic | Pneumatic |
|---|---|---|
| Working fluid | Oil (incompressible) | Air (compressible) |
| Pressure range | High (up to 300+ bar) | Low (typically 6-10 bar) |
| Force | Very high | Moderate |
| Positioning | Precise, stiff | Poor (springy air) |
| Speed | Moderate, controlled | Fast, but less uniform |
| Efficiency | Better for high force | Compressor losses, but clean |
| Leakage/cleanliness | Oil leaks, contamination sensitive | Clean, exhausts to atmosphere |
| Cost | Power unit, oil, filtration | Compressor, dryer, filters |

**Advantages of hydraulics over pneumatics:** much higher force and pressure, better stiffness and positioning accuracy, smoother controlled motion under load, and better efficiency for high-power applications. Pneumatics wins on cleanliness, speed, simplicity, lower cost and safety (no oil fire hazard).

**Past KTU question:** What are the advantages of using hydraulics over pneumatics? Compare hydraulic and pneumatic power systems.

## Speed control: meter-in, meter-out and bleed-off

Cylinder speed is controlled by throttling flow with a needle valve and a check valve (a flow control valve):

- **Meter-in** - throttle at the cylinder inlet. Limits the flow entering the cylinder; good for resistive loads, but a negative (runaway) load can make the cylinder uncontrolled.
- **Meter-out** - throttle at the outlet. The cylinder has back pressure, giving smooth control with overrunning loads. Less efficient and can cause overheating.
- **Bleed-off** - a throttle bleeds part of the pump flow to tank in parallel with the cylinder. Cheap, but speed depends on load pressure and is affected by pump pressure variations.

**Past KTU question:** Describe the working of metering in a hydraulic circuit with a suitable sketch; describe meter-in, meter-out and bleed-off circuits with diagrams.

## Limit-switch control of a cylinder

A double-acting cylinder with a 4/2 directional valve controlled by limit switches at each end. Pressing the start switch energises the valve solenoid to extend the cylinder; the extended limit switch de-energises it (spring return) or energises retraction; the retracted switch stops the cycle. Relay contacts implement the logic, and a latch keeps the cycle running until a stop input.

**Past KTU question:** Illustrate and explain limit-switch-based control of a hydraulic cylinder.

## Pressure-switch reciprocation

A pressure switch detects when the cylinder pressure reaches a set value at the end of stroke, and its contact switches the solenoid via a relay, reversing the valve. A relay ladder shows: `START` latches the run relay; pressure switch `PS1` in the extend path drops out the extend solenoid and picks up the retract solenoid; a second pressure switch reverses again. This produces continuous reciprocation.

**Past KTU question:** With a neat sketch of a hydraulic circuit and relay ladder diagram, explain the electric control for reciprocation of a cylinder using a pressure switch.

## Dual-cylinder sequencing

For the sequence `A+ B+ B- A-` (A extends, B extends, B retracts, A retracts), each motion is initiated by the limit switch of the previous one:

- Start -> A+ solenoid.
- `a1` (A extended) -> B+.
- `b1` (B extended) -> B-.
- `b0` (B retracted) -> A-.
- `a0` (A retracted) -> cycle complete or restart.

Limit switches `a0, a1, b0, b1` provide the interlock. Ladder logic implements the same chain with latches; opposing solenoids must be interlocked to prevent simultaneous energisation.

**Past KTU question:** Discuss the ladder diagram connection for a dual-cylinder sequencing circuit for the sequence A+ B+ B- A-.

## Quick self-check

1. Why is meter-out preferred for overrunning loads?
Answer: Back pressure prevents the cylinder from running away.
2. Give two advantages of hydraulics over pneumatics.
Answer: Higher force/pressure and better positioning stiffness.
3. In a sequence A+ B+ B- A-, what starts B-?
Answer: The extended limit switch of cylinder B (b1).
