# Digital System Design (ECT312) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module reviews synchronous sequential design: state machines, state reduction and assignment, and the timing issues (clock skew and jitter) that appear when a design is clocked at high speed.

## Synchronous sequential circuits
A synchronous sequential circuit consists of flip-flops (state memory) and combinational logic (next-state and output). The Mealy model output depends on state and input; the Moore model output depends only on state. Design steps:
1. Derive the state diagram/table from the specification.
2. Reduce equivalent states.
3. Assign binary codes to states.
4. Choose flip-flops and derive excitation equations (K-maps).
5. Draw the logic diagram.

**Exam tip:** For a D flip-flop, excitation Di = next state Qi( t+1); for JK, use the excitation table (0→0: J=0, 1→0: K=1, etc.).

## State reduction
Two states are equivalent if, for every input, they produce the same output and lead to equivalent next states. The partitioning method: start with classes by output, refine until stable. Reduced state count lowers flip-flop and logic cost.

## State assignment rules
**Past KTU question:** List the state assignment rules for obtaining an optimal design.

State assignment maps symbolic states to binary codes. Good assignments minimise logic and avoid hazards. Standard rules for optimal design (as asked in past exams):
- States with the same next state for a given input should be assigned adjacent codes.
- States that are next states of the same state should be adjacent.
- States with identical outputs and similar transitions should be adjacent.
- Use the minimum number of bits: ⌈log2 N⌉ flip-flops for N states (or one-hot coding for speed).
- Avoid assigning codes that create unintended transient states or critical races in asynchronous designs.
- Prefer assignments that simplify the K-maps (adjacency in the transition graph).

**Exam tip:** State assignment is an optimisation problem; heuristics (adjacency rules, one-hot) trade logic depth against area.

## Sequence detectors
**Past KTU question:** Draw the state diagram to detect the overlapping Moore sequence 101.

A classic design example is a Moore sequence detector for an overlapping pattern, e.g. 101. States represent the longest suffix matched so far: S0 (none), S1 (1), S10 (10), S101 (101). On input 1 from S101 the machine returns to S1 because the new suffix "1" is reused (overlap). Draw the state diagram first, then assign codes and derive equations.

**Exam tip:** Overlap means the last bit can start a new detection; non-overlap returns to S0.

## Clock skew and jitter
**Past KTU question:** Explain clock skew and differentiate between positive and negative clock skew. Write a short note on jitter.

- **Clock skew:** a constant (or slowly varying) spatial difference in clock arrival time between flip-flops, due to wire delays and clock tree imbalance. Positive skew (destination clock later) can improve setup timing but hurt hold timing; negative skew does the opposite: it reduces the effective clock period for setup but protects hold.
- **Jitter:** random, time-varying variation of clock edges (from PLL noise, supply noise). Jitter reduces the effective timing margin and increases bit error rate.

Setup condition: Tclk ≥ tcombinational + tsetup + tskew (for positive skew). Hold condition: thold ≤ tcomb_min + tskew.

**Exam tip:** Distinguish skew (systematic, space-dependent) from jitter (random, time-dependent); both consume timing budget.

## Quick self-check
1. What is the difference between Mealy and Moore machines?
   A: Moore outputs depend only on the present state; Mealy outputs depend on state and input.
2. Why is state assignment important?
   A: It determines the complexity of next-state and output logic and can affect timing and hazards.
3. Differentiate clock skew and jitter.
   A: Skew is a static spatial offset between clock arrivals; jitter is random temporal variation of the clock edges.
