# System Software (CST305) - Module 5

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the remaining system software tools: the macro preprocessor (definition, expansion, one-pass algorithm, data structures and design options), device drivers (anatomy, character vs block, general design), text editors (editing model, user interface, structure), and debuggers (capabilities, their place in the system, and induction, deduction and backtracking methods).

## Macro Preprocessor
A **macro** is a named sequence of source statements that can be invoked with arguments. The preprocessor expands each invocation into the corresponding statements before assembly/compilation.

**Definition:** `MACRO` begins the definition, the macro name and parameters follow, and `MEND` ends it:

```
MACRO
SAVE   REG
       STX  REG, ...
MEND
```

**Expansion:** when `SAVE A` appears, the body is copied with `REG` replaced by `A`, and labels inside the macro get unique suffixes to avoid clashes.

## One-Pass Macro Processor: Algorithm and Data Structures
- **DEFTAB** (definition table): the macro body statements.
- **NAMTAB** (name table): macro names and parameter names, with pointers into DEFTAB.
- **ARGTAB**: argument values for the current invocation.
- **Level counter:** tracks nested macro calls (a macro invoking another macro).

Algorithm: scan a line. If it is `MACRO`, read until `MEND`, store the definition in DEFTAB/NAMTAB. If it is a known macro name, look it up and expand: push the invocation level, copy each body line substituting parameters from ARGTAB, and process nested invocations recursively. Otherwise, copy the line to output. It is "one pass" because expansion happens as the source is scanned once, using the tables built earlier.

**Exam tip:** the DEFTAB/NAMTAB/ARGTAB structure and the level counter are frequent short-answer targets.

## Machine-Independent Macro Processor Features
- **Concatenation of macro parameters** with other text (e.g. `LDA X&ID`).
- **Generation of unique labels** (`$LABEL` with a counter) to prevent duplicate labels from repeated expansion.
- **Conditional macro expansion** (e.g. `AIF`, `AGO`, `ANOP` in the SIC macro language) allowing macros to decide what to emit.
- **Macro calls within arguments** and nested macros.
- Keyword parameters and defaults.

## Macro Processor Design Options
- **Simple one-pass** (as above).
- **Multi-pass / pre-processor stored on disk** for large sources.
- **Macros inside macros** (nested definitions).
- **Combination with the assembler** (a macro-processor front end feeding the assembler) vs. a standalone preprocessor.

## Device Drivers
**Anatomy of a device driver:** initialization (probe the device, register with the OS), an interface of entry points (open, read, write, ioctl, close), interrupt handling (bottom half/interrupt service routine), and buffer/DMA management. It translates OS requests into device register operations.

- **Character device drivers:** byte streams - serial ports, keyboards - typically with read/write entry points.
- **Block device drivers:** fixed-size blocks with random access - disks - using a request queue and block I/O.
- **General design:** a split between the driver (hardware-specific) and the OS (device-independent): file system above, interrupt latency below. Kernel modules register a `file_operations` structure in Linux, mapping open/read/write to driver functions.

## Text Editors
**Overview of editing:** create, modify, search, replace and save text.
**User interface:** command-line (vi/ed), menu-driven, windowed/GUI; cursor movement, selection, undo.
**Editor structure:** a command processor/interpreter drives an editing session over an internal buffer or file; the view (display) is separate from the document model; commands operate on the buffer and the display is refreshed. Data structures include gap buffers, linked lines or piece tables for efficient edits.

## Debuggers
**Functions and capabilities:** set breakpoints, single-step, inspect/modify variables and registers, call stacks, watchpoints, and trace execution.
**Relationship with other parts of the system:** a debugger needs compiler-generated symbol tables and line information, OS support (ptrace/system calls), and interacts with the loader's address maps.
**Debugging methods:**
- **By induction:** from observed failures infer the general cause - collect data, form a hypothesis, test it.
- **By deduction:** from known facts about the code reason to the likely faulty statement - eliminate impossible causes.
- **By backtracking:** run backwards from the symptom to the point where things were last correct (breakpoints at intermediate stages, binary narrowing of the fault region).

**Exam tip:** be able to name a concrete situation for each debugging method.

## Quick self-check
1. **What are DEFTAB, NAMTAB and ARGTAB?** Macro body table, macro name/parameter table, and current argument table.
2. **Why are unique labels generated during macro expansion?** Otherwise repeated expansion would duplicate labels and cause assembler errors.
3. **Distinguish induction and backtracking debugging.** Induction generalizes from observations to a cause; backtracking narrows from the symptom backward to the last correct state.
