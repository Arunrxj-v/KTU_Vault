# Fluid Power Automation (MET397) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview

This module is about designing the control logic for fluid power circuits. It covers ladder diagrams, the design of sequencing circuits, combinational logic design, the cascade method and the Karnaugh map method.

## Ladder diagrams

- A ladder diagram represents a control circuit as rungs between two rails; the left rail is the supply and the right rail the return.
- Contacts (normally open, normally closed), coils, timers and counters are the basic elements.
- Each rung is a logical expression: series contacts are AND, parallel contacts are OR, and a coil is the output.
- Ladder logic is the bridge between relay control and PLC programming.

**Exam tip:** In a ladder, a normally closed contact passes current unless its associated relay is energised - be careful with this inversion.

## Sequencing circuit design

- A sequence such as A+ B+ A- B- is written as steps; each step has an action and a condition for moving on.
- Limit switches or position sensors provide step-completion signals.
- The design must avoid conflicting signals - the same valve solenoid cannot be on and off at once.
- Sequence diagrams, displacement-step diagrams and signal traces help verify the design before building it.

## Combinational logic circuit design

- Start from a truth table of inputs (limit switches, pushbuttons) and outputs (valve solenoids).
- Derive a Boolean expression for each output and simplify it.
- Implement it with AND/OR/NOT logic, relay contacts or a PLC.
- Check for hazards and impossible input combinations, and include interlocks and emergency stop.

## Cascade method

- The cascade method splits the sequence into groups so that each group is powered by a separate supply line.
- A group is active until the last step in it, then a signal switches to the next group; this resolves conflicting signals.
- Each group needs a memory element (relay or valve) and the number of groups depends on the sequence.
- It gives a systematic, modular circuit for long sequences.

## Karnaugh map method

- A Karnaugh map arranges truth-table minterms in Gray code so adjacent cells differ by one variable.
- Group 1s in powers of two (pairs, quads, octets) to eliminate variables and obtain a minimal expression.
- Don't-care conditions can be used to simplify further.
- The simplified expression is then realised with contacts or logic valves.

**Exam tip:** Overlapping groups are allowed and usually necessary; groups must be as large as possible.

## Worked design example

For the sequence A+ B+ A- B-, cascade groups might be [A+ B+] and [A- B-]. The first group's supply is active until B+ completes; a relay then switches to the second group, enabling A- and B- without conflict with the first group's signals.

## Quick self-check

1. **Why is the cascade method used?** To avoid conflicting solenoid signals in long sequences.
2. **What does a Karnaugh map simplify?** Boolean expressions, by grouping adjacent 1s.
3. **What is a rung in a ladder diagram?** One control path between the supply rails, containing contacts and a coil.
