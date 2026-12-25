# Microprocessor And Embedded Systems (MRT206) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
The 8051 is a complete microcontroller - CPU, memory, timers, serial port and I/O on one chip - the natural next step from the 8085. This module covers its architecture, essential assembly programs and the timer/counter distinction.

## Microprocessor vs microcontroller
**Past KTU question:** Differentiate microprocessor and microcontroller.

- **Microprocessor** (8085): CPU only - needs external RAM, ROM, timers and I/O; general-purpose; used in computers.
- **Microcontroller** (8051): CPU plus memory, timers, serial and parallel ports on one chip; application-specific; used in embedded control.

## 8051 architecture
**Past KTU question:** Explain the architecture of 8051 microcontroller with a neat diagram.

- 8-bit CPU with **4 KB internal ROM**, **128 bytes RAM**, **four 8-bit ports** (P0-P3), **two 16-bit timers/counters** (T0, T1), a **full-duplex UART**, **five interrupt sources**, and an 8-bit accumulator, B register, PSW, SP, PC and 16-bit DPTR.
- 128 bytes of RAM include register banks (R0-R7 in four banks), bit-addressable area and general RAM.
- Clock: up to 12 MHz; a machine cycle is 12 clock periods - at 12 MHz that is **1 µs** per machine cycle.
- Ports: P0 is multiplexed address/data (needs external pull-ups), P2 carries the high address, P1 and P3 are general-purpose (P3 has alternate functions: serial, interrupts, timers).

## Assembly programs
### Add two 8-bit numbers
**Past KTU question:** Write an assembly language program to add two 8-bit numbers using 8051.

```
MOV A, #45H   ; first number
MOV R0, #32H  ; second number
ADD A, R0     ; A = A + R0
MOV R1, A     ; store result
```

### Multiply 48H by 35H
**Past KTU question:** Write an assembly language program using 8051 to multiply the numbers 48H and 35H.

```
MOV A, #48H
MOV B, #35H
MUL AB      ; A = low byte, B = high byte
```
48H = 72, 35H = 53; product = 3816 = **0EE8H**, so A = E8H and B = 0EH.

### Divide two 8-bit numbers
**Past KTU question:** Write an assembly language program using 8051 to divide two 8 bit numbers.

```
MOV A, #dividend
MOV B, #divisor
DIV AB      ; A = quotient, B = remainder
```

## CALL instruction
**Past KTU question:** Interpret the usage of CALL statement in 8051 microcontroller.

- `CALL addr` (LCALL/ACALL) pushes the return address (PC) onto the stack, then jumps to the subroutine; `RET` pops the address and resumes.
- Used for reusable routines (delay, display, arithmetic), modular code, and nested calls. The stack pointer must be initialised, and nesting is limited by internal RAM. ACALL is a 2-byte call within the same 2 KB page; LCALL is 3-byte and anywhere in the 64 KB space.

## Timers and counters
**Past KTU question:** State the differences between a timer and counter.

- A **timer** counts internal machine cycles (clock source) - used for delays, periodic interrupts, baud-rate generation.
- A **counter** counts external events on T0/T1 pins - used for event counting, frequency measurement.
- Both use TMOD (mode and function) and TCON (control: TR bits, TF flags); modes 0-3 (13-bit, 16-bit, 8-bit auto-reload, split). Interrupt-driven operation is typical.

## Quick self-check
1. **How many machine cycles per second at 12 MHz?** - 1 million (1 µs per machine cycle).
2. **What does MUL AB produce?** - The 16-bit product in A (low) and B (high).
3. **Give one difference between timer and counter.** - Timer counts internal clock pulses; counter counts external events on the T0/T1 pins.
