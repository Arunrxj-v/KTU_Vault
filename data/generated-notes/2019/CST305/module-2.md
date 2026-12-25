# System Software (CST305) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module treats the assembler in detail: the basic functions it performs, the format of its object-code output (header, text and end records), the data structures it maintains, the classic two-pass algorithm with location-counter processing and symbol resolution, and hand assembly of SIC/XE programs.

## SIC/XE Programming
An SIC/XE program is a sequence of source statements: instructions, assembler directives and comments, with an optional label in the first column and an operation mnemonic followed by operands. Addresses can be direct, immediate (`#`), indirect (`@`), indexed (`,X`), PC-relative or base-relative, and format 4 (`+`) allows full 20-bit addressing. Programs are organized into control sections when they must be assembled and relocated separately.

## Basic Functions of the Assembler
1. **Convert mnemonic opcodes** to machine codes.
2. **Convert symbolic operands** (labels) to machine addresses, using the symbol table.
3. **Assemble machine instructions** by combining opcode, address and flags into the instruction format.
4. **Assemble data constants** (BYTE, WORD) into their binary form.
5. **Process directives** (START, END, RESB, EQU, BASE, CSECT...).
6. **Write the object program** and assembly listing.
7. **Generate loader-relevant information** - load address, length, relocation and external references.

## Assembler Output Format
The object program is a sequence of records:

- **Header record (H):** `H^PROGNAME^STARTADDR^LENGTH` - program name, starting address, total length (all hex, fixed width).
- **Text record (T):** `T^STARTADDR^LENGTH^OBJECTCODE...` - up to 30 bytes of object code per record (a line limit), with the record's start address and byte count.
- **End record (E):** `E^FIRSTEXECADDR` - marks the end and gives the entry point.
- **Modification record (M):** for relocation - marks a field whose address must be adjusted by the loader.
- **Define record (D)** and **Refer record (R):** for external symbols in control sections.

**Exam tip:** be able to build these records by hand for a 5-10 line program.

## Assembler Data Structures
- **Location counter (LOCCTR):** tracks the address of the current statement.
- **OPTAB:** operation code table - mnemonic → opcode, format, length.
- **SYMTAB:** symbol table - label, value (address), flags (relative/absolute/external), block/control-section info.
- **Input line buffer** and **object code buffer** for one statement at a time.
- **Block table / section table** when program blocks or control sections are used.

## Two-Pass Assembler Algorithm
**Pass 1** (define symbols):
1. Initialize LOCCTR to the START address; write the header record.
2. For each line: if it has a label, enter it in SYMTAB with its LOCCTR value (error if duplicate).
3. Look up the opcode in OPTAB to find the instruction length (or process directives: WORD = 3, BYTE = number of bytes, RESB/RESW advance LOCCTR without generating code).
4. Add the length to LOCCTR.
5. At END, save the program length for the header record.

**Pass 2** (assemble):
1. Set LOCCTR to the start address again.
2. For each line: look up the opcode and label, compute the target address, set addressing-mode bits, generate the object code, and append it to the current text record.
3. Flush text records at 30 bytes or when a new address follows a RESB/RESW gap or a different section.
4. Write the end record with the first executable instruction.

**Exam tip:** the two passes exist because forward references cannot be resolved in one pass without backpatching.

## Hand Assembly of SIC/XE Programs
Hand assembly means applying the algorithm manually: assign addresses using instruction lengths (1/2/3/4 bytes), build SYMTAB, then encode each instruction - opcode nibble, addressing flags (n, i, x, b, p, e) and disp/address - and finally write the H/T/E records. Practice with short loops and BYTE/WORD constants.

## Quick self-check
1. **Why does the assembler need two passes?** Forward-referenced labels are unknown during the first pass.
2. **What is stored in the header record?** Program name, start address and length.
3. **Which table maps mnemonics to opcodes?** OPTAB.
