# Process Control Instrumentation (IC308) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module moves from analogue controllers to programmable and distributed systems: the PLC that automates machines, the DCS that controls a plant, and the SCADA that supervises remote sites.

## Programmable logic controller (PLC)
**PLC versus relay:** a PLC is reprogrammable, compact, reliable and easy to debug and communicates over networks, while a relay panel is hard-wired and laborious to modify.

**Evolution:** from relay replacement in the 1970s to modular, networked, high-speed controllers with analogue and communication capability.

**Functions:** digital and analogue I/O, logic, timing, counting, arithmetic, PID and communication. **Advantages:** rugged for factory environments, flexible, scalable and self-diagnosing.

**PLC programming** is based on the ladder diagram, with rungs of contacts and coils. Instructions include on/off instructions (examine-if-closed, examine-if-open, output), internal relays, jump instructions, data handling and data manipulation, arithmetic and comparison, PID and other important instructions. **Timers** (on-delay, off-delay, retentive) and **counters** (up, down) implement delays and batch counting.

A classic rung latches a motor on: a normally-open start contact in parallel with the motor's own seal-in contact feeds a normally-closed stop contact and then the motor coil. Pressing start energises the coil, the seal-in keeps it energised after release, and pressing stop breaks the path.

## Distributed control system (DCS)
A DCS is a control system distributed over many controllers linked by a communication network, used mainly for continuous process plants.

**Evolution:** from centralised computer control to distributed microprocessor-based controllers with operator stations.

**DCS flow sheet symbols** follow the standard instrument tag conventions (circles with letters such as TIC or FIC).

**Architecture:** field I/O and controllers, a communication network, operator stations, an engineering workstation, a historian, and redundancy for availability. Controllers are distributed close to the process, which shortens wiring, limits the impact of a single failure and lets the plant keep running while one loop is maintained.

## SCADA
SCADA (supervisory control and data acquisition) supervises geographically spread processes. It consists of remote terminal units (RTUs) or PLCs, a communication system, a master station and an HMI.

**Supervisory computer functions** include data acquisition, monitoring, alarms, trending, operator commands, reporting and coordination with DCS configuration. Typical SCADA applications are power grids, water distribution, oil and gas pipelines and transport systems. In short, the DCS does local continuous control while SCADA does wide-area supervision.

## Quick self-check
1. **Main advantage of a PLC over a relay panel?** It is reprogrammable, so logic changes need no rewiring.
2. **What does an on-delay timer do?** It turns its output on after a preset delay from the input.
3. **How does a DCS differ from SCADA?** A DCS controls a plant locally with distributed controllers; SCADA supervises remote sites over communications.
