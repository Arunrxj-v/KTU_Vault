# PLC and Distributed Control Systems (RAT423) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers PLC programming languages and typical instructions, then PLC networking and industrial protocols, and ends with the case studies listed in the syllabus.

## PLC programming languages (IEC 61131-3)
- **Ladder diagram (LD)** - graphical rungs resembling relay circuits; contacts and coils; the most common language.
- **Function block diagram (FBD)** - blocks connected by signal lines (AND, OR, PID, timers).
- **Sequential function chart (SFC)** - steps, transitions and actions for sequential processes.
- **Structured text (ST)** - a high-level textual language with statements and expressions.
- **Instruction list (IL)** - a mnemonic list (LD, AND, OR, OUT).

## Relay logic and ladder programming
Relay logic uses contacts in series (AND) and parallel (OR), normally open (NO) and normally closed (NC) contacts, coils and latching. Ladder logic mirrors it: each rung is evaluated left to right, top to bottom. A seal-in (latch) circuit keeps a coil energised after a momentary push button.

Example rung: start button (NO) in parallel with the motor contact, in series with a stop button (NC), driving the motor coil.

## Timers and counters
- **Timers** - on-delay (TON), off-delay (TOF) and retentive (RTO), each with a preset and an accumulated value.
- **Counters** - count-up (CTU) and count-down (CTD), with preset and accumulated count.

Applications: motor start delay, pump run-time, bottle counting and batch quantities.

## Simple ladder programs, math and program control
Typical programs: motor start/stop with latch, traffic-light sequence with timers, conveyor with sensors and counters, and bottle filling with level sensors.

**Math operations:** add, subtract, multiply, divide and compare on data words; used for scaling analog inputs, e.g. engineering value = (raw - offset) × gain.

**Sequencers:** a step counter that activates outputs in order; suited to repetitive machine cycles.

**Program control instructions:** jumps, subroutines, master control relay and skip, used to structure the program.

**PTO/PWM generation:** pulse-train output (PTO) for stepper drives; pulse-width modulation (PWM) for analog-like control of heaters, motors and dimming.

**Exam tip:** Write the ladder for start/stop with a seal-in rung - it is the classic short-answer question.

## PLC networking
Networking links PLCs to I/O, drives, HMIs and SCADA. The IEEE 802 family defines Ethernet (802.3), wireless LAN (802.11) and related standards, and the OSI model describes the layers.

Common industrial protocols:
- **Ethernet/IP, Modbus TCP and PROFINET** - Ethernet-based.
- **PROFIBUS** - fieldbus (RS-485, master-slave DP).
- **CANopen** - based on CAN, used for drives, I/O and motion.
- **Modbus RTU** - serial master-slave.

Serial standards include RS-232 and RS-485. Selection depends on speed, determinism, distance, node count, device support and cost.

## Case studies
- **Traffic light system** - a PLC with timers drives red, yellow and green lamps in sequence; a pedestrian request input modifies the timing.
- **Stepper and servo motor control using PLC** - PTO pulses drive a stepper; a servo uses position feedback and a motion instruction.
- **Analog sensor interfacing** - a 4-20 mA sensor is scaled in the PLC program.
- **Encoder interfacing** - a high-speed counter input measures position or speed.
- **Bottle filling system** - proximity sensors detect a bottle, a valve fills for a set time or count, and the conveyor moves it on.
- **Gate control system** - limit switches and an operator input open and close a gate with safety interlocks.

## Quick self-check
1. Which IEC language resembles relay circuits? - Ladder diagram.
2. What is the difference between TON and TOF? - TON delays the output on energisation; TOF delays it on de-energisation.
3. What is PROFIBUS? - A fieldbus used to link PLCs, I/O and field devices.
