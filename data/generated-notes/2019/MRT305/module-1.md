# Plc & Data Acquisition Systems (MRT305) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

The programmable logic controller is a rugged industrial computer that executes user logic against field inputs and outputs. This module describes its architecture, the scan cycle, its I/O modules and how a PLC fits into an industrial control system.

## PLC architecture

A PLC consists of:

- **Central processing unit (CPU)** - executes the user program, manages memory and diagnostics.
- **Memory** - program memory (ladder/statement list), data memory (bits, words, timers, counters), and system memory.
- **Input modules** - convert field signals (24 V DC, 110/230 V AC, 4-20 mA, thermocouple) into logic-level values, with optical isolation.
- **Output modules** - relay (AC/DC, slow, for large loads), transistor (DC, fast, for solid-state loads) or triac (AC).
- **Power supply** - converts mains to the internal rails and often provides 24 V field power.
- **Communication interfaces** - Ethernet, serial, fieldbus, programming port.
- **Programming device** - laptop with PLC software, or handheld programmer.

**Past KTU question:** Draw the architecture of a PLC, and explain the main components with a block diagram.

## Scan cycle and memory map

The PLC repeats a cycle:

1. **Input scan** - copy input terminals into the input image table.
2. **Program scan** - solve rungs from top to bottom, reading and writing the image tables.
3. **Output scan** - copy the output image table to the output terminals.
4. **Communication/housekeeping** - update diagnostics, watchdog.

Because inputs are only read once per cycle, a pulse shorter than the scan time may be missed; use interrupt inputs or high-speed counters for fast events. Outputs also update only at the end of the cycle, which matters for time-critical interlocks.

**Exam tip:** The scan cycle and its timing are very commonly asked - know it as a timing diagram.

## I/O modules: analog and digital

- **Digital input** - 24 V DC sinking/sourcing, optocoupler isolation, input filters of a few milliseconds.
- **Digital output** - transistor (fast, limited current), relay (isolated, slow, mechanical life), triac.
- **Analog input** - 4-20 mA, 0-10 V, RTD/thermocouple; the PLC converts via an ADC (commonly 12-16 bit) into raw counts, then scales to engineering units: `EU = (raw - raw_min) * (EU_max - EU_min)/(raw_max - raw_min) + EU_min`.
- **Analog output** - PWM or DAC-based 4-20 mA drive.
- **Special modules** - high-speed counter, motion control, weighing, communication.

**Past KTU question:** Describe the functioning of analog and digital modules of PLC.

## PLC in the control system

PLCs can be standalone, networked with other PLCs, or connected to SCADA/HMI and MES. They are programmed with ladder diagrams, function block diagrams, structured text or instruction lists (IEC 61131-3). Remote I/O lets the CPU sit in a cabinet while modules are distributed near the machines.

Key advantages: ruggedness, deterministic scan, easy reprogramming, modular expansion, diagnostics and long service life. Limitations: memory and computing limits compared with a PC, and scan-time determinism can be a constraint for very fast processes.

## Quick self-check

1. List the main parts of a PLC.
Answer: CPU, memory, input modules, output modules, power supply, communication interfaces and programming device.
2. What is the scan cycle?
Answer: Input scan, program scan, output scan, housekeeping - repeated continuously.
3. Why are PLC inputs optically isolated?
Answer: To protect the CPU from field voltage transients and to break ground loops.
