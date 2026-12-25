# Digital Electronics (EET206) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers sequential logic: flip-flops and their conversion, asynchronous and synchronous counters, ring and Johnson counters, and shift registers. It establishes the clocked-memory idea on which state machines in Module 4 depend.

## Flip-flops: SR, JK, D and T
- SR latch (NOR/NAND): set and reset; S = R = 1 is invalid for the NOR latch.
- JK flip-flop: like SR but J = K = 1 toggles - eliminates the invalid state.
- D flip-flop: Q follows D at the clock edge (data latch).
- T flip-flop: toggles when T = 1.
- Characteristic table gives Q(next) from inputs and Q; the excitation table gives the required inputs for a desired transition.
**Exam tip:** Memorise both tables for JK and D - they are needed for counter design.

## JK master-slave flip-flop
Two stages (master then slave) clocked on opposite levels. The master reads inputs while the clock is high and the slave updates on the falling edge, preventing race-around (but 1s-catch issue remains for the classic master-slave JK).

## Conversion of flip-flops
- SR to JK: treat J, K and Q as inputs to the SR excitation table, simplify S and R in terms of J, K, Q. For example S = J Q', R = K Q.
- JK to SR: J = S, K = R (with S R not both 1).
General method: write the excitation table of the target FF, map to the available FF's inputs, and minimise.

## Asynchronous (ripple) counters
Each flip-flop clocks the next; count propagates with ripple delay. Mod-6 and mod-10 counters are obtained by decoding the unwanted state and clearing (or by loading). They are simple and cheap but slow for large counts. Up/down counters reverse the count direction using the same idea.

## Synchronous counters
All flip-flops share one clock, so no ripple delay. Design procedure:
1. Draw the state diagram / list states.
2. Choose the flip-flop type and write the next-state table.
3. Use excitation tables to get input expressions.
4. Minimise with K-maps and implement.
**Exam tip:** For mod-n, unused states may be treated as don't cares - state what happens if the counter powers up in one of them.

## Ring and Johnson counters
- Ring counter: a circulating single 1 through a chain of n flip-flops; n states (self-starting needs care).
- Johnson (twisted-ring) counter: feedback is the complement of the last output; 2n states for n flip-flops.

## Shift registers
- SISO: serial in, serial out (delay line).
- SIPO: serial in, parallel out.
- PISO: parallel in, serial out.
- PIPO: parallel in, parallel out.
They are used for data storage, serial communication, multiplication/division by 2 and sequence generation.

## Quick self-check
1. Why does a JK flip-flop avoid the SR invalid state? - When J = K = 1 it toggles instead of being forbidden.
2. How many states does a 4-bit Johnson counter have? - Eight.
3. What is the function of a SIPO register? - Convert serial data into parallel data.
