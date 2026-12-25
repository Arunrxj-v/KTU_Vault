# Plc And Scada (RAT393) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Module 3 covers PLC programming: the standard languages, the instruction set (contacts, coils, timers, counters, arithmetic), and structured methods for turning a control problem into a working, testable program.

## Programming languages

IEC 61131-3 defines several languages:

- Ladder diagram (LD): graphical rungs resembling relay circuits, most widely used.
- Instruction list (IL) / structured text (ST): textual, compact, good for calculations and loops.
- Function block diagram (FBD): blocks wired together, good for process control.
- Sequential function chart (SFC): steps and transitions for sequential processes.

## Ladder logic basics

Each rung is evaluated left to right, top to bottom. Typical elements:

- Normally-open contact `| |` passes power when the bit is 1.
- Normally-closed contact `|/|` passes power when the bit is 0.
- Coil `( )` sets its bit to the rung state; set/reset coils latch.

A motor start–stop circuit: start button (NO) in parallel with a seal-in contact of the motor output, in series with the stop button (NC), driving the motor coil.

## Timers and counters

- TON (on-delay): output turns on after the input has been true for a preset time.
- TOF (off-delay): output stays on for a preset time after the input turns off.
- RTO (retentive on-delay): accumulates time across input transitions, reset separately.
- CTU/CTD: count up/down; the counter done bit operates at the preset.

Timer resolution (1 ms, 10 ms, 100 ms) affects accuracy. Preset values are stored in registers that a SCADA can change.

## Arithmetic, data and control instructions

Move (MOV), compare (CMP), add/subtract/multiply/divide, PID blocks, shift registers, sequencers and jump/subroutine instructions extend ladder logic beyond simple contacts. Data is held in words (16-bit) or double words, and scaling is often done with a multiply/divide pair. A PID block takes a process variable, setpoint and tuning constants and drives an analog output.

## Program structure and design

A good program is modular: one routine for inputs, one for modes, one for each machine function, one for outputs, and one for alarms. Use clear tag names, comments, and a consistent addressing plan. State machines (or SFC) suit sequential processes such as filling, capping and labelling.

## Testing and troubleshooting

- Simulate inputs or use the online monitor to watch rungs.
- Check the input and output image tables.
- Test one function at a time, then integrate.
- Keep a backup and document changes.
- Force functions are powerful but dangerous: remove forces after testing.

**Exam tip:** For "write a ladder program" questions, always include the seal-in branch, the stop condition in series, and a short explanation of each rung.

## Worked mini-example: tank level control

If the level is below low-level and the pump is not faulted, start the fill pump; stop it at high level. In ladder terms: a start rung with low-level switch and seal-in, a stop rung with high-level switch and a fault contact, and an output rung driving the pump. An alarm coil energises on high-high level.

## Quick self-check

1. Difference between TON and TOF? Answer: TON delays turning on, TOF delays turning off.
2. What is a seal-in contact? Answer: a contact from the output that keeps the rung true after the start button is released.
3. Why use modular program structure? Answer: easier testing, reuse and maintenance.
