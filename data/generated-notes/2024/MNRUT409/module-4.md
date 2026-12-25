# INDUSTRIAL ROBOTICS (MNRUT409) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview

This module moves from theory to factory use: material handling (transfer, machine loading and unloading), processing operations (spot welding, arc welding, spray coating), assembly and inspection automation. For each application the emphasis is on what the robot must do, which robot features matter, and how the work cell is organised.

## Material Handling – General Considerations

**Definition:** Material handling is the movement of parts, tools or containers between locations without changing their form.

- Part weight, size, shape and surface finish decide the gripper and payload.
- Required cycle time, reach and accuracy decide the robot size and speed.
- Part presentation (conveyor, pallet, magazine) must be consistent and locatable.
- The environment (dust, heat, coolant) affects protection class and sensor choice.
- Safety fences, interlocks and light curtains are needed because the arm moves at speed.
- Gripper design, gravity and inertia during acceleration limit handling speed.

**Exam tip:** List at least five considerations with one sentence each; this is a standard 6-mark question.

## Material Transfer Applications

**Definition:** Pick-and-place of parts from one location to another (machine to conveyor, conveyor to pallet).

- Usually point-to-point control with simple grippers.
- Sensors confirm part presence before pick and release after place.
- Palletising and depalletising are common variants.
- Cycle time dominates the economics; minimising path length and gripper action time helps.

## Machine Loading and Unloading

**Definition:** The robot transfers parts into and out of a machine tool, press or furnace.

- The robot must synchronise with the machine's door, chuck and cycle interlocks.
- Double-hand grippers reduce cycle time by exchanging the finished part for a blank in one move.
- Part seating and orientation must be verified, often with force or position sensors.
- The robot frees the operator from repetitive, hazardous work.

## Processing Operations – Spot Welding

**Definition:** Resistance spot welding joins sheet metal by passing a large current through the work between two electrodes; the robot positions the welding gun.

- The weld nugget forms where current heats the contact resistance.
- A heavy spot-welding gun is carried by a high-payload robot, typically six-axis articulated.
- The controller sequences electrode close, squeeze, weld current, hold and open.
- Weld schedule (current, time, force) is set on the welding controller; the robot controls position and timing.

**Exam tip:** Contrast with arc welding: spot welding is discrete and PTP-dominated, arc welding is a continuous seam requiring CP control.

## Continuous Arc Welding and Welding Robot Features

**Definition:** Arc welding joins metals by an electric arc that melts the electrode and the work, producing a continuous seam.

- Requires continuous-path control at constant travel speed and torch angle.
- The welding package includes torch, wire feeder, shielding-gas supply, power source and cooling.
- Seam-tracking sensors (vision, laser, through-arc sensing) compensate for part mismatch and distortion.
- Torch-to-work distance, weaving pattern, travel speed and gas flow are the key process variables.

**Features of a welding robot:** high accuracy and repeatability, CP control, adequate payload for the torch and cables, hollow wrist for cable routing, protection from spatter and heat, integration with the welding controller, and safety shielding from arc flash and fumes.

## Spray Coating

**Definition:** The robot moves a spray gun over a surface to apply paint, primer or powder.

- Continuous-path control is essential to keep the gun at constant stand-off distance and orientation.
- Electrostatic spraying charges the paint so it is attracted to the grounded part, improving transfer efficiency.
- Robots live in spray booths with ventilation, explosion-proofing and solvent-resistant protection.
- Flow rate, atomising air, fan pattern and gun speed determine film thickness; uniformity is the quality criterion.
- Robot spraying improves consistency and removes operators from a hazardous environment.

**Exam tip:** Mention electrostatic charging, constant stand-off, booth/explosion safety and film uniformity.

## Assembly – Part Presentation Methods

**Definition:** How parts are delivered to the assembly station.

- **Bowl feeders** orient small parts vibratorily and feed them in a stream.
- **Magazines** hold parts in a fixed array for pick-up.
- **Pallets and trays** present parts in known positions.
- **Conveyors** deliver parts continuously or in indexed steps.
- **Bin picking** uses vision to locate randomly piled parts.

## Assembly Methods

**Definition:** Strategies for joining parts.

- **Peg-in-hole insertion** with chamfers, compliance (RCC, remote centre compliance) and force sensing.
- **Press-fit, screw-driving, riveting and snap-fit** operations using specialised end effectors.
- **Force-controlled assembly** corrects misalignment using measured contact forces.
- **Vision-guided assembly** locates and aligns parts before insertion.

**Exam tip:** Explain why compliance and force control matter: a rigid position-controlled robot cannot safely insert a peg with small clearance.

## Inspection Automation

**Definition:** Using robots to position sensors for quality checking.

- Contact sensors: touch probes for dimensional measurement (coordinate measuring).
- Non-contact sensors: machine vision (presence, dimension, surface defects), laser scanners, ultrasonic and eddy-current probes.
- The robot provides repeatable positioning of the sensor; the inspection system performs the measurement.
- Inspection can be in-process (on the assembly line), on finished parts, or in hazardous environments.
- Benefits: consistency, high throughput, data logging, and removing subjective human judgement.

**Exam tip:** Distinguish the robot's role (positioning) from the sensor's role (measurement), and give at least two sensor examples.

## Quick self-check

1. Why does arc welding require continuous-path control? — The seam quality depends on a continuous, constant-speed torch path, not just the end points.
2. What is the advantage of a double-hand gripper in machine loading? — It swaps the finished part for a blank in one motion, reducing cycle time.
3. Name two part presentation methods for assembly. — Bowl feeder and pallet/tray (also magazine or conveyor).
