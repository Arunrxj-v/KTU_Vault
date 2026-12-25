# System Software (CST305) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module separates assembler features into machine-dependent ones (instruction formats, addressing modes, program relocation) and machine-independent ones (literals, symbol-defining statements, expressions, program blocks, control sections and linking), then surveys design options - one-pass vs multi-pass - and the MASM implementation.

## Machine-Dependent Features: Instruction Format and Addressing Modes
The assembler must know each instruction's format (1-4 bytes) to advance the location counter and encode it.

- **n/i bits:** `n=1, i=1` → direct; `n=1, i=0` → indirect (`@`); `n=0, i=1` → immediate (`#`); `n=0, i=0` → simple addressing.
- **x bit:** indexed (`,X`).
- **b/p bits:** choose between base-relative and PC-relative addressing.
- **e bit:** format 4 (extended, `+`) with a 20-bit address.

For PC-relative, displacement = target − (PC of the instruction's end), and must fit 12 bits; otherwise use base-relative (target − base address) or format 4. The assembler decides which mode fits - a machine-dependent decision.

**Exam tip:** given a statement, compute the disp field both ways and pick the valid mode.

## Program Relocation
If a program is loaded anywhere other than its assembled address, every address constant inside it must be adjusted. The assembler emits **M (modification) records** naming each field to relocate; the loader adds the actual load address at load time. Absolute values (e.g. immediates) are not relocated.

## Machine-Independent Features: Literals
A literal (`LDA =C'EOF'`, `=X'05'`, `=W'10'`) is a constant whose value is written directly in the operand. The assembler stores literals in a **literal pool** (LTORG) at the end of the program or at the next LTORG directive, assigns addresses, and assembles references to it. Literals do not change the fundamental design but require a literal table and a pool flush.

## Symbol-Defining Statements
- **EQU:** `SYMBOL EQU expression` assigns a value to a symbol (e.g. `MAXLEN EQU 4096`), often for readability or to define constants.
- Interaction with forward references makes EQU tricky: values normally must be known when encountered.
- **ORG:** resets the location counter, useful with program blocks and absolute addresses.

## Expressions
Operands may be arithmetic expressions of symbols and constants (`BUFEND - BUFFER`, `MAX - MIN + 1`). Terms are classified as **absolute** (pure number) or **relative** (relocatable address); the assembler tracks a term's relative/absolute nature so a relocation record is emitted only when the result is relative. Addition of two relative terms is an error; relative − relative gives an absolute value.

## Program Blocks
Blocks group code and data by logical function (`USE` directives), but all blocks are loaded contiguously into one memory image - the assembler rearranges them so code and data can be separated in the source while still producing one object program. The location counter is per block and assembled addresses are assigned in a final pass over blocks. No loader relocation is needed between blocks.

## Control Sections and Program Linking
A **control section** (`CSECT`) is an independent, separately assembled and relocated part of a program. Unlike blocks, control sections may be loaded and relocated independently and can reference each other's symbols:

- **EXTDEF** declares symbols defined here and usable elsewhere.
- **EXTREF** declares symbols used here but defined elsewhere.
- **D** (define) and **R** (refer) records communicate these to the loader.
- The loader performs **program linking**: it resolves external references and relocates each section individually.

**Exam tip:** the standard comparison - blocks share one program and one relocation base; control sections are independently relocated and linked.

## Assembler Design Options
- **One-pass assembler:** generates code as it scans, using backpatching - it leaves placeholders for forward references and fills them when the symbol is later defined. It may produce object code directly to file, or keep tables for a second look. Advantage: speed; disadvantage: more complex handling and no complete listing before the end.
- **Multi-pass (typically two-pass):** simpler, more standard, but scans the source more than once.

## Implementation Example: MASM
MASM is a widely used x86-family assembler. It supports macros, symbolic constants, segments, and directives, and illustrates real-world assembler design: a macro processor front end, segment/section handling, and object formats (OBJ) consumed by a linker. It maps the general concepts of this course onto a production system.

## Quick self-check
1. **How do control sections and program blocks differ?** Blocks are rearranged within one program with one relocation base; control sections are separately relocatable and linked.
2. **What are literals used for, and do they change the assembler design?** They let constants appear directly in operands; they add a literal table and pooling but not a new fundamental design.
3. **When is an M record emitted?** When a field contains a relocatable address that must be adjusted by the loader.
