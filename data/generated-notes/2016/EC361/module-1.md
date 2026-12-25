# Digital System Design (EC361) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers clocked synchronous sequential networks (CSSN): their analysis, modelling, state assignment and state reduction, and systematic design. These are the formal foundations for the rest of the course.

## Clocked synchronous networks
- A **synchronous sequential circuit** consists of storage elements (flip-flops) and combinational logic, all clocked by one common clock.
- The next state depends only on the present state and the inputs at clock edges: `Y(t+1) = F(X(t), Y(t))`.
- Mealy output depends on state and input; Moore output depends only on state.
- The clock makes behaviour predictable: no races between storage elements, in exchange for the constraint that inputs must be stable around the active edge (setup/hold).

## Analysis of CSSN
Steps:
1. Write the excitation equations (flip-flop inputs) from the combinational logic.
2. Substitute into the flip-flop characteristic equations (D: `Q+ = D`; JK: `Q+ = JQ' + K'Q`; T: `Q+ = T ⊕ Q`) to get the next-state equations.
3. Derive the output equations.
4. Build the state table, then the state diagram.
- **Exam tip:** the characteristic table for each flip-flop type is given in exams - use it and show your substitutions.

## Modelling of CSSN
- Models: state table, state diagram, and ASM chart (developed in Module 2).
- State table: present state, inputs, next state, outputs - the reference form for both analysis and design.
- Moore machines have outputs listed per state; Mealy outputs per transition.
- State minimization is applied to the model before implementation.

## State assignment and reduction
- **State reduction:** remove equivalent states using the implication table / partition (equivalence-class) method:
  1. First partition: group states with identical outputs.
  2. Successively refine groups whose next states fall in different groups.
  3. Repeat until stable; merge each final group into one state.
- **State assignment:** assign binary codes to states. Good assignments minimize next-state logic; heuristic guidelines: give adjacent codes to states with the same next state or connected by a transition for a single input change.
- **Exam tip:** the implication table is a guaranteed method - draw it with rows and columns for all state pairs.

## Design of CSSN
Steps:
1. Specification → state diagram/table (with word description).
2. State reduction.
3. State assignment.
4. Choose flip-flops (D is easiest; JK can minimize logic).
5. Derive next-state and output equations (K-maps).
6. Excitation equations for the chosen flip-flop.
7. Draw the logic diagram.

- Example: a sequence detector for `1011` needs states for the matched prefix; overlapping sequences must be handled by returning to the right prefix state.
- **Exam tip:** always check unused states - self-starting behaviour matters if the design is asked to be complete.

## Quick self-check
1. What distinguishes Mealy from Moore machines? - Mealy output depends on input and state, Moore only on state.
2. What is the aim of state reduction? - To merge equivalent states and reduce flip-flops and logic.
3. Why is D flip-flop simplest for design? - Its next state equals its input: `Q+ = D`.
