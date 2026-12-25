# Foundations of Computing: From Hardware Essentials to Web Design (GXEST203) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module moves from how data is represented to how the CPU executes it: binary numbers and text codes, CPU architecture, instruction formats and the fetch-execute cycle.

## Binary representation of data and numbers
Computers store everything as bits (0/1). A number in base b uses positional weights bⁿ.
- Binary (base 2) → decimal: 1011₂ = 8 + 0 + 2 + 1 = 11.
- Decimal → binary: repeated division by 2, collecting remainders bottom-up.
- Hexadecimal (base 16) is compact notation for binary: each hex digit is 4 bits (A = 1010).
- Fractions use negative powers: 0.101₂ = 0.5 + 0.125 = 0.625.

## Integer representation
- **Unsigned:** all bits represent magnitude.
- **Sign-magnitude:** leftmost bit is sign; has two zeros.
- **1's complement:** invert all bits of the magnitude.
- **2's complement:** invert and add 1 - the standard method, since subtraction becomes addition and there is one zero. Example: in 8 bits, -5 = 11111011.
- **Range** for n-bit 2's complement: -2^(n-1) to 2^(n-1) - 1.

## Data storage units
1 bit = one binary digit; 1 byte = 8 bits; 1 kilobyte = 1024 bytes (2¹⁰); megabyte, gigabyte, terabyte follow in powers of 1024.

## ASCII and Unicode
- **ASCII:** 7-bit code for 128 English characters (A = 65, a = 97, 0 = 48).
- **Extended ASCII:** 8 bits, 256 symbols.
- **Unicode:** a universal code covering the world's scripts and emoji; UTF-8 is a variable-length encoding (1-4 bytes per code point) that is backward-compatible with ASCII.

## CPU architecture and instruction set
The **CPU** contains:
- **ALU** - performs arithmetic and logic.
- **Registers** (accumulator, program counter PC, instruction register IR, general registers).
- **Control unit** - decodes instructions and generates control signals.
The **instruction format** has an opcode plus operands (registers, memory address or immediate value), e.g. `ADD R1, R2`. An **instruction set** is the collection of instructions a CPU supports (RISC: simple fixed-length; CISC: rich variable-length).

## Assembly language basics
Assembly is a human-readable form of machine code: mnemonics (`MOV`, `ADD`, `LOAD`, `JMP`) with labels and operands. Example: `LOAD R1, [1000]` loads a memory word; `ADD R1, R2` adds; `STORE [1000], R1` writes back.

## Fetch-execute cycle
1. **Fetch:** the control unit reads the instruction at the address in the PC into the IR, and increments the PC.
2. **Decode:** the opcode is interpreted.
3. **Execute:** the ALU or memory unit performs the operation.
4. **Store/update:** the result is written to a register or memory; repeat.
**Exam tip:** PC → IR → decode → execute is the expected ordering in answers; mention interrupts as an optional check between cycles.

## Quick self-check
1. 8-bit 2's complement of -5? — 11111011.
2. Range of an 8-bit 2's complement integer? — -128 to 127.
3. First step of the fetch-execute cycle? — Fetch the instruction at the PC into the IR and increment the PC.
