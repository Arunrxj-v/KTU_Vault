# Microcontrollers (ECT282) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces microcontroller architecture in general and then the 8051 in detail: its features, internal block diagram, program status word, accumulator and program counter, memory organisation (RAM/ROM, register banks, stack), special function registers, I/O ports, and interrupts.

## General microcontroller architecture
A microcontroller integrates a CPU, memory (ROM/Flash for program, RAM for data), and peripherals (timers, serial ports, I/O, ADC, interrupt controller) on one chip.

- Address bus: carries the address of the location being accessed. It is unidirectional and n bits wide, giving 2^n locations.
- Data bus: carries data between CPU and memory/peripherals. It is bidirectional and determines the word size.
- Control bus: carries read/write, clock, and interrupt signals.

**Exam tip:** Bus width determines the maximum directly addressable memory: 16 address lines give 64 KB.

## The 8051 microcontroller
Features: 8-bit CPU, 4 KB on-chip ROM, 128 bytes RAM, 32 I/O lines (four 8-bit ports), two 16-bit timers/counters, a full-duplex serial port, six interrupt sources, and a 12 MHz typical crystal (1 μs machine cycle with 12 oscillator periods per cycle).

Block diagram elements: ALU, accumulator, PSW, program counter (PC), instruction register/decoder, RAM, ROM, SFRs, timers, serial port, ports 0–3, interrupt logic.

## Registers
- **Accumulator (A):** primary 8-bit operand register for arithmetic and logic results.
- **PSW:** flags CY (carry), AC (auxiliary carry), F0, RS1:RS0 (register bank select), OV (overflow), P (parity). Bit 7 is CY and bit 0 is P.
- **PC:** 16-bit register holding the address of the next instruction.
- **SP:** 8-bit stack pointer, initialised to 07H after reset (stack starts at 08H).

**Exam tip:** The stack in the 8051 grows upward and lives in internal RAM; PUSH and POP use indirect addressing through SP.

## Memory organisation
The 8051 has separate program memory (ROM/Flash, up to 64 KB) and data memory spaces.

- Internal RAM (128 bytes): 00H–1FH four register banks (R0–R7 each), 20H–2FH bit-addressable area, 30H–7FH general-purpose RAM/stack.
- SFR space: 80H–FFH, only directly addressable; bit-addressable SFRs are those ending in 0 or 8.
- External data memory: up to 64 KB accessed by MOVX via DPTR or R0/R1.

Register banks are selected by RS1:RS0 in the PSW. On reset, bank 0 is active.

## I/O ports and interrupts
Ports 0–3 are quasi-bidirectional. Port 0 has no internal pull-ups (needs external ones) and provides both address and data lines for external memory; port 2 supplies the high address byte; port 3 carries alternate functions (interrupts, timers, serial).

Interrupt sources: two external (INT0, INT1), two timers (TF0, TF1), and serial (RI/TI). Controlled by IE (enable) and IP (priority) SFRs; upon interrupt the PC is pushed to the stack and vector addresses (0003H, 000BH, 0013H, 001BH, 0023H) are used.

## Quick self-check
1. What is the size of internal RAM in the 8051? 128 bytes.
2. Which PSW bits select the register bank? RS1 and RS0.
3. Where does the stack start after reset? SP = 07H, so the first pushed byte goes to 08H.
