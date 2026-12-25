# Advanced Automation Systems (MRT401) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers manufacturing system components, levels of automation, planning principles, continuous versus discrete control and closed-loop elements.

## Components of a manufacturing system
A manufacturing system converts raw material into products using people, machines, materials and methods.
- **Production machines** (machine tools, presses).
- **Material handling system** (conveyors, robots, AGVs).
- **Computer control system** (PLC, CNC, software).
- **Human resources** (operators, engineers).
- **Facilities** (building, power).

**Past KTU question:** Briefly explain the components of a manufacturing system.

**Past KTU question:** Define learning curves. Identify the components of manufacturing system.

## Types of production machines
- **Manual:** the operator provides power and control (hand tools, manual lathe).
- **Semi-automatic:** the machine provides power; the operator loads, unloads and starts the cycle.
- **Automatic:** the machine performs the work cycle; the operator supervises.

**Past KTU question:** Explain the three types of production machines based on worker participation.

**Exam tip:** automation shifts cost from labour to capital and improves repeatability.

## What is programmable automation?
Programmable automation can change its sequence and parameters by program for different products, as in PLC lines, CNC machines and robots.
- Flexible for batch production; reprogramming replaces re-tooling.
- High investment, suited to medium and high volumes.
- Requires skilled programmers and maintenance.

**Past KTU question:** What is programmable automation and explain its features?

## Why automate?
- Increase productivity and reduce unit cost.
- Improve quality and consistency.
- Reduce fatigue and exposure to hazards.
- Handle complex or repetitive tasks.
- Offset labour shortage and rising wages.
- Improve data collection and traceability.

**Past KTU question:** List and explain the reasons for automation.

## The USA principle
- **U - Understand** the existing process completely.
- **S - Simplify** before automating it.
- **A - Automate** what remains.

**Past KTU question:** What is the USA principle? What does each of the letters stand for?

## Ten strategies of automation
1. Specialization of operations. 2. Combined operations. 3. Simultaneous operations. 4. Integration of operations. 5. Increased flexibility. 6. Reorganized production lines. 7. Improved material handling and storage. 8. On-line inspection. 9. Process control and optimization. 10. Plant operations control and computer-integrated manufacturing.

**Past KTU question:** List out the ten strategies of automation systems.

## Continuous versus discrete control
- **Continuous (analog):** regulates smoothly varying variables - flow, temperature, pressure, level - as with PID loops in a chemical plant.
- **Discrete (event-driven):** changes state at discrete instants - relays, PLC ladder logic, sequencing and interlocks.

Continuous control uses real-time feedback; discrete control handles logical events and sequences.

**Past KTU question:** Differentiate between continuous and discrete control systems.

## Closed-loop control elements
- Reference input (set point).
- Comparator (error detector).
- Controller (P, PI, PID).
- Actuator and plant/process.
- Sensor/feedback element.
- Disturbance input.

**Past KTU question:** With the help of a neat sketch briefly explain the basic elements of closed loop control system.

**Exam tip:** draw the block diagram and define error = reference - feedback.

## Work cycle programs
A work cycle program defines the action sequence on one part: load, clamp, feed, machine, retract, unclamp, unload. Features include sequencing, conditional branching, timers, subroutines, interlocks and fault handling.

**Past KTU question:** List and explain the features of work cycle programs used in Automation systems.

## Limitations of a manufacturing system
- Fixed capacity and long changeover times.
- Bottlenecks and unbalanced workloads.
- Dependence on skilled labour and maintenance.
- Quality variation and scrap.
- Inventory and material handling inefficiency.

**Past KTU question:** List the limitations of a manufacturing system.

**Past KTU question:** What are the limitations and capabilities of a manufacturing plant?

Capabilities include high volume, consistent quality, economies of scale and flexible reconfiguration.

## Quick self-check
1. What does USA stand for? Answer: Understand, Simplify, Automate.
2. Give one difference between continuous and discrete control. Answer: continuous regulates smooth variables with feedback; discrete handles logical events and sequences.
3. Name the three machine types by worker participation. Answer: manual, semi-automatic, automatic.
