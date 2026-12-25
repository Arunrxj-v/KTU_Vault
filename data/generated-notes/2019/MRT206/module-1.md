# Microprocessor And Embedded Systems (MRT206) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
The 8085 is an 8-bit microprocessor: a CPU on a chip that fetches instructions from memory and executes them on 8-bit data with a 16-bit address space. This module describes its architecture, addressing modes and status flags - the foundation for programming in the next module.

## 8085 architecture
- **8-bit ALU, accumulator (A)** and temporary registers; general-purpose registers **B, C, D, E, H, L** (usable as pairs BC, DE, HL).
- **16-bit program counter (PC)** and **stack pointer (SP)**; 16-bit address bus (64 KB) and 8-bit data bus, multiplexed as AD0-AD7 with ALE (address latch enable) separating address and data.
- **Flag register**, instruction register/decoder and timing/control unit; interrupt lines (INTR, RST 5.5-7.5, TRAP), SID/SOD, READY, HOLD, RESET.
- Clock typically 3 MHz; instructions take several T-states (one clock period each).
- Memory is organised as 64 KB of bytes; the HL pair commonly holds a memory address (register-indirect addressing).

## Addressing modes
**Past KTU question:** Mention the different types of addressing modes in 8085 with example.

**Past KTU question:** Explain any three addressing modes of 8085 with examples taken from the instruction set.

1. **Immediate:** the operand is part of the instruction - `MVI A, 05H`, `LXI H, 2501H`.
2. **Register:** the operand is in a register - `MOV A, B`, `ADD C`.
3. **Direct:** the instruction contains the 16-bit memory address - `LDA 2450H`, `STA 2450H`.
4. **Indirect (register indirect):** the address is in a register pair - `MOV A, M` (address in HL), `LDAX D`.
5. **Implied/implicit:** the operand is understood - `CMA`, `RAL`, `HLT`, `PUSH B`.

**Exam tip:** For each mode, quote one valid 8085 instruction and say where the operand comes from - examiners look for the instruction, not just the definition.

## Flag register
**Past KTU question:** Explain the flag register in 8085.

Five flags are defined (bits of the PSW; the accumulator is the other byte):
- **S (sign):** set if the result's MSB is 1 (negative in two's complement).
- **Z (zero):** set if the result is zero.
- **AC (auxiliary carry):** set on a carry from bit 3 to bit 4 - used by DAA for BCD arithmetic.
- **P (parity):** set if the result has an even number of 1s.
- **CY (carry):** set on carry out of bit 7 (or borrow) - used by rotate and multi-byte arithmetic.
- Conditional branches (JC, JNC, JZ, JNZ, JP, JM, JPE, JPO) test these flags; `POP PSW`/`PUSH PSW` save and restore them.

## Instruction set overview
- **Data transfer:** MOV, MVI, LDA, STA, LXI, XCHG, PUSH, POP.
- **Arithmetic:** ADD, ADC, SUB, SBB, INR, DCR, DAD, DAA.
- **Logical:** ANA, ORA, XRA, CMA, RLC, RRC, RAL, RAR.
- **Branch:** JMP, JZ/JNZ..., CALL, RET, RST.
- **Stack and I/O:** PUSH/POP, IN, OUT.

## Quick self-check
1. **What is the size of the 8085 address bus?** - 16 bits, giving 64 KB of addressable memory.
2. **Which addressing mode is `MOV A, M`?** - Register indirect (the address is in HL).
3. **Which flag does `DAA` use?** - The auxiliary carry (AC) and carry flags, to adjust BCD results.
