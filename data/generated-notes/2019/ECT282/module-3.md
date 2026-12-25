# Microcontrollers (ECT282) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers 8051 programming in assembly language (data types, directives, subroutines, software delays) and in embedded C, including why C is preferred for larger projects.

## 8051 assembly language basics
Assembly statements have the form:

label: mnemonic operands ; comment

Example:
```
LOOP: MOV A,#55H
      MOV P1,A
      ACALL DELAY
      CPL A
      SJMP LOOP
```

### Data types and directives
The 8051 works on 8-bit bytes, with 16-bit registers only for DPTR and PC. Assembler directives:

- ORG 0000H: set the location counter.
- DB 12H,"ABC": define bytes.
- DW: define 16-bit words.
- EQU: define a constant, e.g., COUNT EQU 10.
- END: end of source.
- BIT: assign a bit name.

Codes are stored in program memory; the CPU fetches and executes them.

## Subroutines
A subroutine is a reusable block entered with ACALL/LCALL and exited with RET.

- ACALL has a 2 KB range; LCALL reaches the full 64 KB.
- The return address is pushed onto the stack, so the stack must have room and be balanced.
- RET pops the return address; RETI additionally re-enables interrupt priority logic and is used for interrupt service routines.
- Parameters are passed via registers (A, R0–R7) or fixed RAM locations, since there is no hardware stack-relative parameter passing.

**Exam tip:** Never use RET at the end of an ISR; use RETI, otherwise further interrupts stay blocked.

## Software delay programming
The machine cycle is 12 oscillator periods, so with a 12 MHz crystal one machine cycle is 1 μs.

Simple delay loop:
```
DELAY: MOV R1,#200
L1:    MOV R2,#250
L2:    DJNZ R2,L2
       DJNZ R1,L1
       RET
```
Each DJNZ takes two machine cycles, so the inner loop is about 500 μs and the total is roughly 200 × 0.5 ms ≈ 100 ms. Delays are approximate; they vary with clock frequency and interrupt load.

**Exam tip:** Calculate delay = (number of machine cycles) × (machine-cycle time). State the assumed crystal frequency in numerical answers.

## Embedded C for the 8051
Embedded C keeps assembly's hardware proximity but adds structure, portability, and readability.

Advantages: easier code for complex logic, functions and libraries, faster development and maintenance, compiler optimisation, and standard data types and arithmetic (int, char, bit, sfr definitions). Typical compilers (Keil C51) let you declare SFRs:
```c
sfr P1 = 0x90;
sbit LED = P1^0;
```
Typical structure: a main loop plus interrupt service functions, initialisation of ports/timers/serial, and delay functions.

**Exam tip:** `bit` and `sfr` are 8051-specific keywords; standard C has no direct port access without such extensions.

## Quick self-check
1. Difference between ACALL and LCALL? ACALL is a 2 KB-range call; LCALL covers the full 64 KB, both 2-byte instructions.
2. Why use RETI instead of RET in an ISR? RETI restores the interrupt logic; RET does not.
3. Give one advantage of embedded C over assembly. Faster, more maintainable development with structured code.
