# Microprocessors and Microcontrollers (EET303) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the 8051-based assembly experiments in the laboratory syllabus: data transfer between memory locations, finding the largest and smallest value in a series, sorting data, displaying digits on a 7-segment display, and using Timer 0 to generate delays. The emphasis is on understanding the 8051 architecture, addressing modes and assembly programming practice.

## Data transfer between memory locations
Data transfer means moving bytes between internal RAM, external memory or SFRs.
- The MOV instruction copies a byte from source to destination; MOVX accesses external memory with the DPTR.
- Registers R0-R7 are the fastest operands; direct and indirect addressing reach internal RAM.
- Typical program: load source address, read the byte, store it, then verify with a debugger or memory display.
**Exam tip:** In the lab viva, be ready to explain the difference between MOV, MOVX and MOVC (external data versus code memory).

## Largest and smallest from a series
Algorithm (8051):
1. Point to the first data byte and copy it to a working register as the assumed largest (or smallest).
2. Decrement the count; for each next byte compare with the current extreme using CJNE.
3. If the new byte is greater (or smaller), update the extreme.
4. Repeat until the count is zero; store the result.
Using CJNE with the carry flag distinguishes greater/less for unsigned numbers.

## Sorting data (ascending/descending)
Bubble-sort example:
1. Load the array and its count.
2. Compare adjacent pairs; swap if out of order (for ascending order, swap when A > B).
3. Repeat passes until no swap occurs.
The DJNZ instruction controls inner and outer loops; the 8051 has a single accumulator, so exchanges go through temporary registers.
**Exam tip:** Write the swap sequence with the accumulator as the temporary store and state the worst-case number of comparisons (n(n-1)/2).

## 7-segment display on Port 2
- A common-cathode display lights a segment when the port bit is high; common-anode is the inverse.
- The code table maps digits 0-9 to segment patterns (e.g., 0 = 3Fh, 1 = 06h for common cathode with segments abcdefg on P2.0-P2.6).
- A lookup table in code memory is read with MOVC A, @A+DPTR; the digit index is the offset.
- Displaying 0-9 means looping through the table with a delay between digits.

## Timer 0 in mode 1 for delays
Timer 0 in mode 1 is a 16-bit up-counter driven by the machine cycle clock.
- TMOD configures mode 1; TH0/TL0 hold the count; TCON starts it (TR0) and shows overflow (TF0).
- Delay computation: machine cycle = 12 oscillator periods (classic 8051). For a 12 MHz crystal, one machine cycle = 1 µs. A count of N = 65536 - delay_µs gives the delay.
- Poll TF0 or use interrupts; reload TH0/TL0 after each overflow for repeated delays.
Tiny example: for a 50 ms delay at 1 µs per count, load 65536 - 50000 = 15536.

## Quick self-check
1. Which instruction accesses external data memory? - MOVX with the DPTR.
2. What does CJNE set besides the carry flag? - It sets carry according to the comparison and jumps when operands differ.
3. How do you compute a Timer 0 mode 1 delay? - Load 65536 - (delay in machine cycles), then wait for TF0.
