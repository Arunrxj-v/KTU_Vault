# Computer Organization (ITT204) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces the machine from the outside in: the functional units of a computer, how memory is addressed and ordered, the RISC philosophy, and how assembly-level programming and instruction execution work. It provides the vocabulary used by the microarchitecture and memory modules that follow.

## Basic structure and functional units
A computer consists of:

- **CPU** - datapath (ALU, registers) and control unit; executes instructions.
- **Memory** - stores instructions and data, addressed by number.
- **Input/Output** - interfaces to peripherals.
- **Bus** - transfers addresses, data and control between units.

The CPU repeatedly fetches an instruction, decodes it, executes it and writes back the result.

## Memory map and endianness
A **memory map** assigns address ranges to memory, I/O devices and firmware. Each byte has an address; a word occupies consecutive addresses.

**Endianness** is the byte order of a multi-byte value:
- **Little-endian** (x86, RISC-V in practice): least significant byte at the lowest address. 0x12345678 is stored `78 56 34 12`.
- **Big-endian** (many network protocols): most significant byte first, `12 34 56 78`.

**Exam tip:** given a 32-bit value and a byte address, be able to state which byte is at each address in both conventions.

## CISC and RISC
**CISC** (Complex Instruction Set Computer) favours many powerful, variable-length instructions, memory operands and microcoded control (x86). **RISC** (Reduced Instruction Set Computer) favours a small set of simple, fixed-length instructions, load/store architecture, many general registers and hardwired control (MIPS, RISC-V, ARM).

The RISC idea: instructions should be regular and fast, complexity belongs in the compiler. Assembly language is a human-readable form of machine instructions (`add x1, x2, x3`), with labels and pseudo-instructions.

**Assembler directives** (`.text`, `.data`, `.word`, `.globl`, `.align`) tell the assembler about layout and symbols rather than generating instructions. **Assembling** translates mnemonics and labels into binary machine code and resolves addresses; linking combines object files.

## Programming concepts
- **Program flow** - instructions execute sequentially unless control transfers.
- **Branching and conditional statements** - `beq`, `bne`, `blt` implement `if`/`else`.
- **Loops** - a backward branch plus a counter.
- **Arrays** - indexed addressing: base register + scaled index.
- **Function calls** - `jal`/`call` stores a return address; registers pass arguments and results; the stack saves state.

Tiny loop: `i = 0; while (i < n) sum += a[i];` becomes a compare, branch-exit, load, add, increment, jump-back sequence.

## Instruction execution cycle and machine language
The cycle is **fetch → decode → execute → memory access → write back**, with the PC pointing to the next instruction. Machine language instructions encode an opcode plus operand fields - in RISC-V, R-type (opcode, rd, rs1, rs2, funct), I-type (immediate), S-type (store), B-type (branch), U-type and J-type. **Addressing modes** include immediate, register, base/displacement, PC-relative and indexed. The **stored program concept** means instructions and data live in the same memory, so a program is just data the CPU can load and run.

## Evolution of RISC architecture
RISC grew from the observation that compilers use a small subset of CISC instructions. Early machines (IBM 801, Berkeley RISC, Stanford MIPS) showed that simple pipelines could outperform microcoded complexity. Later designs added DSP-like extensions, superscalar execution and 64-bit registers, while ARM and RISC-V now dominate mobile and open architectures.

## Quick self-check
1. How is 0xABCD1234 stored in little-endian? `34 12 CD AB`.
2. What does load/store architecture mean? Only load and store instructions access memory; arithmetic works on registers.
3. Which unit holds the program counter during execution? The CPU control/datapath, with the PC as a register updated each cycle.
