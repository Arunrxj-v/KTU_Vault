# INDUSTRIAL AUTOMATION (RAT305) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers sequence control with programmable logic controllers, motion control devices, and SCADA/DCS architectures for industrial automation.

## Sequence control and programmable controllers
Logic control and sequencing elements include contacts, coils, timers, counters and latches; sequence control executes steps in order according to conditions.

**PLC architecture:** input module, processor (CPU), memory, output module, power supply and programming device. The PLC repeats a scan cycle: input scan → program execution → output update.

- **Ladder diagram:** rungs with contacts (XIC, XIO) and coils (OTE); series is AND, parallel is OR.
- **Relay logic** (hardwired relays) is directly translated into ladder logic.
- **Digital I/O:** ON/OFF signals; **analog I/O:** 4-20 mA or 0-10 V signals through A/D and D/A modules.
- **Timers:** TON (on-delay), TOF (off-delay), RTO (retentive); **counters:** CTU (count-up), CTD (count-down).
- **Program control instructions:** jump, subroutine, master control reset.
- **Case studies:** traffic-light control with timers, a conveyor with counters, tank level control with analog input and comparators.

**Exam tip:** Practice classic ladders - motor start-stop with overload latch, traffic light sequence, and a hopper filled by count.

## Motion controllers
- **VFD (Variable Frequency Drive):** controls induction motor speed by varying frequency and voltage; synchronous speed \(n_s=120f/P\).
- **External relays and contactors:** contactors switch motor power, overload relays protect the motor, and interlocks prevent simultaneous forward and reverse.

## SCADA
**SCADA (Supervisory Control and Data Acquisition)** supervises and controls distributed processes. Its building blocks are:

- field devices
- RTUs or PLCs
- a communication network
- the master station (MTU)
- HMI (Human Machine Interface)

The **RTU (Remote Terminal Unit)** acquires field data and executes commands at remote sites; the **HMI** presents operator screens, alarms and trends. Core functions: data acquisition, alarm handling, trending, logging and remote control.

## DCS and PLC-SCADA interfacing
**DCS (Distributed Control System):** distributed controllers across the plant with central operator stations; levels - field, control and supervisory/operator; used in process industries such as refineries and power plants.

Interfacing PLC to SCADA/DCS:
- **RS232:** point-to-point, short distance.
- **RS485:** multidrop differential bus, up to about 1200 m.
- **Modbus:** master-slave protocol - Modbus RTU (binary over serial) or Modbus ASCII (readable characters); data types: coils, discrete inputs, input registers, holding registers.
- **OPC (Open Platform Communications):** standard software interface for exchanging data among PLC, SCADA and historian.

**Exam tip:** A classic 9-mark question compares SCADA (supervisory, wide-area, RTU-based) with DCS (integrated plant control); a table on scale, architecture and application scores well.

## Quick self-check
1. Order of the PLC scan cycle? → Input scan, program execution, output update.
2. What is the advantage of RS485 over RS232? → Multidrop capability and longer distance.
3. What is OPC? → A standard software interface for plant data exchange.
