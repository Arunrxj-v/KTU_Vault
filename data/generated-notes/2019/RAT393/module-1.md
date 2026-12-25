# Plc And Scada (RAT393) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Module 1 introduces the programmable logic controller: what it is, how it is built, how it scans a program, and where it fits in industrial automation. It provides the vocabulary needed for programming in Module 3 and SCADA in Module 4.

## What is a PLC?

A programmable logic controller is an industrial digital computer that reads inputs, executes a user program, and drives outputs to control machines and processes. It is designed for rugged environments, deterministic timing, and easy modification compared with relay panels.

Key features:

- Cyclic execution (the scan cycle) gives predictable response.
- Ladder-logic programming, close to relay schematics.
- Modular I/O that can be expanded and replaced.
- Built-in diagnostics, communication ports and watchdog timers.
- Rugged construction for temperature, vibration and electrical noise.

## Architecture

A PLC has:

1. A processor (CPU) with program and data memory.
2. Input modules (digital and analog) that condition sensor signals.
3. Output modules (relay, transistor or triac) that drive actuators.
4. A power supply.
5. A programming device and communication interface.

The CPU reads inputs into an image table, solves the logic, writes the output image, then updates the physical outputs. This is the scan cycle: input scan → program scan → output scan → housekeeping.

## Operation and scan time

Scan time is the time for one complete cycle, typically a few milliseconds. It determines the fastest response to an input change. For a fast event, an interrupt or a high-speed counter can be used instead of the ordinary scan. Watchdog supervision stops the PLC if the program hangs.

## PLC versus relay control

- Relay panels are hard-wired; a PLC changes logic in software.
- A PLC is smaller, easier to troubleshoot, and can be networked and connected to a SCADA.
- Relay logic is simpler and cheaper for very small, fixed installations, and needs no programming.
- PLCs offer timers, counters, arithmetic and communication that relay panels cannot match.

## Applications

Machine tools, packaging lines, material handling, water treatment, power plants, bottling and process industries. A PLC can run standalone or as a remote unit under a SCADA master.

**Exam tip:** Draw the block diagram (input → CPU → output with memory and power supply) and label the scan cycle; this is a common short-answer question.

## Quick self-check

1. What is the scan cycle? Answer: input scan, program execution, output update and housekeeping, repeated continuously.
2. Give two advantages of a PLC over relay logic. Answer: reprogrammable logic and easier diagnostics/communication.
3. What does the input image table hold? Answer: a stored copy of the input states used during the program scan.
