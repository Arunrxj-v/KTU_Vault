# Plc And Scada (RAT393) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Module 2 looks at PLC hardware in detail: the CPU and memory, digital and analog I/O, wiring and isolation, and the practical questions of selecting, installing and maintaining a controller.

## CPU and memory

The processor executes the user program and manages the I/O image tables, timers and counters. Memory types:

- RAM: fast working memory (program and data), battery-backed for retention.
- ROM/EPROM/EEPROM/Flash: stores the operating system and, on some models, a backup of the program.
- Retentive memory: keeps timers, counters and registers through a power failure.

CPU families differ in instruction set, scan speed, number of I/O points and communication ports. A compact PLC integrates the CPU and I/O; a modular PLC uses a rack with plug-in modules.

## Digital I/O

Digital inputs detect on/off signals from push buttons, limit switches, proximity sensors, float switches and relay contacts. Important specifications:

- Input voltage (24 V DC, 110/230 V AC) and input current.
- Sinking (current flows into the module, common-negative) versus sourcing (current flows out, common-positive) wiring.
- Opto-isolation between field and logic, input filter time for debouncing.
- Single-ended or differential, and whether the common is per group.

Digital outputs drive relays, contactors, solenoids and lamps. Types:

- Relay output: AC or DC loads, slow, mechanical life limited.
- Transistor output: fast, DC only, used for high-speed switching.
- Triac output: AC only, solid state.

Each output has a current rating; inductive loads need flywheel diodes (DC) or RC snubbers (AC), and contactor coils should be suppressed.

## Analog I/O

Analog modules handle 4–20 mA, 0–10 V, thermocouples, RTDs and load cells. Resolution is given in bits (for example 12-bit over 4–20 mA gives about 4 µA per count). Shielded twisted pairs, grounding at one end and a stable reference are needed for noise immunity. Scaling in the program converts raw counts to engineering units.

## Sensors and actuators

Typical field devices: inductive/capacitive proximity sensors, photoelectric sensors, encoders (incremental and absolute), pressure and level transmitters, temperature sensors, VFDs and servo drives. Discrete sensors are wired as PNP (sourcing) or NPN (sinking), and the input module must match.

## Selection and installation

Choose by I/O count and type, scan speed, memory, communication protocols, environmental rating, redundancy and cost. Installation notes:

- Separate power and signal wiring, use shielded cable and a single-point ground.
- Provide surge protection and a clean power supply.
- Use a ladder or rack layout that leaves expansion space and labels every terminal.
- Document addresses and back up the program.

## Maintenance and troubleshooting

Use the module LEDs (power, run, fault, I/O status), the programming software's online monitor, and force functions with care. Keep spare modules and a current backup. Common faults: blown output, wiring fault, sensor failure, communication error, and program logic error.

**Exam tip:** Learn the sinking/sourcing distinction with a sketch of a PNP sensor feeding an input module; it is a favourite viva question.

## Quick self-check

1. Why is opto-isolation used on I/O modules? Answer: to protect the PLC logic from field voltages and noise.
2. Relay or transistor output for a 230 V AC solenoid? Answer: relay output.
3. What does a 12-bit analog input offer? Answer: 4096 counts over its range.
