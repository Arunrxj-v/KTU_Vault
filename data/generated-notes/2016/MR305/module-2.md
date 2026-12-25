# Plc And Data Acquisition Systems (MR305) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers PLC programming with ladder logic: drawing rules, logic functions, timers, counters, arithmetic, data manipulation and comparison instructions, ending with a worked tank-control ladder.

## Rules for drawing ladder diagrams
- Power rails are on the left (L) and right (N); the logic flows left to right along each **rung**.
- Inputs are drawn as contacts (normally open `--| |--`, normally closed `--|/|--`), outputs as coils `--( )--`.
- The rung is read top to bottom; all conditions on the left must be true for the output on the right.
- An output coil should be driven by a single rung (avoid duplicate coils for the same output).
- Contacts can be repeated any number of times; each rung must have at least one output.
- Keep the logic simple, use comments and labels, and group related functions.

**Past KTU question:** What are rules used for drawing a ladder diagram?

## Logic functions in ladder
- **AND:** contacts in series.
- **OR:** contacts in parallel.
- **XOR:** two branches - (A AND NOT B) OR (NOT A AND B).
- **NAND:** series contacts feeding an inverted output (or parallel of inverted contacts).
- **NOR:** parallel contacts with an inverted output.

A two-input XOR rung:

```
|--[ A ]--[ /B ]----+----( Y )
|--[ /A ]--[ B ]----+
```

**Past KTU question:** Draw the ladder diagram of two input XOR gate.
**Past KTU question:** Draw the ladder diagram for logic functions such as AND, OR, NAND, NOR and XOR.

## Timers
- **TON (on-delay):** output switches on after the preset time while the input stays true.
- **TOF (off-delay):** output switches off after the preset time after the input goes false.
- **RTO (retentive on-delay):** accumulates time across input transitions; reset explicitly.

Example: `TON T1, 5 s` energizes T1.DN five seconds after the start contact closes.

**Past KTU question:** Explain different types of timers with examples.

## Counters
- **CTU (up counter):** increments on each rising edge, sets done at preset; reset input clears it.
- **CTD (down counter):** decrements from the preset.
- **CTUD:** up/down combined.

Example: a CTU with preset 10 sets a done bit after ten product pulses, which an output coil uses to divert a conveyor.

**Past KTU question:** Explain counters in PLC.

## Arithmetic, data manipulation and comparison
Arithmetic instructions operate on words: ADD, SUB, MUL and DIV. Data manipulation instructions move, copy, shift, rotate and convert values between registers and I/O - for example MOV, MOVE, COPY, FIFO and bit shifts. Comparison instructions test two values: EQU (=), NEQ (<>), LES (<), GRT (>), LEQ, GEQ; their result is a logic bit that drives other rungs.

**Past KTU question:** What are various arithmetic functions in PLC?
**Past KTU question:** Explain the arithmetic instructions used in PLC programming.
**Past KTU question:** What do data manipulation instructions allow the PLC to do? Illustrate with example.
**Past KTU question:** Write short note on data comparison instructions.

## Worked example: tank fill and heater ladder
Requirements: fill to 80%; then heat to 70 °C; then stop heating and open the outlet; below 10% close the outlet.

```
|--[ level < 80% ]----------------------( inlet valve )
|--[ level >= 80% ]--[ temp < 70 ]------( heater )
|--[ temp >= 70 ]----------------------( outlet valve )
|--[ level < 10% ]----------------------( / outlet valve )
```
In a real PLC the sensor comparisons are made with analog comparators (LES/GRT) on the level and temperature words, and the heater and valves are interlocked.

**Past KTU question:** Develop the ladder logic to fill the tank up to 80%, heat to 70 degrees, then open the outlet and close it below 10%.

## Quick self-check
1. **How is AND represented in ladder logic?** Series contacts.
2. **What is the difference between TON and RTO?** RTO retains accumulated time; TON resets when the input drops.
3. **Which instruction compares two values?** GRT/LES/EQU family (comparison instructions).
