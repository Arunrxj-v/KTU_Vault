# Advanced Numerical Controlled Machining (MET398) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview

This module introduces numerical control (NC): what it is, how an NC system is structured, where CNC is applied, why it is preferred to conventional machining, and how it developed. It also covers the machining capability of CNC machines and the methods used to improve accuracy and productivity.

## Principles of numerical control

- NC is control of machine tool motion by a set of instructions in alphanumeric form (a part program).
- The program contains geometry (coordinates), process data (feed, speed, tool) and machine functions (spindle, coolant).
- The control unit reads the program, processes it and drives the axes through servos or steppers.
- Modern machines are CNC, where a dedicated computer performs interpolation and compensation, while NC originally used hard-wired logic and punched tape.

**Exam tip:** Classic definition - NC is a form of programmable automation in which the process is controlled by numbers, letters and symbols.

## Structure of NC systems

- Program input (keyboard, USB, Ethernet, DNC), a machine control unit (MCU), and the machine tool with its axes and spindle.
- The MCU contains data processing, interpolation and feedback control circuitry.
- Feedback elements (encoders, resolvers, tachometers) close the position and velocity loops on closed-loop machines.
- The structure is hierarchical: program - controller - drives - mechanical elements - workpiece.

## Applications and advantages of CNC machines

- Applications: milling, turning, drilling, grinding, EDM, laser and waterjet cutting, sheet metal working.
- Advantages: repeatability, complex geometry, reduced setup for repeat batches, consistent quality, less operator skill dependence, easy design changes and integration with CAD/CAM.
- It saves jigs and fixtures, reduces scrap and enables lights-out operation.
- Disadvantages: high capital cost, need for skilled programming and maintenance, and higher idle risk.

## Historical developments and future trends

- From Jacquard looms and punched cards to the first NC milling machine in the 1950s, then CNC after the microprocessor, and now DNC, CAD/CAM, adaptive control, and Industry 4.0 connectivity.
- Future trends: digital twins, IoT monitoring, AI-assisted process optimisation, additive/hybrid machines and collaborative robotics.
- Controller openness, cloud programming and predictive maintenance are growing.
- The trend is towards higher accuracy, faster axes and greater autonomy.

## Ordinary machine tools versus NC machines

- Conventional machines need a skilled operator to set feeds, depths and positions continuously; NC executes a stored program.
- NC gives higher repeatability, complex contour capability, lower dependence on operator skill and less inspection.
- Conventional machines are cheaper and simpler to repair; NC is better for medium and complex batches.
- NC tooling is often preset off the machine to reduce downtime.

## Machining capabilities

- Contouring in 2, 3, 4 and 5 axes, helical milling, circular interpolation, tapping, boring and turning of complex profiles.
- Rigid machines can take heavy roughing cuts; high-speed spindles handle finishing of hardened dies.
- Capabilities depend on machine stiffness, spindle power, control resolution and tooling.

## Methods for improving accuracy and productivity

- Accuracy: thermal compensation, ball screws and preloaded nuts, linear scales, rigidity of structure, error mapping, tool presetting and in-process gauging.
- Productivity: higher spindle speeds and feed rates, automatic tool changers, pallet changers, adaptive control, optimised toolpaths and reduced non-cutting time.
- Also: quick-change fixtures, probing for setup, and lights-out automation.

## Quick self-check

1. **What is the main difference between NC and CNC?** CNC uses a computer for control and compensation, while NC used hard-wired logic and tape.
2. **Name two methods to improve CNC accuracy.** Linear scales and thermal compensation.
3. **Why is CNC preferred for complex contours?** It interpolates multi-axis motion from a program with high repeatability.
