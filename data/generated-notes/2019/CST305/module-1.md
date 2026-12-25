# System Software (CST305) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module defines system software and surveys its kinds - assembler, linker, loader, macro processor, editor, debugger, device driver, compiler, interpreter and operating system - then introduces the SIC and SIC/XE machine architectures that the rest of the course uses: their registers, addressing modes, instruction set and assembler directives.

## System Software vs Application Software
**System software** manages and supports the computer itself: it controls hardware, provides a platform, and translates or loads programs. **Application software** solves a user problem (a spreadsheet, a browser, a payroll package). System software is machine-oriented and often written to be hardware-aware; application software is problem-oriented and usually runs on top of system software.

## Kinds of System Software
- **Assembler:** translates assembly language into machine code (object code).
- **Macro processor:** expands macro definitions into source statements before assembly.
- **Linker (linkage editor):** combines separately assembled object modules into one executable, resolving external references.
- **Loader:** brings the object program into memory and starts it.
- **Compiler:** translates a high-level language into assembly or machine code.
- **Interpreter:** executes a high-level statement directly, one at a time, without producing a machine-code file.
- **Text editor:** creates and modifies source text.
- **Debugger:** helps locate and correct runtime errors (breakpoints, single-step, inspection).
- **Device driver:** software that talks to a specific hardware device through its registers and interrupts.
- **Operating system:** manages resources - processes, memory, files, I/O - and provides services to programs.

**Exam tip:** a one-line definition plus an example for each is a standard two-mark question.

## SIC Architecture
The Simplified Instructional Computer (SIC) is a hypothetical machine used to teach system software:
- **Memory:** 32,768 bytes (word size 3 bytes, 24-bit addressable).
- **Registers:** A (accumulator), X (index), L (linkage), PC (program counter), SW (status word).
- **Instruction format:** 8-bit opcode + 15-bit address, fixed 3-byte length.
- **Addressing:** direct and indexed (`X` added to the address); indirect addressing only in SIC/XE.
- **Data:** 24-bit integers (two's complement), 8-bit characters (ASCII), no floating point.
- **I/O:** device codes, one byte at a time (TD/TIXR style instructions).

## SIC/XE Architecture
SIC/XE is an upward-compatible extension:
- **Memory:** 1 MB (20-bit addresses).
- **Extra registers:** B (base), S, T (general), F (floating point), and 48-bit floating-point accumulator.
- **Formats:** format 1 (1 byte, opcode only), format 2 (2 bytes, register-to-register), format 3 (3 bytes), format 4 (4 bytes, 20-bit address).
- **Addressing modes:** immediate (`#`), indirect (`@`), indexed (`X`), base-relative (`B`), PC-relative (`PC`), extended (`+`).
- **Floating point** instructions and more powerful register operations.

**Exam tip:** SIC/XE maintains upward compatibility - SIC instructions remain valid on SIC/XE.

## Instruction Set (representative)
- **Assembler-relevant ops:** LDA (`00`), LDX (`04`), LDT (`74`), STA (`0C`), ADD (`18`), SUB (`1C`), MUL (`20`), DIV (`24`), COMP (`28`), J (`3C`), JEQ (`30`), JLT (`38`), JGT (`34`), TIXR (`B8`), TD (`E0`), RD (`D8`), WD (`DC`).
- Format 2 examples: `COMPR`, `TIXR`, `CLEAR`.

## Assembler Directives
Directives are not instructions; they guide the assembler:
- **START** (begin program, set load address), **END** (end; optionally names first executable instruction).
- **BYTE** (constant, e.g. `BYTE C'EOF'` or `BYTE X'F1'`), **WORD** (24-bit integer), **RESB/RESW** (reserve bytes/words).
- **BASE** (set base register), **EQU** (assign symbol value), **EXPORTS/DEF** style directives for control sections (e.g. `CSECT`, `EXTREF`, `EXTDEF`).

## Quick self-check
1. **Give two system software and two application software examples.** System: assembler, loader. Application: browser, spreadsheet.
2. **How is upward compatibility between SIC and SIC/XE maintained?** Every SIC instruction is valid SIC/XE code; SIC/XE only adds modes, registers and formats.
3. **Difference between a compiler and an interpreter?** A compiler translates the whole program to machine code first; an interpreter executes statements one at a time.
