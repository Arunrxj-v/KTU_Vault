# System Software (CST305) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the loader: its basic functions, the absolute loader, the bootstrap loader, machine-dependent features (relocation and program linking with the two-pass linking loader's algorithm and data structures), machine-independent features (automatic library search and loader options), and loader design options.

## Basic Loader Functions
A loader brings an object program into memory and starts it. Two functions combine here:
1. **Loading** - reading object code into memory at the right addresses.
2. **Relocation** - adjusting addresses if the program is not loaded at its assembled address.
3. **Linking** - resolving external references between object modules.

A **bootstrap loader** is a tiny program in ROM that reads a larger loader or the OS from a device (e.g. disk) into memory at start-up.

## Design of an Absolute Loader
The simplest loader: it assumes the object program is always loaded at the assembled address, so it performs no relocation or linking. It reads each text record, stores the bytes at the given address, and jumps to the entry point from the end record. It is small and fast but inflexible - a program cannot share memory with another or be placed anywhere else.

## Simple Bootstrap Loader
Stored in ROM, it reads a fixed-format record from a device into memory, one block at a time, then transfers control to the loaded program. It is essentially an absolute loader with a device-level input loop; its job is to load the real loader/OS.

## Machine-Dependent Loader Features: Relocation
When a program is not at its assembled address, all relative addresses must be adjusted. The loader adds the load address to each address field marked by an **M (modification) record**. In a **linking loader**, each control section has its own relocation base, and adjustment = actual address − assembled address for that section.

## Program Linking
External references (EXTREF) must be matched with definitions (EXTDEF) in other sections. The loader builds a table of external symbols, assigns each section a load address, and fills in each reference with the definition's final address. This is why a linker and loader are often merged into a single **linking loader**.

## Two-Pass Linking Loader: Algorithm
**Pass 1:**
1. Assign load addresses to all sections: ESTAB (external symbol table) holds each section name with its address and length; place sections one after another.
2. Build a load map.

**Pass 2:**
1. For each text record, move the object code to its address (load address + record offset).
2. For each M record, add the address of the referenced section (from ESTAB), possibly plus a signed constant.
3. Resolve external references by looking up ESTAB.
4. Transfer control to the entry point from the end record.

**Data structures:** ESTAB (external symbol table - name, address, length, flags), a section/load map, text and modification record buffers, and a chain/queue of references to be fixed after all sections are placed.

**Exam tip:** write the ESTAB contents for a 2-3 section program - a standard long question.

## Machine-Independent Loader Features
- **Automatic library search:** unresolved external symbols cause the loader to pull matching object modules from a library (e.g. the standard library), repeat until no more references remain.
- **Loader options:** user-specified control - e.g. choose a library, override entry point, exclude a section, set load address.
- **Loader control statements:** commands embedded with the object program (INCLUDE, LIBRARY, EXCLUDE, ENTRY...).

## Loader Design Options
- **Linking loader** (load-time): resolves everything when loading; flexible, more memory for symbol tables.
- **Linkage editor** (link-time): produces a single linked executable; the loader afterwards is simple (often absolute).
- **Dynamic linking:** external references resolved at run time, saving space and enabling shared libraries.
- **Relocating loader:** supports a single relocation base adjustment, without full external linking.
- **Overlay loading:** segments loaded on demand for large programs.

## Quick self-check
1. **Why can an absolute loader not relocate a program?** It ignores modification records and stores at fixed addresses.
2. **What does ESTAB hold?** Each external symbol/section: name, load address, length, and flags.
3. **What is automatic library search?** The loader pulls library modules to satisfy unresolved external references.
