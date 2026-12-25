# Digital System Design (EC361) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers ASM charts and their realization, then asynchronous sequential circuits: analysis, flow-table reduction, races, state assignment and the transition table. Asynchronous design is where timing hazards first appear.

## ASM chart and its realization
- An **Algorithmic State Machine (ASM) chart** is a flowchart-like HDL-independent description of a sequential system: state boxes (Moore outputs), decision boxes (input tests), and conditional output boxes (Mealy outputs).
- An ASM block = one state box + any decision/conditional boxes that follow it; all paths through a block take one clock.
- Realization: each state box becomes a flip-flop state; decision boxes become multiplexer/combinational logic; outputs can be registered or combinational.
- ASM charts map naturally to a datapath + control-unit partition.
- **Exam tip:** convert a state diagram to an ASM chart (and back) - this is the most common question.

## Asynchronous sequential circuits - analysis
- No clock: the state changes when inputs change; memory is provided by feedback (unclocked latches) or delays.
- Model: flow table with **stable states** (next state = present state, circled) and **unstable states**.
- Analysis: cut the feedback loops, write excitation and output equations, derive the transition (flow) table and map it to a state table.
- Fundamental mode: inputs change only when the circuit is stable; pulse mode allows pulses.
- **Exam tip:** always circle stable states in the flow table - examiners look for it.

## Flow table reduction
- **Row-merging** (implication): merge compatible rows; compatibility is checked with a merger table.
- **Primitive flow table:** one stable state per row (one input change per transition); reduces to a minimal flow table by merging.
- Use don't-cares intelligently: entries may be merged when they do not conflict.
- **Exam tip:** two rows merge if their outputs agree in every column and their implied pairs also merge.

## Races in asynchronous circuits
- A **race** occurs when two or more state variables must change simultaneously after an input change.
- **Non-critical race:** the final state is the same regardless of which variable changes first.
- **Critical race:** different orders lead to different stable states - must be eliminated by state assignment or by adding cycles.
- Detected by examining the transition path in the state-assignment map.

## State assignment and transition table
- Assign binary codes to the merged flow-table states so that:
  - Critical races are avoided (adjacent codes for states connected by a transition, or use a race-free assignment).
  - Fewer state variables and simpler logic result.
- Methods: row assignment using adjacency graphs, one-hot assignment (safe but costly), and shared-row assignments.
- The **transition table** lists coded next states versus inputs; then derive excitation equations by K-map.
- **Exam tip:** in an asynchronous design, one input change at a time - never assume simultaneous changes.

## Quick self-check
1. What is a stable state in a flow table? - A state where next state equals present state (circled entry).
2. What is a critical race? - A race whose outcome depends on which state variable changes first.
3. How does an ASM block relate to clock cycles? - Everything in one ASM block executes in a single clock cycle.
