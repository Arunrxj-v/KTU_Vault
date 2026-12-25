# Linear Integrated Circuits And Digital Electronics(Mc) (EC212) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module moves from combinational logic to circuits with memory: flip-flops, counters and shift registers. It covers SR, JK, D and T flip-flops, the race-around problem and its master-slave solution, synchronous and asynchronous counters, register types, and the SRAM-versus-DRAM comparison.

## Flip-flops
Definition: A bistable element storing one bit.
- SR flip-flop: characteristic equation Q(next) = S + R'Q, with SR = 0 (the NOR version forbids S = R = 1).
- JK flip-flop: Q(next) = JQ' + K'Q; it toggles when J = K = 1.
- D flip-flop: Q(next) = D. T flip-flop: Q(next) = T xor Q.
- Edge triggering (master-slave or edge-triggered design) makes timing predictable.
**Past KTU question:** Discuss in detail about SR flip flop and obtain its characteristic equation; specify the excitation table and characteristic equation of RS flip flop.

## Race-around condition and master-slave
Definition: Race-around occurs in a level-triggered JK flip-flop with J = K = 1, where the output toggles many times during one clock pulse.
- It happens because the propagation delay is shorter than the clock pulse width.
- Solutions: narrow the clock pulse, use edge triggering, or use a master-slave configuration.
- Master-slave: two flip-flops in series; the master samples on one clock edge and the slave transfers on the other, so the output changes once per clock.
- Master-slave JK is not strictly edge-triggered but behaves like it in the toggle case.
**Past KTU question:** How can we overcome the race-around problem in a JK flip flop; explain the importance of master-slave FFs with an example.

## Counters
Definition: Sequential circuits that cycle through a sequence of states.
- Asynchronous (ripple): each flip-flop clocks the next; simple but delays accumulate.
- Synchronous: a common clock; faster and glitch-free but needs control logic.
- Up/down counters use a direction input to increment or decrement.
- Design method: state diagram, state table, excitation table, then K-maps for flip-flop inputs.
- Modulo-N counters reset when the count reaches N, e.g. a decade counter decoding count 10.
**Past KTU question:** Design an asynchronous 4-bit UP-DOWN counter using JK flip flops; design and implement a 3 bit synchronous down counter.

## Shift registers
Definition: A register that moves data one bit per clock.
- SISO delays data; SIPO converts serial to parallel; PISO converts parallel to serial; PIPO holds a word.
- Bidirectional and universal registers add mode control.
- Applications: serial communication, data conversion, delay lines and pattern generation.
**Past KTU question:** Describe a Parallel In Serial Out (PISO) shift register with a logic diagram; illustrate SIPO and PIPO shift registers and mention their characteristics; categorise the different types of shift registers.

## Semiconductor memories
Definition: Storage arrays built from latch-like cells.
- SRAM: six-transistor cell, fast, no refresh, larger area - used for caches.
- DRAM: one transistor plus a capacitor, dense and cheap, needs periodic refresh - used for main memory.
- EPROM is erased by UV light and reprogrammed slowly; EEPROM is electrically erasable byte-wise with higher endurance but higher cost.
- Flash is a block-wise EEPROM variant; ROM is mask-programmed.
**Past KTU question:** Compare the characteristics of EPROM and EEPROM; distinguish static and dynamic RAM; compare a static RAM with a dynamic RAM.

## Quick self-check
1. Write the JK characteristic equation.
   Answer: Q(next) = JQ' + K'Q.
2. Why does the master-slave flip-flop solve race-around?
   Answer: The master is isolated from the output while it samples, and the slave updates only on the opposite clock edge.
3. Which register type converts a parallel word into a serial stream?
   Answer: PISO (parallel in, serial out).
