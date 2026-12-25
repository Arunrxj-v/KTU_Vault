# Digital Electronics (RAT205) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module studies the two most important sequential subsystems: shift registers and counters. It covers their modes of data movement, the classification of counters, and the design of synchronous counters.

## Shift registers
A shift register stores and shifts bits on each clock pulse.
- **SISO (serial in, serial out):** the output of one flip-flop feeds the next; delayed serial data.
- **SIPO (serial in, parallel out):** serial data is shifted in, then read in parallel; used for serial-to-parallel conversion.
- **PISO (parallel in, serial out):** parallel data is loaded, then shifted out serially.
- **PIPO (parallel in, parallel out):** a simple buffer/register.
- **Bidirectional:** shifts left or right depending on a direction control.
- **Universal shift register:** supports hold, shift left, shift right and parallel load, selected by mode inputs.
- Applications: serial communication, data storage, sequence generation and multiplication/division by powers of two.

**Exam tip:** Draw the flip-flop chain and label the clock and control lines; most register questions are diagram-based.

## Asynchronous counters
- An **asynchronous (ripple) counter** clocks only the first flip-flop; each output clocks the next, so the bits ripple.
- Output frequency is divided by 2 at each stage, so an n-bit counter divides by 2ⁿ.
- **Modulus (MOD):** the number of distinct states before repeating; a 3-bit ripple counter has MOD 8.
- **Up counter** counts 000 → 111; **down counter** counts in reverse; **up/down** uses a direction control.
- Ripple delay is the main drawback; decoding can produce glitches.

## Mod-N counters, ring and Johnson counters
- **Mod-N counter:** counts N states and resets, e.g., MOD 10 (decade) counts 0-9. Design by detecting the terminal state and clearing (asynchronous) or by placing the next state (synchronous).
- **Ring counter:** a circulating single 1 through a shift register, e.g., 1000 → 0100 → 0010 → 0001; the modulus equals the number of flip-flops, and decoding is simple.
- **Johnson (twisted-ring) counter:** the inverted output feeds back, giving 2n states; it is a divide-by-2n counter with glitch-free decoding.
- Self-starting considerations: a ring counter must be initialised, since all-zero is a lock-up state.

## Synchronous counter design
- All flip-flops share the clock, so outputs change simultaneously - no ripple delay.
- Design steps:
  1. State diagram and state table for the required sequence.
  2. Choose flip-flops (JK or D are common).
  3. Excitation table: determine each flip-flop input needed for each transition.
  4. K-map minimise the input equations in terms of present states.
  5. Draw the circuit and check unused states.
- Example: a MOD-6 synchronous counter uses three flip-flops and resets at 110.
- Synchronous counters are preferred in high-speed systems; asynchronous ones are simpler and cheaper.

## Quick self-check
1. What is the modulus of an n-bit ripple counter? - 2ⁿ.
2. How many states does a 4-bit Johnson counter have? - 8 (2n).
3. Why is a synchronous counter faster than a ripple counter? - All flip-flops are clocked together, eliminating cumulative ripple delay.
