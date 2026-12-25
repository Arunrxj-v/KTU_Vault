# Microprocessor And Microcontrollers (MR303) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module introduces the 8086 microprocessor - its architecture, pin functions, register organisation and memory segmentation - and then surveys the basic instruction groups used in 8086 assembly programming. These foundations are needed before studying the peripheral chips and the 8051 microcontroller in later modules.

## Architecture of the 8086
The 8086 is a 16-bit microprocessor with a 20-bit address bus (1 MB address space) and a 16-bit data bus. Internally it has two independent units:
- **Bus Interface Unit (BIU):** generates addresses, fetches instructions and operands, and manages the segment registers, instruction pointer and a six-byte instruction queue.
- **Execution Unit (EU):** decodes and executes instructions using the ALU and general-purpose registers.

Because the BIU prefetches up to six instruction bytes while the EU executes, fetch and execution overlap (pipelining). Programmer-visible registers are AX, BX, CX, DX (each splittable into high/low bytes), the pointer/index registers SP, BP, SI, DI, and the segment registers CS, DS, SS, ES.

**Past KTU question:** Sketch and explain in detail about the architecture of 8086.

## Pin diagram of the 8086
The 8086 is a 40-pin DIP with time-multiplexed pins:
- **AD0-AD15:** lower 16 address lines multiplexed with data; **A16-A19/S3-S6** are upper address lines multiplexed with status. **ALE** latches the address (typically into an 8282 latch).
- **Control pins:** RD, WR, M/IO, DT/R, DEN, READY (wait states), RESET, CLK, TEST.
- **Interrupt and bus-control pins:** INTR, NMI, HOLD and HLDA support interrupts and DMA.
- **MN/MX:** selects minimum mode (8086 generates bus control) or maximum mode (an 8288 bus controller decodes status).

**Past KTU question:** Write a short note on pin description of 8086.

## Register organisation, PSW and flag register
The 16-bit Program Status Word holds status flags CF, PF, AF, ZF, SF and OF, plus control flags TF (trap), IF (interrupt enable) and DF (direction for string operations). Status flags are set by arithmetic/logical instructions and tested by conditional jumps. MOV does not affect flags; CMP is a subtraction that discards the result and updates flags only.

**Past KTU question:** Discuss about PSW register.
**Past KTU question:** Write short note on flag register of 8086.

## Memory segmentation
The 1 MB physical memory is viewed as four overlapping 64 KB logical segments selected by CS (code), DS (data), SS (stack) and ES (extra). Every reference is segment:offset, and the physical address is

**Physical address = (segment register x 10H) + offset**

For example, CS = 2000H and IP = 0100H give 20100H. Overlapping segments let a program treat the same bytes as code or data, and moving a segment register relocates a whole program easily.

**Past KTU question:** Give a brief idea about memory segmentation in 8086 microprocessor.

## Instruction groups
- **Data transfer:** MOV, XCHG, PUSH, POP, IN, OUT, LEA.
- **Arithmetic:** ADD, ADC, SUB, SBB, INC, DEC, MUL, IMUL, DIV, IDIV, CMP and DAA (Decimal Adjust after Addition - corrects AL into valid packed BCD after adding BCD operands).
- **Logical:** AND, OR, XOR, NOT, TEST, SHL/SAL, SHR, SAR, ROL, ROR.
- **String:** MOVS, CMPS, SCAS, LODS and STOS, usually repeated with REP (e.g., CLD then REP MOVSB copies CX bytes from DS:SI to ES:DI).
- **Loop:** LOOP decrements CX and jumps while CX is non-zero; LOOPE/LOOPZ and LOOPNE/LOOPNZ also test ZF; JCXZ jumps only when CX = 0.
- **Control transfer:** JMP, conditional jumps (JZ, JNZ, JC, JNC, JS, JO...), CALL/RET and INT/IRET.

**Past KTU question:** Explain briefly about string instruction of 8086.
**Past KTU question:** With example explain about loop instructions.
**Past KTU question:** With example explain about transfer control instructions.
**Past KTU question:** Explain briefly about DAA instruction.
**Past KTU question:** Write any five logical instructions and give example for each instructions.

## Quick self-check
1. **Physical address when CS = 3000H and IP = 0200H?** 30200H.
2. **Which register holds the count for LOOP and string repeats?** CX.
3. **What does DAA do?** Adjusts AL after BCD addition into a valid packed-BCD digit.
