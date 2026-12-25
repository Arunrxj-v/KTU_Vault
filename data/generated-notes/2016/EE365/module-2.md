# Digital System Design (EE365) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces algorithmic state machine (ASM) charts as a controller description and realisation technique, then turns to asynchronous sequential circuits: their analysis, flow-table reduction, the race problem, state assignment and the transition table. These are circuits without a global clock where state changes propagate through feedback.

## ASM charts and realisation
An ASM chart is a flowchart-like state machine description with three element types:
- State box: Moore-type outputs valid in that state.
- Decision box: tests an input and branches.
- Conditional output box: Mealy-type outputs that depend on inputs tested on the path.
Realisation: each state box becomes a state register flip-flop (often one-hot encoding); the decision paths become next-state and output logic. An ASM chart is equivalent to a state diagram but scales better for complex controllers.

**Exam tip:** Convert the ASM chart to a state table carefully - one state box can produce several table rows if it has multiple decision branches.

## Analysis of asynchronous sequential circuits
An ASC is a combinational network with feedback; state is stored as voltages on feedback lines.
Procedure:
1. Label each feedback signal with a state variable and each gate output.
2. Derive the excitation (next-state) expressions Yᵢ.
3. Set the state variable yᵢ = Yᵢ in steady state and build the transition table.
4. Circle stable states (Y = y) and mark unstable entries.
5. Convert to a flow table with lettered states and derive the flow graph.

Terms: total state = (input, internal state); stable state when next state equals present state; fundamental-mode operation assumes one input changes at a time.

## Flow table reduction
Flow tables are reduced by merging rows that are compatible.
- Two rows are compatible if their entries do not disagree on any defined output or lead to incompatible states.
- Merge compatible rows to obtain a minimal flow table.
- A primitive flow table has one stable state per row in each input column; it is reduced to a merged table before assignment.
- Incompletely specified tables allow don't-cares, so merging is more powerful than in synchronous design.

## Races in ASC
A race occurs when two or more state variables must change simultaneously.
- Non-critical race: the circuit ends in the intended stable state regardless of the order of changes.
- Critical race: different orders lead to different stable states - a malfunction.
- Cycles: the circuit oscillates indefinitely between transients.
Races are removed by proper state assignment (ideally changing only one state variable per transition) or by adding intermediate states that break a multi-variable change into single-variable steps.

**Exam tip:** In the transition table, compare all possible intermediate states of a multi-variable change; if they all lead to the same destination it is non-critical.

## State assignment problem and transition table
State assignment assigns binary codes to flow-table states to avoid critical races and minimise logic.
- Shared-row method: assign one row per transition where possible.
- Multiple-row method: use extra rows when simple assignment fails.
- Race-free assignment (e.g., Liu's algorithm using a transition diagram) uses a set of adjacent codes.
- Transition table: rows are binary states, columns are inputs; entries are next states, with stable states circled.
- Output functions are then read directly from the transition table.

Tiny example: a two-state machine A→B under input 0 and B→A under input 1 is race-free with A = 0, B = 1 because only one variable changes per transition.

## Quick self-check
1. What is the difference between a state box and a conditional output box in an ASM chart? - A state box gives Moore outputs; a conditional output box gives Mealy outputs that depend on inputs.
2. When is a race critical? - When the final stable state depends on the order in which state variables change.
3. What is a stable state in a flow table? - An entry where the next state equals the present state, usually circled.
