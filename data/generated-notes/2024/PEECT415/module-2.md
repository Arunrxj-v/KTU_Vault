# Digital Systems and VLSI Design (PEECT415) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module treats asynchronous sequential circuits (ASCs): their analysis, flow-table reduction, race problems and state assignment, and their design. It ends with the design of an arithmetic logic unit (ALU), a representative combinational subsystem.

## Asynchronous sequential circuits
In an ASC, state changes are driven by input changes rather than a clock; storage is by feedback delay or latches.

- Model: fundamental-mode operation assumes one input change at a time and that the circuit settles before the next.
- States are stable (next state = present state) or unstable (transient).
- Advantages: no clock distribution, potentially faster and lower power. Disadvantages: timing-dependent behaviour, races and hazards.

**Exam tip:** Mark stable rows in a flow table with a circled state symbol.

## Analysis of ASC
1. From the circuit, write the excitation (next-state) equations.
2. Build the transition table for all input combinations and states.
3. Circle stable states; follow unstable entries to their destination.
4. Derive the flow table and reduce it if possible.
5. Interpret the function.

**Exam tip:** Always test for races after deriving the transition table.

## Flow table reduction
- Merge compatible rows: rows are compatible if their outputs agree whenever both are specified (don't-cares allow merging).
- Use a merger diagram or implication chart to find maximal compatibles.
- The reduced flow table keeps the same external behaviour with fewer states (fewer feedback loops).

**Exam tip:** Show the implication chart - the marker method earns step marks.

## Races in ASC
A race occurs when two or more state variables must change simultaneously.
- Non-critical race: final state is the same whichever variable changes first.
- Critical race: the final state depends on the order of change - must be eliminated.
- Remedies: careful state assignment so only one variable changes between related states (uncoded or one-hot assignment), or adding intermediate states.

**Exam tip:** Given a transition with a race, trace both change orders and say whether the race is critical.

## State assignment and transition table
- Map the reduced flow table onto binary state codes.
- Rules for race-free assignment: adjacent states (connected in the table) should differ in one bit; avoid cycles of odd length in the adjacency graph.
- The transition table lists next-state entries for every state/input pair.
- Shared-row and multiple-row assignments trade speed for logic simplicity.

**Exam tip:** Draw the adjacency graph and then assign codes; a simple example is often enough.

## Design of ASC
1. Primitive flow table → reduced flow table.
2. Race-free state assignment.
3. Transition table and excitation equations (using SR or gated latches).
4. Minimise next-state and output logic with K-maps, treating don't-cares carefully.
5. Check for static hazards and add covers where needed.

**Exam tip:** Remember the design order - reduction before assignment, assignment before equations.

## Design of ALU
- An ALU performs arithmetic (add, subtract, increment) and logic (AND, OR, XOR, NOT) operations selected by control signals.
- Structure: arithmetic unit, logic unit, and a multiplexer selecting the result.
- A 1-bit slice includes a full adder plus logic gates and a 4:1 mux; cascade slices with carry for multi-bit operation.
- Control inputs (S1, S0) select the operation; a mode signal may select arithmetic versus logic.

**Exam tip:** Draw the 1-bit ALU slice - it composes cleanly into an n-bit unit.

## Quick self-check
1. What is a critical race? One-line: A race whose final state depends on which state variable changes first.
2. Why reduce a flow table? One-line: To remove redundant states, reducing storage and logic.
3. What is a stable state? One-line: A state whose next-state entry equals the present state for the given input.
