# Digital Systems and VLSI Design (PEECT415) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module deals with clocked synchronous sequential networks (CSSNs): how they are modelled, analysed, optimised and designed. It covers Mealy and Moore machines, state reduction and assignment, the design procedure, and algorithmic state machine (ASM) charts with their hardware realisation.

## Clocked synchronous sequential networks
A CSSN is a sequential circuit in which all storage elements (flip-flops) change state simultaneously under a common clock.

- Structure: combinational next-state logic + memory (flip-flops) + output logic.
- Because flip-flops are edge-triggered, the next state depends only on the present state and inputs, giving predictable timing.
- Assumptions: bounded propagation delay, clock period greater than the longest path delay, and no race between state variables.

**Exam tip:** State the three assumptions of synchronous operation; they explain why timing analysis is possible.

## Mealy and Moore machines
- Moore machine: output depends only on the present state - output = λ(state).
- Mealy machine: output depends on the present state and inputs - output = λ(state, input).
- Mealy machines often need fewer states, but their outputs can glitch with input changes; Moore outputs are stable for a full clock cycle.
- Any Mealy machine can be converted to an equivalent Moore machine by adding states (and vice versa, with care).

**Exam tip:** Given a state diagram, identify whether it is Mealy or Moore by looking at where outputs are attached (edges vs nodes).

## Analysis of CSSN
Procedure:
1. Write the flip-flop input equations from the logic.
2. Derive the next-state equations using the flip-flop characteristic equations (D: Q⁺ = D; JK: Q⁺ = JQ′ + K′Q; T: Q⁺ = T ⊕ Q).
3. Build the state (transition) table and then the state diagram.
4. Infer the function of the circuit (e.g. sequence detector, counter).

**Exam tip:** Always show the state table - most of the marks lie there.

## Modelling of CSSN
- A CSSN is modelled as a finite state machine M = (S, I, O, δ, λ, s0): states, inputs, outputs, next-state function, output function, initial state.
- State diagrams and state tables are equivalent representations; the table is easier for design, the diagram for intuition.

## State assignment and reduction
- State reduction merges equivalent states: two states are equivalent if they have identical outputs and their successors are equivalent for all inputs (partition refinement / implication table).
- State assignment maps symbolic states to binary codes. Good assignments minimise next-state logic and avoid critical races in asynchronous designs. Heuristics: adjacency assignments, one-hot encoding, and the classic guidelines (states with the same next state for a given input should be adjacent).

**Exam tip:** Work one implication-table example to completion; it is a standard exam problem.

## Design of CSSN
1. Specification and state diagram.
2. State reduction (if needed).
3. State assignment (binary codes).
4. Derive the transition table and flip-flop input equations (choose D, JK or T).
5. Minimise the logic (K-maps) and draw the circuit.
6. Verify by simulating the state table.

**Exam tip:** Compare the input cost of D vs JK flip-flops - JK often minimises logic but is harder to derive.

## ASM chart and its realisation
- An ASM chart is a flow-chart for synchronous systems: state boxes (Moore outputs), decision boxes (input tests), and conditional output boxes (Mealy outputs).
- Each ASM block corresponds to one clock cycle.
- Realisation: assign one flip-flop per state (or encoded states), derive the next-state and output logic from the chart, and implement with a ROM/PLA or gates plus a register.

**Exam tip:** Convert ASM chart → state table → logic; many question papers ask for exactly this chain.

## Quick self-check
1. Main difference between Mealy and Moore? One-line: Mealy output depends on state and input; Moore output depends only on state.
2. What is state equivalence? One-line: Two states with identical outputs and equivalent successor states for every input.
3. What is an ASM chart? One-line: A synchronous flow-chart with state boxes, decision boxes and conditional outputs, one block per clock.
