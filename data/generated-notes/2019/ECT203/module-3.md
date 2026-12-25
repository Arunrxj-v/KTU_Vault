# LOGIC CIRCUIT DESIGN (ECT203) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Sequential circuits store state: the output depends on the present inputs and the past history. This module covers latches and flip-flops, registers, counters and the design of synchronous, asynchronous and mod-N counters.

## Latches and flip-flops
- SR latch (NOR or NAND cross-coupled): holds state; the state with both inputs active is invalid.
- Clocked SR flip-flop: level-sensitive; edge-triggered flip-flops capture data on a clock edge.
- JK flip-flop: Q⁺ = JQ̄ + K̄Q; it fixes the SR invalid state (J = K = 1 toggles).
- Master–slave JK: two gated latches in cascade, avoiding race-around and triggering on the clock edge.
- D flip-flop: Q⁺ = D (used as a data register); T flip-flop: Q⁺ = T ⊕ Q (toggles when T = 1).
- Flip-flop conversion: use excitation tables to derive the inputs of the available flip-flop from the desired next state.
- Characteristic equations: SR Q⁺ = S + R̄Q (with SR = 0); JK Q⁺ = JQ̄ + K̄Q; D Q⁺ = D; T Q⁺ = T ⊕ Q.

## Shift registers
- SIPO (serial in, parallel out), SISO, PISO and PIPO: chains of D flip-flops moving data one stage per clock.
- Universal shift register: supports left shift, right shift, parallel load and hold through a function-select input.

## Ring and Johnson counters
- Ring counter: n flip-flops circulate a single 1 → n states (mod-n); requires initialization.
- Johnson (twisted-ring) counter: the inverted last stage feeds back → 2n states.

## Counter design
- Asynchronous (ripple) counter: each flip-flop clocks the next; simple but delay accumulates; n flip-flops naturally give mod-2ⁿ.
- Synchronous counter: a common clock; build the state table and derive next-state equations with K-maps.
- Mod-N counter (N ≠ 2ⁿ): detect the count N and reset, or design directly from the state table; e.g. mod-6 with 3 flip-flops resets at state 110.
- Example: a mod-5 synchronous up-counter runs 000→001→010→011→100→000.
**Exam tip:** conversion questions provide the excitation table; mod-N design expects the state diagram, next-state table and simplified flip-flop inputs.

## Quick self-check
1. Give the characteristic equation of a JK flip-flop. - Q⁺ = JQ̄ + K̄Q.
2. How many states does an n-bit Johnson counter have? - 2n.
3. Contrast synchronous and asynchronous counters. - Synchronous counters share one clock; asynchronous (ripple) counters clock each stage from the previous stage's output.
