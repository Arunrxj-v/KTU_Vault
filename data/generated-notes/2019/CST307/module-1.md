# Microprocessors And Microcontrollers (CST307) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces the 8085 and 8086 microprocessors: their internal architecture, signal groups, memory organisation and operating modes. It also compares the 8086 with the 8088 and ends with the machine-language instruction format, the foundation for assembly programming in Module 2.

## 8085 Microprocessor: Basic Architecture

The 8085 is an 8-bit NMOS microprocessor with a 16-bit address bus and an 8-bit data bus.

- **ALU** performs arithmetic and logical operations on 8-bit data.
- **Register set:** A (accumulator), six general-purpose registers B, C, D, E, H, L (used as pairs), the program counter, stack pointer and flags.
- **Timing and control unit** generates control signals; **instruction register and decoder** interpret opcodes.
- 40-pin package, 5 V supply, multiplexed AD0–AD7 address/data lines, clock up to about 3 MHz.

**Exam tip:** draw the block diagram and label the buses; the multiplexed lower address bus needs the ALE signal to demultiplex.

## 8086 Microprocessor: Architecture and Signals

The 8086 is a 16-bit microprocessor with a 20-bit address bus (1 MB address space) and a 16-bit data bus.

- **Bus Interface Unit (BIU):** address generation, instruction queue (6 bytes), segment registers CS, DS, SS, ES, instruction pointer.
- **Execution Unit (EU):** instruction decoding, ALU, eight 16-bit general registers (AX, BX, CX, DX, SP, BP, SI, DI), flag register.
- BIU and EU work in parallel (pipelining), which is the basis of the 8086's speed.
- **Signals:** AD0–AD15 multiplexed address/data, A16–A19/S3–S6, BHE/S7, ALE, RD, WR, M/IO, READY, RESET, CLK, INTR, NMI, HOLD, HLDA, TEST.

## Physical Memory Organization

Memory is byte-addressable but organised in 16-bit words. Address = segment base × 16 + offset, so each segment starts at a paragraph boundary.

- A word at an even address occupies two consecutive bytes; the low byte is at the lower address (little endian).
- Four segments of up to 64 KB: code (CS:IP), data (DS), stack (SS:SP), extra (ES).
- Physical address = (segment register) × 10H + offset, giving 20 bits.

Tiny example: CS = 2000H, IP = 0050H → physical address 20050H.

## Minimum and Maximum Modes of 8086

The level on MN/MX selects the mode.

- **Minimum mode:** the 8086 itself generates all control signals (RD, WR, M/IO, INTA, ALE, DT/R, DEN); used for a single processor.
- **Maximum mode:** a bus controller (8288) decodes status lines S0–S2 to generate control signals; required for multiprocessor systems with the 8289 bus arbiter and 8288.
- In maximum mode, pins 24–31 change meaning (QS0–QS1, LOCK, S0–S2, etc.).

**Exam tip:** compare the two modes in a table: control-signal source, number of processors supported, and the role of the 8288.

## Comparison of 8086 and 8088

- Both use the same 16-bit core and 20-bit address bus.
- 8086 has a 16-bit external data bus; 8088 has an 8-bit external data bus.
- The 8088 has a 4-byte instruction queue, the 8086 a 6-byte queue.
- The 8088's instruction fetch is slower for 16-bit data, but it is cheaper and was used in the IBM PC.

## Machine Language Instruction Format

An 8086 instruction is 1 to 6 bytes long:

- Byte 1: opcode (with D, W bits selecting direction and operand size).
- Byte 2: ModR/M (mode, register, r/m) or register field.
- Optional displacement (0, 1 or 2 bytes) and immediate operand (0, 1 or 2 bytes).

Tiny example: MOV AX, BX is 89 D8H (opcode 10001011, mod 11, reg 011 = BX, r/m 000 = AX).

## Quick self-check

1. How many address lines does the 8086 have? 20, addressing 1 MB.
2. What is the physical address formula? Segment × 16 + offset.
3. Which signal selects minimum or maximum mode? MN/MX (pin 33).
