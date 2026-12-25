# Microprocessors And Microcontrollers (CST307) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers how 8086 instructions name their operands, the main instruction groups, and the assembler support needed to write programs. It closes with assembly language programming, where the instruction set and addressing modes are applied together.

## Addressing Modes of 8086

An addressing mode defines how an instruction locates its operand.

- **Register:** operand in a register (MOV AX, BX).
- **Immediate:** constant in the instruction (MOV AX, 1234H).
- **Direct:** 16-bit offset in the instruction (MOV AX, [2000H]).
- **Register indirect:** operand address in BP, BX, SI or DI (MOV AX, [SI]).
- **Based indexed / indexed:** [BX + SI], [BP + DI], with optional displacement (MOV AX, [BX + SI + 10]).
- **String:** implicit SI/DI operands with the direction flag.

**Exam tip:** default segment registers matter: BX, SI, DI address DS; BP addresses SS.

## Instruction Set: Data Transfer Instructions

Move data without changing flags (mostly).

- MOV, PUSH, POP, XCHG, LEA (load effective address), LDS/LES.
- IN/OUT for port I/O; XLAT for table lookup.
- MOV does not allow memory-to-memory transfers or segment-immediate moves to segment registers.

## Arithmetic Instructions

- ADD, ADC, SUB, SBB, INC, DEC, NEG.
- MUL/IMUL, DIV/IDIV (unsigned and signed); AX holds the product of two 16-bit operands in DX:AX.
- CMP (subtract without storing), DAA/DAS/AAA/AAS for BCD adjustment.
- Flags affected: CF, PF, AF, ZF, SF, OF.

Tiny example: AX = 0005H, BX = 0003H; MUL BX gives DX = 0000H, AX = 000FH.

## Logical Instructions

AND, OR, XOR, NOT, TEST, and shifts/rotates (SHL, SHR, SAL, SAR, ROL, ROR, RCL, RCR).

- AND masks bits, OR sets bits, XOR toggles bits, TEST performs an AND without storing the result.
- Shift instructions affect CF and OF; the count may be an immediate or CL.

## String Manipulation Instructions

Operate on sequences using SI (source) and DI (destination) with the direction flag.

- MOVS/MOVSB/MOVSW, CMPS, SCAS, LODS, STOS.
- Prefixes REP, REPE/REPZ, REPNE/REPNZ control repetition using CX.
- DF = 0 processes forward, DF = 1 (STD) backward.

**Exam tip:** a common program copies a block with CLD, REP MOVSB after setting DS:SI and ES:DI.

## Branch Instructions

- **Unconditional:** JMP (near, short, far), CALL, RET.
- **Conditional:** JZ/JNZ, JC/JNC, JS/JNS, JO/JNO, JP, JCXZ, and signed comparisons JG/JGE/JL/JLE, unsigned JA/JAE/JB/JBE.
- Conditional jumps are short (8-bit displacement).

## Flag Manipulation and Processor Control Instructions

- Flag operations: STC, CLC, CMC, STD, CLD, STI, CLI.
- Processor control: NOP, HLT, WAIT, ESC, LOCK.

## Assembler Directives and Operators

Directives (pseudo-ops) guide the assembler and produce no machine code.

- Data: DB, DW, DD, DUP; section/segment: ASSUME, SEGMENT ... ENDS, END.
- Symbolic: EQU, LABEL; procedure: PROC ... ENDP.
- Operators: OFFSET, PTR, SEG, TYPE, LENGTH, SIZE, and the DUP operator.

Example: `MSG DB 'HELLO', 0` and `BUFFER DB 10 DUP(?)`.

## Assembly Language Programming with 8086

A typical program structure:

```
ASSUME CS:CODE, DS:DATA
DATA SEGMENT
    ARR DW 5, 3, 9, 1
    N   DW 4
DATA ENDS
CODE SEGMENT
START: MOV AX, DATA
       MOV DS, AX
       ...
CODE ENDS
END START
```

Common patterns: block transfer, addition of an array, finding the largest element, string reversal. Always initialise DS from the data segment, and preserve registers you disturb.

## Quick self-check

1. Which addressing mode is `MOV AX, [BX + SI + 4]`? Based indexed with displacement.
2. What does TEST do? Performs a logical AND and sets flags without changing the operand.
3. Which flag controls string direction? DF (clear with CLD for forward processing).
