# Industrial Automation (MRT294) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Industrial automation replaces or assists human effort in manufacturing and process control with mechanical, electrical and computer-based systems. This module defines automation, classifies its forms, describes the automation hierarchy and explains the economic and safety reasons for automating.

## Definition and need

Automation is the use of control systems - such as computers, PLCs, robots and feedback devices - to operate machinery and processes with minimal human intervention.

Reasons to automate:

- **Productivity** - higher throughput and consistent cycle times.
- **Quality** - repeatability reduces variation and rejects.
- **Safety** - removes operators from hazardous environments.
- **Cost** - lower labour cost per unit, though capital cost rises.
- **Flexibility** - programmable systems handle product changes.

**Exam tip:** A balanced answer mentions both benefits and drawbacks (capital cost, skill requirements, maintenance, reduced flexibility if over-specialised).

## Types of automation

**Fixed (hard) automation** uses dedicated equipment for a single task at very high volume, for example transfer lines and mechanical cams. High output and low unit cost, but no flexibility.

**Programmable automation** uses reprogrammable controllers and robots for batch production, where the product changes in batches. Examples: CNC machines, PLC-controlled lines.

**Flexible automation** extends programmable automation so that product mix and sequence can change with little setup time. It underlies flexible manufacturing systems (FMS).

A useful classification formula is the volume-variety relation: fixed automation suits high volume/low variety, flexible automation suits lower volume/higher variety.

## Levels of automation

Industrial control is usually described as a hierarchy:

1. **Field level** - sensors, actuators, valves, drives.
2. **Control level** - PLCs, DCSs, motion controllers.
3. **Supervisory level** - HMI and SCADA.
4. **Manufacturing execution (MES)** - scheduling, quality, traceability.
5. **Enterprise level** - ERP, planning and business systems.

Data flows upward as status and production information, and commands flow downward as setpoints and recipes.

## Benefits, economics and safety

Automation is justified by payback analysis: capital cost versus savings in labour, energy, scrap and downtime. Non-economic factors - operator safety, statutory requirements, product quality - often dominate. Safety automation uses emergency stops, interlocks, light curtains and safety relays or safety PLCs, ideally designed independently of the production control.

## Evolution and trends

From mechanical cams and relay logic, through PLCs and DCSs, to networked and now cyber-physical systems (Industry 4.0) with IIoT, digital twins, edge analytics and collaborative robots. The modern trend is not full automation but human-machine collaboration with data-driven optimisation.

## Quick self-check

1. Distinguish fixed and flexible automation.
Answer: Fixed automation is dedicated to one product at high volume; flexible automation can change product and sequence with little setup.
2. List the levels of the automation hierarchy.
Answer: Field, control, supervisory (HMI/SCADA), MES, enterprise/ERP.
3. Give three reasons for automating a process.
Answer: Increased productivity, consistent quality, and improved operator safety - also reduced unit cost.
