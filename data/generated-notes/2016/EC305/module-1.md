# Microprocessors and Microcontrollers (EC305) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the 8051 assembly-language experiments: data transfer and exchange between memory locations, finding the largest/smallest value, sorting, displaying digits on a 7-segment display, and generating delays with Timer 0. These experiments teach the 8051 instruction set, registers and port programming.

## Experiment 1: Data transfer/exchange between memory locations (8051)
**Aim:** move a block of data and exchange bytes between specified memory locations.
- Use registers `R0` and `R1` as pointers: `MOV R0,#30H` / `MOV R1,#40H`.
- Copy: `MOV A,@R0` then `MOV @R1,A`. Exchange two bytes: `MOV A,@R0` / `XCH A,@R1` / `MOV @R0,A`.
- Loop with `DJNZ R2, label` to copy N bytes.
- **Exam tip:** remember `@Ri` addressing works only with `R0`/`R1`, and `XCH A,@Ri` swaps the accumulator with memory in one instruction.

## Experiment 2: Largest/smallest from a series (8051)
**Aim:** find the largest (and smallest) number in an array.
- Initialize the accumulator with the first byte, then compare with each next byte: `CJNE A,@R0, NEXT`.
- `CJNE` sets carry if `A < @R0`; if carry is set, load the larger value into A (`MOV A,@R0`).
- For the smallest, keep the value when carry is *not* set.
- Store the result with `MOV 50H,A`.
- **Exam tip:** `CJNE` does not modify the operands - it only sets CY - and the branch decision is exactly what the carry flag tells you.

## Experiment 3: Sorting data - ascending/descending (8051)
**Aim:** arrange an array in ascending or descending order.
- Bubble sort: compare adjacent bytes with `CJNE`; if they are out of order, swap them.
- Inner loop for one pass, outer loop repeated N−1 times; a flag can stop early when no swap occurs.
- Descending order is the same comparison with the swap condition reversed.
- **Exam tip:** write the pseudo-code before the assembly - examiners give marks for the algorithm.

## Experiment 13: Display 0-9 on a 7-segment display (Port 2)
**Aim:** multiplex digits 0-9 on a common-cathode 7-segment display connected to Port 2.
- Store the segment codes in a look-up table (e.g. `0 → 0x3F`, `1 → 0x06`, `2 → 0x5B`, `3 → 0x4F`, `4 → 0x66`, `5 → 0x6D`, `6 → 0x7D`, `7 → 0x07`, `8 → 0x7F`, `9 → 0x6F`).
- Read the table with `MOVC A,@A+DPTR` after setting `DPTR` to the table address.
- Output each code to Port 2 with `MOV P2,A`, then call a delay before the next digit.
- **Exam tip:** know the difference between common-cathode (segment driven high) and common-anode (segment driven low, code complemented).

## Experiment 14: Timer 0 delay and LED blinking (8051)
**Aim:** use Timer 0 in mode 1 (16-bit) to generate a delay and blink an LED.
- Configure TMOD: `MOV TMOD,#01H` (Timer 0, mode 1).
- Load `TH0`/`TL0` with the initial count; the timer overflows after `65536 − count` machine cycles.
- Start with `SETB TR0`; poll `JNB TF0,$`; clear `CLR TF0` and reload.
- Machine cycle = 12 clock periods for the classic 8051, so at 12 MHz one machine cycle is 1 µs; a 50 ms delay needs 50,000 counts.
- **Exam tip:** `TH0`/`TL0` hold the *high/low* bytes of the same 16-bit count - compute `65536 − 50000 = 15536 = 0x3CB0`, so `TH0 = 0x3C`, `TL0 = 0xB0`.

## Quick self-check
1. Which registers can be used for indirect addressing in the 8051? - `R0` and `R1`.
2. What does `CJNE A,@R0,NEXT` set? - The carry flag (and the zero flag), without changing A.
3. Why is Timer 0 mode 1 called 16-bit mode? - Because `TH0` and `TL0` together form one 16-bit counter.
