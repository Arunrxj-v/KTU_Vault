# LOGIC CIRCUIT DESIGN (PBECT304) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module moves from level-sensitive latches to edge-triggered flip-flops and uses them to build registers and counters. It emphasises characteristic equations, excitation tables and the systematic design of synchronous and asynchronous counters.

## SR latch
- Built from two cross-coupled NOR (or NAND) gates with output feedback to input.
- NOR latch: S=1 sets Q=1, R=1 resets Q=0, S=R=0 holds, S=R=1 is invalid.
- It is level-sensitive, not edge-triggered; the forbidden state is its main limitation.

**Exam tip:** Draw the gate-level latch and its truth table with the hold and invalid rows explicitly marked.

## Flip flops - SR, JK, master-slave JK, D and T
- SR flip-flop: edge-triggered version of the latch; still has the invalid S=R=1 state.
- JK flip-flop: removes the invalid state - J=K=1 toggles the output.
- Master-slave JK: two latches in series, master gated by the clock and slave by its complement; prevents race-around, though ones-catching can occur when J=K=1 during a long pulse.
- D flip-flop: Q follows D at the clock edge; no invalid state, used for registers.
- T flip-flop: toggles when T=1; equivalent to a JK with J=K=T.

**Exam tip:** Know why master-slave JK is edge-triggered and what race-around means.

## Conversion of flip flops
To convert flip-flop A into flip-flop B, write B's excitation requirements, express them in terms of A's inputs and the next state, and minimise.
- Example JK→D: D = JQ′ + K′Q.
- General method: tabulate present state, B's inputs and next state; fill A's excitation inputs; K-map each input.

**Exam tip:** Show the conversion table and the K-map - marks are for the derivation, not just the final expression.

## Excitation table and characteristic equation
The characteristic equation gives the next state from the present state and inputs:
- SR: Q⁺ = S + R′Q (with SR = 0)
- JK: Q⁺ = JQ′ + K′Q
- D: Q⁺ = D
- T: Q⁺ = T⊕Q

The excitation table gives the inputs needed for a desired transition:
- JK: 0→0: J=0,K=X; 0→1: J=1,K=X; 1→0: J=X,K=1; 1→1: J=X,K=0
- D: input equals the next state. T: T = Q⊕Q⁺.

**Exam tip:** Memorise the JK excitation rows - they are the most frequently asked and are used in every counter design.

## Shift registers - SIPO, SISO, PISO, PIPO and universal
- A chain of flip-flops sharing a clock; each stage passes data to the next.
- SISO: serial in, serial out (delay line). SIPO: serial in, parallel out.
- PISO: parallel in, serial out. PIPO: parallel in, parallel out.
- Universal shift register (e.g. 74194): control lines select hold, shift left, shift right or parallel load.

**Exam tip:** In an n-bit SIPO, data is available serially in n clocks and in parallel after n clocks.

## Ring and Johnson counters
- Ring counter: a circulating single 1 in an n-bit shift register - n states, e.g. 1000→0100→0010→0001.
- Johnson (twisted-ring) counter: feedback is the complement of the last stage - 2n states, e.g. 0000→1000→1100→1110→1111→0111→...

**Exam tip:** Ring gives n states, Johnson gives 2n - a very common one-line comparison.

## Design of asynchronous, synchronous and mod-N counters
- Asynchronous (ripple) counter: each flip-flop is clocked by the previous output; simple, but cumulative delay limits speed.
- Synchronous counter: all flip-flops share a clock; next-state logic is minimised with K-maps from the state table.
- Mod-N counter: counts N states (0 to N−1); if N is not a power of 2, skip states using a reset/clear or designed next-state logic.
- Design procedure: specify states → choose flip-flop type → excitation table → K-map each input → draw the circuit → check unused states.

**Exam tip:** For mod-N with N < 2ⁿ, check self-starting behaviour from unused states.

## Quick self-check
1. Which flip-flop has no invalid input combination but toggles when both inputs are 1? - The JK flip-flop.
2. How many states does a 4-bit Johnson counter have? - 8 (2n).
3. What is the characteristic equation of a T flip-flop? - Q⁺ = T⊕Q.
