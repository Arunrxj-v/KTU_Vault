# Digital System Design (EE365) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module deals with clocked synchronous sequential networks (CSSN): circuits whose memory elements change together under a common clock. It covers the analysis of an existing network, its formal model (state table and state diagram), state assignment and state reduction, and the complete design procedure from specification to gate-level implementation.

## Clocked synchronous sequential networks
A CSSN consists of combinational logic plus flip-flops clocked by a common clock signal.
- All state changes occur at active clock edges, so behaviour is described by a next-state function and an output function.
- Mealy machine: output depends on present state and input.
- Moore machine: output depends only on present state.
- Synchronous design avoids races by construction, at the cost of a clock distribution network.

## Analysis of CSSN
Analysis derives the state table from a given circuit.
Algorithm:
1. Label the flip-flop inputs and outputs; identify the input variables.
2. Write the excitation equations for each flip-flop input.
3. Use the flip-flop characteristic equation (e.g., D: Q⁺ = D; JK: Q⁺ = JQ′ + K′Q; T: Q⁺ = T ⊕ Q).
4. Derive the next-state equations and output equations.
5. Construct the state table and state diagram; describe the function in words.

**Exam tip:** Analysis questions are graded on the state table, so show excitation equations before the table.

## Modelling of CSSN
The behavioural model uses states rather than flip-flops.
- State table: rows are present states, columns are input combinations, entries are next state/output.
- State diagram: circles are states, directed edges are transitions labelled input/output.
- Equivalent states produce identical outputs and identical next states for every input, so they can be merged.
- The state itself is abstract; assignment maps it onto flip-flop codes.

## State assignment and reduction
State reduction minimises the number of states.
- Implication table method: mark pairs with different outputs; propagate implied pairs until no new distinctions appear; merge unmarked equivalent pairs.
- State assignment maps reduced states to binary codes; the choice affects the complexity of the next-state logic.
- Good assignments place states with common next states in adjacent codes; heuristic rules and guidelines exist, but finding the optimum is NP-hard.
- Unused codes in a CSSN must be handled: they become don't-cares or are forced into a safe self-correcting path.

**Exam tip:** Reduction is done before assignment; skipping it wastes logic and loses marks.

## Design of CSSN
Design procedure:
1. Obtain the specification and draw the primitive state diagram.
2. Reduce equivalent states and assign binary codes.
3. Choose flip-flop type (D, JK, T) and derive the excitation table.
4. Derive next-state and output K-maps and minimised expressions.
5. Draw the logic diagram and check for unused-state behaviour.

Tiny example: a 2-bit modulo-4 counter has states 00, 01, 10, 11; with D flip-flops, D₁ = Q₁ ⊕ Q₀ and D₀ = Q₀′.

**Exam tip:** For counters and sequence detectors, first decide whether a Mealy or Moore model is required - Moore outputs are glitch-free but need more states.

## Quick self-check
1. What distinguishes a Mealy machine from a Moore machine? - Mealy output depends on state and input; Moore output depends only on state.
2. Why is state reduction performed before state assignment? - Fewer states mean fewer flip-flops and simpler logic.
3. Write the characteristic equation of a T flip-flop. - Q⁺ = T ⊕ Q.
