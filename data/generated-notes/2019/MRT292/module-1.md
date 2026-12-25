# Micro Mechatronic Systems (MRT292) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Mechatronics is the synergistic integration of mechanical engineering, electronics, control engineering and computer science. Micro mechatronics applies the same integration at millimetre and micrometre scale, where sensors, actuators and computing are often built on a single chip or in a small hybrid package. This module defines the field and introduces the system-level design method used in the rest of the notes.

## Mechatronics: definition and elements

Mechatronics is the interdisciplinary design of intelligent mechanical systems that combine mechanical components with sensors, actuators, microprocessors and control software.

Key elements:

- **Mechanical subsystem** - structure, mechanisms and machine elements that carry loads and motion.
- **Sensing subsystem** - transducers that measure position, force, temperature, flow or other physical variables.
- **Actuation subsystem** - electric, hydraulic, pneumatic or micro-actuators that produce motion.
- **Control and computing subsystem** - microcontroller or DSP, embedded software and control algorithms.
- **Power and interface electronics** - drivers, signal conditioning and communication.

A useful block picture is: physical process -> sensors -> signal conditioning -> controller -> power driver -> actuators -> physical process, closed through feedback. For a plant `G(s)` and controller `K(s)` the closed-loop response is

`y(s) = G(s)K(s) / (1 + G(s)K(s)) * r(s)`

**Exam tip:** Be ready to draw the generic mechatronic system block diagram and label all five subsystems - it is a standard short-answer question.

## Micro mechatronics

Micro mechatronics deals with mechatronic systems whose characteristic dimensions are in the micrometre range. Typical features:

- Sensors and actuators fabricated by silicon micromachining (MEMS).
- Very small inertia, hence high resonant frequencies and fast response.
- Surface forces (electrostatic, stiction, capillary) dominate over weight.
- Tight coupling between electronics and mechanics, often co-fabricated.

Examples include the MEMS accelerometer in a phone, the inkjet print head, micromirrors in projectors, micro-grippers and lab-on-a-chip devices.

## Design methodology

A typical micro mechatronic design flow:

1. **Requirements** - function, range, resolution, bandwidth, power and cost.
2. **Conceptual design** - choose the sensing and actuation principle and the control architecture.
3. **Modelling and simulation** - mechanical, electrical and control models, often coupled.
4. **Prototyping** - microfabrication or hybrid assembly.
5. **Testing, calibration and reliability assessment.**

Key points:

- Scaling laws change the dominant physics; a design that works at macroscale may fail at microscale.
- Packaging is often the largest cost and a common failure source.
- Design for calibration and test from the beginning.

## Applications and trends

Micromechatronic systems appear in automotive safety (accelerometers, pressure sensors), consumer electronics (gyroscopes, microphones), medical instruments and precision manufacturing. Emerging directions are wearable sensing, soft micro-robotics and heterogeneous integration of MEMS with CMOS.

## Quick self-check

1. Define mechatronics.
Answer: The synergistic integration of mechanical systems with electronics, control and software to build intelligent machines.
2. Name the five subsystems of a mechatronic system.
Answer: Mechanical, sensing, actuation, control/computing, and power/interface electronics.
3. Why do scaling laws matter in micro mechatronics?
Answer: Surface forces dominate over inertial forces at small scale, changing how sensors and actuators work.
