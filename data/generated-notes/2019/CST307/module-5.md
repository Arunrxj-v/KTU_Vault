# Microprocessors And Microcontrollers (CST307) - Module 5

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module shifts from the 8086 family to the 8051 microcontroller: its architecture, register and memory organisation, interrupts, addressing modes and instruction set. Small example programs show how the pieces fit together.

## 8051 Architecture

The 8051 is an 8-bit Harvard-architecture microcontroller with separate program and data memories.

- 4 KB on-chip ROM, 128 bytes on-chip RAM, expandable externally to 64 KB each.
- 8-bit ALU, accumulator, B register, program status word (PSW), 16-bit DPTR and PC.
- Four 8-bit ports P0–P3, two 16-bit timers/counters, UART, five interrupt sources, and an oscillator input.
- Program memory is code (read) space; data memory is separate, which is the Harvard distinction.

**Exam tip:** draw the block diagram and label ports, timers, serial port, ALU, PC, DPTR and PSW.

## Register Organization

- **Bank of registers:** 8 general registers R0–R7, four banks selected by PSW bits RS0/RS1.
- **Bit-addressable RAM:** 16 bytes (20H–2FH), each bit individually addressable.
- **Accumulator A:** most operations use it; **B** is used by MUL/DIV.
- **PSW:** carry (CY), auxiliary carry (AC), user flag F0, register bank select (RS1, RS0), overflow (OV), parity (P).
- Stack pointer (SP) points to the top of the stack, initialised to 07H; the stack grows upward.

## Memory and I/O Addressing

- **Program memory:** addressed by PC (internal 0000H–0FFFH, external 1000H upward), read with MOVC.
- **Data memory:** internal 00H–7FH (lower 128 bytes: register banks, bit area, scratch), 80H–FFH is SFR space; external up to 64 KB via MOVX.
- **I/O ports:** mapped as special function registers (P0 = 80H, P1 = 90H, P2 = A0H, P3 = B0H).
- Port 0 needs external pull-ups and doubles as address/data in expanded systems; port 2 supplies the high address byte.

## Interrupts and Stack

- Five sources: INT0, T0, INT1, T1, serial (RI/TI), with vectors 03H, 0BH, 13H, 1BH, 23H.
- IE register enables each source (EX0, ET0, EX1, ET1, ES, EA global enable).
- IP register sets priority.
- On interrupt, the PC is pushed onto the stack and the vector is loaded; RETI returns.
- The stack is in internal RAM (default SP = 07H), growing upward, limited to 128 bytes.

## 8051 Addressing Modes

- **Immediate:** MOV A, #55H.
- **Register:** MOV A, R3.
- **Direct:** MOV A, 30H (or an SFR, e.g. P1).
- **Register indirect:** MOV A, @R0 (R0/R1 only).
- **Indexed:** MOVC A, @A+DPTR for table lookup; MOVX A, @DPTR for external data.
- **Bit addressing:** SETB 20H.0, JB ACC.7, label.

## Instruction Set (Main Groups)

- **Data transfer:** MOV, MOVX, MOVC, PUSH, POP, XCH, XCHD.
- **Arithmetic:** ADD, ADDC, SUBB, INC, DEC, MUL AB, DIV AB, DA A (decimal adjust after BCD addition).
- **Logical:** ANL, ORL, XRL, CLR, CPL, RL, RR, RLC, RRC, SWAP.
- **Boolean:** SETB, CLR, CPL, JC, JNC, JB, JNB, JBC, ANL C,bit; ORL C,bit; MOV C,bit.
- **Control transfer:** LJMP, SJMP, AJMP, LCALL, ACALL, RET, RETI, JZ, JNZ, CJNE, DJNZ.
- Bit operations, not just byte operations, are the 8051's distinguishing feature.

## Simple Programs

Square wave on P1.0:

```
START: CPL P1.0
       ACALL DELAY
       SJMP START
```

Delay loop:

```
DELAY: MOV R1, #255
L1:    MOV R2, #255
L2:    DJNZ R2, L2
       DJNZ R1, L1
       RET
```

Other typical tasks: adding two 8-bit numbers, finding the largest element of a block, LED blink, and reading a switch with bit instructions.

**Exam tip:** show the register initialisation, the loop, and a comment for each line; the exam usually asks for a small program, not optimisation.

## Quick self-check

1. Is the 8051 a Harvard or von Neumann architecture? Harvard: separate program and data memory.
2. What is the reset value of the stack pointer? 07H.
3. Which register is used for table lookup? DPTR with MOVC A, @A+DPTR.
