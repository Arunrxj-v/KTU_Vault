# System Software (CS303) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module moves from assembling to executing programs: loaders bring object code into memory and start it, linkers resolve references between modules, and editors and debuggers support development. It covers the absolute loader, relocating loaders (direct linking / BSS), dynamic linking and loading, and the role of editors and debuggers.

## Absolute Loader
The simplest loader: it places object code at fixed, predetermined addresses.

- Reads the object program (H/T/E records) and stores text records at the address given in each record - no address adjustment.
- The program must be assembled for exactly the memory area where it will run.
- Advantages: very simple and fast. Disadvantages: programmer must manage memory addresses, no sharing, cannot relocate.
- Typical object format: H (header), T (text), E (end, with entry address).

**Exam tip:** Explain why absolute loading is unsuitable for multiprogramming - the address is fixed and cannot be moved.

## Relocating Loader (BSS/Direct Linking)
A relocating loader adjusts addresses so a program can load anywhere.

- Object records carry relocation info (M records or relocation bits) telling which address fields must be modified.
- Relocation factor = actual load address - assembly origin; each relocatable address is adjusted by this factor.
- BSS loader (Bootstrap/Binary Storage System - the classic IBM scheme): the object module is divided into control sections; external symbols are linked directly at load time. The loader searches libraries and resolves external references, performing relocation and linking in one step.
- Direct linking: references are bound to symbols in other modules during loading.

**Exam tip:** Describe the BSS loader's role in multiprogramming - it allows programs to be loaded into available memory rather than fixed addresses.

## Dynamic Linking & Loading
Linking and loading deferred until run time or first use.

- Static linking copies library code into the executable at link time - large binaries, but self-contained.
- Dynamic linking keeps shared library references; the library is mapped at run time (e.g. shared objects/DLLs), saving disk and memory because one copy serves many processes.
- Dynamic loading loads a routine only when it is first called (e.g. via `dlopen`), useful for optional features and plugins.
- Advantages: smaller executables, shared memory copies, easy library updates. Disadvantages: run-time overhead, dependency on library versions ("DLL hell").

**Exam tip:** Distinguish static vs dynamic linking with a simple diagram: link-time binding vs load-time/run-time binding.

## Editor & Debuggers
Tools for writing and correcting programs.

- Editor: creates and modifies source text; features include syntax highlighting, search/replace, and line handling. Batch editors process commands; interactive editors work on a display.
- Debugger: controls and inspects a running program - set breakpoints, single-step, inspect variables, stack traces, watch expressions.
- Typical debugger workflow: compile with symbols, run under debugger, break, inspect, fix, repeat.
- Related tools: profilers, tracers, dump analyzers.

**Exam tip:** Mention concrete debugger capabilities (breakpoints, stepping, variable inspection) rather than a vague "finds errors" answer.

## Quick self-check
1. What is the relocation factor? - The difference between the actual load address and the assembly-time origin address.
2. Advantage of dynamic linking over static linking? - Shared library code is loaded once and reused, giving smaller executables and easier updates.
3. What is a breakpoint in a debugger? - A location where execution pauses so the programmer can inspect state.
