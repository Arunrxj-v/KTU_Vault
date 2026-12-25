# MICROCONTROLLERS AND EMBEDDED SYSTEMS (RAT206) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module reviews basic computer architecture and then introduces the 8051 microcontroller - its architecture, register organisation, memory organisation, instruction set and addressing modes.

## Review: computer architecture basics
A computer has a CPU (ALU, control unit and registers), memory and I/O, connected by a system bus (address bus, data bus, control bus). RISC uses a small, simple instruction set with mostly single-cycle execution and many registers; CISC has complex, variable-length instructions. Von Neumann architecture shares one memory for program and data; Harvard architecture separates program and data memories, which is faster and common in microcontrollers.

## Microprocessor vs microcontroller and 8051 architecture
A microprocessor is a CPU only and needs external memory and peripherals. A microcontroller integrates the CPU, memory (ROM/RAM) and peripherals (timers, serial port, I/O) on one chip.

The 8051 features an 8-bit CPU, 4 KB ROM, 128 bytes RAM, two timers, a serial port, 32 I/O lines, five interrupt sources and a 12-clock machine cycle (1 µs at 12 MHz).

## 8051 register organisation and SFRs
Important registers: accumulator (A), B register, program status word (PSW - carry, auxiliary carry, parity, overflow and register bank select), data pointer (DPTR, 16-bit), stack pointer (SP) and program counter (PC). Special function registers (SFRs) occupy addresses 80H-FFH in the direct-address space: ports P0-P3, TCON, TMOD, SBUF, SCON, IE, IP, TH0/TL0, TH1/TL1, PSW, ACC and B. Four register banks (R0-R7) are selected by PSW bits.

## Memory organisation
The 8051 uses a Harvard structure: program memory (code in ROM, up to 64 KB addressed by PC and DPTR) is separate from data memory. Data memory has 128 bytes internal: register banks (00H-1FH), bit-addressable area (20H-2FH), scratchpad (30H-7FH) and SFRs (80H-FFH); external data memory extends to 64 KB via MOVX. Bit addressing allows single-bit operations.

## Instruction set and addressing modes
Instruction groups:

- **Arithmetic:** ADD, SUBB, MUL, DIV, INC, DEC.
- **Data transfer:** MOV, MOVC, MOVX, PUSH, POP.
- **Logical:** ANL, ORL, XRL, CLR, CPL.
- **Control transfer:** LJMP, AJMP, SJMP, JZ, JNZ, DJNZ, CALL, RET, RETI.
- **Bit-oriented:** SETB, CLR, JB, JNB, JC.
- **Data exchange:** XCH, XCHD.

The syllabus treats the detailed instruction set as familiarisation only, not for exams.

Addressing modes: immediate, register, direct, register-indirect, indexed (MOVC A,@A+DPTR), bit, relative and absolute.

## Quick self-check
1. Differentiate Harvard and Von Neumann architecture. - Harvard separates program and data memory buses; Von Neumann shares one memory space.
2. How many register banks does the 8051 have? - Four banks of eight registers, selected by PSW.
3. Name any three SFRs. - ACC, PSW, TMOD (also SCON, SBUF, IE, IP, ports).
