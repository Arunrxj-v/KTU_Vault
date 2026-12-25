# Microprocessor And Embedded Systems (MRT206) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module turns 8085 knowledge into programs. It explains machine cycles and T-states, shows how to read a timing diagram, and works through the classic assembly programs for two's complement and multi-byte addition.

## Machine cycles and T-states
**Past KTU question:** What are the machine cycles required to execute the instruction MVI C,00H? Also state the number of T states required.

- A **machine cycle** is one complete bus operation: opcode fetch, memory read, memory write, I/O read, I/O write.
- A **T-state** is one clock period. Typical durations: opcode fetch = 4 T (or 6 for some), memory read/write = 3 T, I/O read/write = 3 T.
- `MVI C, 00H` is a 2-byte instruction: **opcode fetch (4 T) + memory read (3 T) = 2 machine cycles, 7 T-states.** For a 3 MHz clock that is 7/3 µs ≈ 2.33 µs.

## Timing diagram: INR M
**Past KTU question:** Draw the timing diagram for the instruction INR M.

`INR M` increments the byte at the address in HL; it is a 1-byte instruction with **3 machine cycles**:
1. **Opcode fetch** (4 T): address on A8-A15/A0-A7 = PC; AD0-AD7 carries the opcode; IO/M = 0, RD = 0; ALE latches the low address.
2. **Memory read** (3 T): address = HL on the bus; data (the byte) read into the CPU.
3. **Memory write** (3 T): address = HL; the incremented byte written back; WR = 0.

Total = **10 T-states**. In the diagram, draw CLK, A8-A15, AD0-AD7 (opcode, then data in, then data out), ALE, IO/M, RD and WR, with each machine cycle labelled.

**Exam tip:** Always mark ALE, IO/M, RD and WR in each cycle - most of the marks are for the control signals, not the clock.

## Assembly programs
### Two's complement of a number
**Past KTU question:** Write an assembly language program to find the 2's complement of a number.

```
LDA 2500H    ; load the number
CMA          ; 1's complement
INR A        ; add 1 -> 2's complement
STA 2501H    ; store result
HLT
```
(Alternative: `CMA` followed by `ADI 01H`.)

### Add five decimal numbers stored at 2501H-2505H, sum at 2450H/2451H
**Past KTU question:** Write an assembly language program to add the five decimal numbers 65, 46, 35, 87 and 98. The numbers are placed in memory locations 2501 to 2505 H. The sum is to be stored in the memory locations 2450 and 2451 H.

```
LXI H, 2501H   ; pointer to data
MVI C, 05H     ; count = 5
MVI A, 00H     ; low byte of sum
MVI B, 00H     ; high byte (carry)
LOOP: ADD M    ; add byte
      JNC SKIP
      INR B    ; propagate carry
SKIP: INX H
      DCR C
      JNZ LOOP
      STA 2450H ; low byte
      MOV A, B
      STA 2451H ; high byte
      HLT
```
Check: 65 + 46 + 35 + 87 + 98 = 331 = 014BH, so 2450H = 4BH and 2451H = 01H.

## Quick self-check
1. **How many T-states does `MVI C,00H` take?** - 7 (4 for opcode fetch + 3 for memory read).
2. **Which control signals are active during a memory write?** - IO/M = 0 and WR = 0, with RD = 1.
3. **What is the sum in the five-number example?** - 331 decimal = 014BH (4BH at 2450H, 01H at 2451H).
