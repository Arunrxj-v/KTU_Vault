# System Software (CS303) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
The last module looks at the operating-system side of system software: device drivers that talk to hardware, interrupt handlers that respond to asynchronous events, and the user interface and shells that mediate between humans and the machine. These components shape how programs interact with devices, with each other, and with users.

## Device Drivers
A device driver is software that controls a specific hardware device.

- Encapsulates device-specific details behind a standard interface (open, read, write, ioctl, close), so applications need not know the hardware.
- Runs partly in kernel mode with privileged access: it programs I/O ports, handles DMA, and responds to device interrupts.
- Types: character devices (byte streams - keyboard, serial), block devices (disks with caching), network interfaces.
- Layered architecture: application → system call interface → driver → device controller → hardware.
- Must handle errors, timeouts and concurrent access safely.

**Exam tip:** Explain the kernel-mode/user-mode split and the standard file-operation interface - that is what makes drivers "system software".

## Interrupt Handlers
Interrupts signal the CPU that an event needs attention.

- Interrupt: asynchronous event (I/O completion, timer, fault) that suspends the current instruction stream.
- The CPU saves state (PC, registers), consults the interrupt vector table to find the handler, runs it, and returns (`RETI`).
- Handler duties: identify the source, service the device quickly, acknowledge it, and defer long work to lower-priority routines.
- Maskable vs non-maskable interrupts; priority levels; nested interrupts.
- Interrupts enable efficient I/O - the CPU is not busy-waited while the device works.

**Exam tip:** Draw the interrupt cycle: save state → vector lookup → handler → restore/return. Mention why handlers must be fast.

## User Interface & Shells
The shell is the program that reads, interprets and executes user commands.

- Command-line shell: parses a command line, expands variables/globs, forks a child process, execs the command, waits, and repeats.
- Built-in commands (`cd`, `exit`) run inside the shell; external commands are separate programs.
- Features: pipes (`|`), redirection (`>`, `<`), background jobs (`&`), environment variables, scripts.
- GUI shells (windows, icons, menus) provide a graphical alternative; the shell concept applies to both.
- The shell is a user-level program, yet it is central system software because it mediates access to the OS services.

**Exam hint:** Outline the shell's command loop (read → parse → execute → wait) - a compact, complete answer.

## Quick self-check
1. Why do applications use a standard driver interface? - So the same calls work regardless of the underlying hardware implementation.
2. What does the interrupt vector table contain? - Addresses of the handler routines for each interrupt type.
3. What is a shell built-in command? - A command executed by the shell process itself (e.g. `cd`) rather than an external program.
