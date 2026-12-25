# FUNDAMENTALS OF ANALOG AND DIGITAL ELECTRONICS (MRT282) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Module 4 covers sequential logic. It starts with the SR, D, JK and T flip-flops and the master-slave flip-flop, then shift registers, synchronous and asynchronous counters, modulo and ring counters, and sequence detectors.

## Flip-flops: SR, D, JK and T
A flip-flop is a bistable memory element that stores one bit.
- SR: S = 1 sets Q = 1, R = 1 resets Q = 0; S = R = 1 is an invalid state (race condition), rectified by the JK flip-flop.
- D: Q(t+1) = D; used for data storage and shift registers.
- JK: J sets, K resets, and J = K = 1 toggles; Q(t+1) = JQ' + K'Q.
- T: Q(t+1) = T⊕Q; toggles when T = 1.

## Master-slave flip-flop
- Two flip-flops in cascade: the master is enabled during one clock level, the slave during the other.
- Data reaches the output only on the clock edge, which eliminates race-around in the JK flip-flop.
- In the classic master-slave configuration the output changes on the falling edge.

## Shift registers
A chain of flip-flops that moves data one position per clock pulse.
- SISO: serial in, serial out - acts as a delay line.
- SIPO: serial in, parallel out.
- PIPO: parallel in, parallel out.
- PISO: parallel in, serial out.

## 3-bit synchronous and asynchronous counters
- Asynchronous (ripple) counter: each flip-flop is clocked by the previous output, counting 000-111 (mod-8) with cumulative ripple delay.
- Synchronous counter: all flip-flops share one clock, so there is no ripple delay and the speed is higher.
- In a 3-bit synchronous counter built from T flip-flops: T0 = 1, T1 = Q0, T2 = Q0·Q1.
- The modulus is the number of distinct states counted.

## Modulo-3 counter
- Counts three states and returns to the start - a modulus of 3.
- Built from two flip-flops by clearing them when the state 11 is detected.
- State sequence: 00 → 01 → 10 → 00.

## Ring counter
- A shift register whose last output feeds the first input.
- A single 1 circulates: 1000 → 0100 → 0010 → 0001 → 1000.
- Its modulus equals the number of flip-flops, and it needs initialisation.

## Sequence detector
- A sequential circuit that outputs 1 when a given bit pattern arrives (for example "101").
- Design flow: state diagram → state table → flip-flop excitation → logic equations.
- For an overlapping "101" detector: S0 (none), S1 (got 1), S2 (got 10).

## Quick self-check
1. **Q:** What does a JK flip-flop do when J = K = 1? **A:** It toggles its output on each clock.
2. **Q:** How many states has a 3-bit counter? **A:** Eight (000 to 111), so it is a modulus-8 counter.
3. **Q:** How is the race-around problem solved? **A:** By using a master-slave or edge-triggered flip-flop.
