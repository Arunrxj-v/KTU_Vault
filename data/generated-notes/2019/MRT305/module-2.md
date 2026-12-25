# Plc & Data Acquisition Systems (MRT305) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

PLC programming turns a control requirement into ladder logic or another IEC 61131-3 language. This module covers basic logic, timers and counters, data handling and arithmetic, program control and worked ladder examples.

## Basic ladder logic

Ladder rungs are drawn between two rails. Contacts `| |` pass power when true, `|/|` when false; coils `( )` write the result.

- **AND:** contacts in series.
- **OR:** contacts in parallel.
- **NOT:** a normally closed contact.

For `Y = [(S+T) X W (U+V)(P+Q+R)]` the rung has `(S+T)` parallel, then `X`, `W`, `(U+V)` and `(P+Q+R)` in series, driving `Y`. The same expression becomes AND/OR/NOT gates in the equivalent combinational circuit.

**Past KTU question:** Draw ladder diagrams for AND, OR and NOT logic and explain their working; convert a Boolean expression into gate logic and ladder logic.

## Timers and counters

- **TON** - on-delay: `Q` becomes true after `IN` has been true for `PT`.
- **TOF** - off-delay: `Q` stays true for `PT` after `IN` goes false.
- **RTO** - retentive on-delay: accumulated value is kept across false inputs; reset explicitly.

Differences: TON starts timing from a true input and resets when the input drops; TOF starts timing when the input drops and keeps the output on during timing; RTO accumulates over separate true periods.

Counters: **CTU** increments on each rising edge until `PV`, then sets its done bit; **CTD** decrements from a preset; **CTUD** does both. A classic pattern combines a timer and a counter - for example a motor that runs 10 s and pauses 5 s, counted in batches of 10 with an automatic stop.

**Past KTU question:** Differentiate on-delay and off-delay timers; design a ladder diagram using a combination of timer and counter instructions; write a ladder for sequential switching of motors.

## Data handling instructions

- **MOV / MOVE** - copy a single word or a block. Two basic types: single-element move and block/table move.
- **Bit operations** - SET/RESET, bit shift (BSL/BSR), shift register.
- **Table operations** - FIFO, LIFO, search.
- **Conversions** - integer/real, BCD, scaling.
- **Comparison** - `EQU, NEQ, GRT, LES, GEQ, LEQ` on words and limits.
- **Arithmetic** - ADD, SUB, MUL, DIV, SQRT, and trigonometric functions.
- **Jump and move** - `JMP` to a label `LBL`, subroutine `JSR`/`SBR`/`RET`, and `MCR` zones.

**Past KTU question:** Name the two basic types of Move functions; what are the types of data handling instructions; describe PLC arithmetic functions with examples; discuss three data comparison instructions with examples; describe jump and move instructions in PLC.

## Worked ladder examples

**Celsius to Fahrenheit:** `F = C * 9 / 5 + 32`. Ladder: `MOV C -> N7:0`; `MUL N7:0 9 -> N7:1`; `DIV N7:1 5 -> N7:2`; `ADD N7:2 32 -> F`. Integer order matters - multiply before dividing to avoid truncation.

**Bottle filling:** start push button sets a latch that starts the conveyor motor. A proximity sensor detecting a bottle stops the conveyor and starts a fill timer; when the timer is done the fill valve closes and the conveyor restarts. Stop and emergency inputs reset the latch.

**Sequential motors:** M1 starts immediately; a TON of 5 s starts M2 and stops M1; a second TON of 5 s starts M3 and stops M2; a cycle counter stops the sequence after N repetitions.

**Past KTU question:** Design a program converting Celsius to Fahrenheit; design a ladder for a bottle filling system; name common output devices in a ladder rung.

## MCR and retentive instructions

The **Master Control Relay** zone (`MCR`) de-energises all non-retentive outputs inside it when disabled. Retentive instructions (latches, RTO) keep their state, which can be stale when the zone re-enables - so retentive elements should not be placed inside an MCR zone.

**Past KTU question:** "Retentive instructions should not be placed within an MCR zone." Justify.

## Quick self-check

1. What ladder elements realise AND, OR and NOT?
Answer: Series contacts, parallel contacts, and a normally closed contact.
2. How does a TOF differ from a TON?
Answer: TOF delays turning off after the input drops; TON delays turning on after the input applies.
3. Write the ladder arithmetic for Celsius to Fahrenheit.
Answer: `F = (C * 9) / 5 + 32`, using MUL, DIV and ADD blocks.
