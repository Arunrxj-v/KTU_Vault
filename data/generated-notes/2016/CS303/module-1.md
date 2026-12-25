# System Software (CS303) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces system software - the programs that manage and operate the computer itself - and then studies assemblers in depth: the two-pass assembler's Pass 1 and Pass 2 design, one-pass assemblers, and multi-pass assemblers. Assembler design is the classic example of how a translator converts symbolic source code into relocatable machine code using data structures such as symbol tables and location counters.

## System Software vs Application Software
System software is the layer between the user/hardware and applications.

- System software: operating systems, assemblers, compilers, loaders, linkers, device drivers, text editors, debuggers - it manages hardware and provides a platform.
- Application software: user-oriented programs (text processors, spreadsheets, browsers, games) that perform specific tasks.
- Distinguishing features: system software is hardware-dependent, often runs with low-level access, and is written for efficiency and generality; application software is task-specific and hardware-independent in intent.
- Examples of system software categories: language translators, operating system, data management, and service programs.

**Exam tip:** State briefly that system software is "any program that supports the operation and use of the computer system" - keep the answer general without inventing subject-specific rules.

## Pass 1 Assembler Design
Pass 1 scans the source and builds the symbol table, assigning addresses.

- Maintains a location counter (LC), initially 0 for the segment.
- Processes pseudo-instructions (`START`, `END`, `EQU`, `DS`, `DC`, `USING`): `START 1000` sets LC, `EQU` assigns values to symbols, `DS` reserves storage.
- For each label, enters (symbol, address) into the symbol table; detects duplicates.
- For each instruction, determines its size (e.g. 3 bytes for a typical machine instruction) and advances LC.
- Produces an intermediate file with the address, opcode and operand info for Pass 2.
- Also builds a literal table and pools literals at `LTORG`.

**Exam tip:** State clearly that Pass 1 does not generate object code - it assigns addresses and builds tables. That is the key differentiator from Pass 2.

## Pass 2 Assembler Design
Pass 2 translates each instruction into machine code using tables from Pass 1.

- Reads the intermediate file line by line.
- Looks up opcode in the mnemonic table; looks up operands in the symbol table for addresses.
- Resolves literals from the literal table at appropriate points.
- Generates assembled instructions with address fields, then writes object records: Header (H), Text (T), End (E), and Modification (M) records for external references.
- Handles forward references because Pass 1 already collected all symbols.
- Errors reported here include undefined symbols and invalid opcodes.

**Exam tip:** Remember the H/T/E/M record format of a typical object module - a popular "explain" question.

## One-Pass Assemblers
A one-pass assembler generates code and addresses in a single scan.

- Forward references are a problem: a symbol used before its definition has no address yet.
- Solution: keep a table of forward references; patch instructions (or maintain a table of pending symbols with the locations needing them) once the symbol is defined.
- For load-and-go assemblers, object code is placed directly in memory and patched as symbols become known.
- Advantages: faster, no intermediate file, suits small machines. Disadvantages: complex patching, harder for multiple segments.

**Exam tip:** Explain the forward-reference concern and how the one-pass assembler delays filling the address field until the symbol appears.

## Multi-Pass Assemblers
A multi-pass assembler makes several scans over the source.

- Used when symbols are defined in terms of others that appear later, or with `EQU` involving forward references.
- Each pass refines the symbol table until all values stabilize.
- Advantage: handles complex symbol dependencies. Disadvantage: slower - more source scans.
- Contrast: two-pass is the standard compromise; one-pass removes the intermediate file but complicates forward references.

**Exam tip:** A three-line comparison table - one-pass vs two-pass vs multi-pass - covers this topic well.

## Quick self-check
1. Which pass builds the symbol table? - Pass 1.
2. What is the location counter used for? - Tracking the address of the next instruction/data item during assembly.
3. Why do one-pass assemblers need forward-reference handling? - A symbol can be used before it is defined, so its address is unknown at first use.
