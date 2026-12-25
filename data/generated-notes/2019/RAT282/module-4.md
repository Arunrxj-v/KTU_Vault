# Introduction to Industrial Automation (RAT282) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers sequence control and programmable logic controllers, from architecture and ladder programming to timers, counters and program-control instructions. It then discusses SCADA, DCS and the communication links and protocols that connect them.

## Sequence Control and Logic Elements
- Sequence control steps through states using logic and sequencing elements such as relays, timers, counters and sequencers.
- Logic elements: AND, OR, NOT, NAND, NOR, XOR; sequencing forms: selective, parallel and loop.
- PLCs replaced relay panels because they are programmable, compact, diagnostic and easy to modify.

## PLC Architecture
- Components: CPU, memory (program and data), input/output modules, power supply, programming device and communication interface.
- Operation cycle: read inputs → execute program → update outputs (scan cycle); scan time affects response speed.
- Configurations: fixed (compact) or modular; I/O may be discrete, analog or special-purpose.

## PLC Ladder Diagram and Relay Logic
- A ladder diagram uses rungs with contacts and coils; the left rail is the "hot" side and the right rail the neutral side.
- Relay logic is the equivalent hard-wired circuit; ladder programming mirrors it closely.
- Series contacts implement AND, parallel contacts implement OR; sealing (latching) keeps state after a momentary input.

## Analog and Digital I/Os, Timers, Counters, Program Control
- Digital I/O handles on/off devices; analog I/O handles 4–20 mA or 0–10 V signals scaled to engineering units.
- Timers: TON (on-delay), TOF (off-delay), RTO (retentive on-delay); counters: CTU (up), CTD (down), with reset.
- Program control instructions: jumps, subroutines, interrupts and master control relay (MCR).

## Case Studies in PLC Ladder Programming
- Standard examples: conveyor with start/stop and latching, traffic light sequence, bottle filling with sensor and timer, motor forward/reverse with interlock, and elevator control.
- Approach: define the I/O list, draw a sequence or state diagram, write the ladder rungs, then simulate and test.

## SCADA: Building Blocks, RTU and HMI
- SCADA = Supervisory Control and Data Acquisition; it supervises distributed field devices and presents data to operators.
- Building blocks: field devices/PLCs/RTUs, communication network, master station or SCADA server, HMI, database/historian and alarm handling.
- An RTU collects field signals and executes simple control at a remote site; an HMI displays process graphics, alarms and trends.
- Functions: monitoring, alarms, trending, logging and remote control.

## DCS Architecture
- A Distributed Control System has multiple controllers distributed near the process, connected by a network to operator stations.
- Layers: field instruments, controllers, communication network, operator and engineering stations.
- Used in continuous process industries; advantages include redundancy, scalability and centralized supervision with distributed control.

## PLC to SCADA/DCS Communication
- Physical links: RS-232 (point-to-point, short distance) and RS-485 (multidrop, longer distance, differential signaling).
- Modbus is a master/slave protocol; ASCII encodes messages as characters, while RTU uses compact binary frames with a CRC.
- OPC standardizes data exchange between SCADA and devices or software; modern OPC UA adds security and platform independence.

## Quick self-check
1. What is the PLC scan cycle? Read inputs, execute the program, update outputs, then repeat.
2. What is the difference between Modbus ASCII and RTU? ASCII sends messages as text characters; RTU sends compact binary frames with a CRC.
3. What is an RTU used for? Collecting field data and performing local control at remote sites for SCADA.
