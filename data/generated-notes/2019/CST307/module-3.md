# Microprocessors And Microcontrollers (CST307) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module examines the stack, interrupt handling and memory interfacing in the 8086 system. It covers the 8259 programmable interrupt controller and shows how stack-based programs and interrupt service routines are written.

## Stack Structure of 8086

The stack is a LIFO area in memory managed by SS and SP.

- PUSH decrements SP by 2 and stores a word; POP loads a word and increments SP by 2.
- The stack grows downward in memory (towards lower addresses).
- Calls store the return IP (and CS for far calls); interrupts push flags, CS and IP.
- Word operations should keep SP even; misaligned stack access costs extra bus cycles.

Tiny example: SP = 0100H; PUSH AX stores AX at SS:00FEH and sets SP = 00FEH.

## Interrupts: Types and Interrupt Service Routine

An interrupt suspends the current program and transfers control to a service routine.

- **Hardware (external):** NMI (non-maskable, vector 2) and INTR (maskable, vectored through the 8259).
- **Software:** INT n instructions (e.g. INT 21H DOS services).
- **Exceptions:** divide error (0), single step (1), breakpoint (3), overflow (4).

An **Interrupt Service Routine (ISR)** ends with IRET, which restores IP, CS and flags. The interrupt vector table occupies the first 1 KB, holding four-byte CS:IP pointers for 256 vectors.

## Handling Interrupts in 8086

Sequence on INTR (IF = 1):

1. Complete the current instruction.
2. Read the interrupt type from the 8259 during the interrupt acknowledge cycle.
3. Push FLAGS, clear IF and TF, push CS, push IP.
4. Load CS:IP from the vector table entry (vector × 4).
5. Execute the ISR, ending with IRET.

**Exam tip:** list the push order (flags, CS, IP) and the role of IF and TF.

## Interrupt Programming

- Install a handler by writing its offset and segment into the vector table (or use INT 21H function 25H).
- Save and restore any registers the handler modifies.
- Use STI cautiously inside the handler, and end with IRET.
- A resident (TSR) program stays in memory after termination.

## Programmable Interrupt Controller 8259

The 8259 manages up to eight interrupt requests (IR0–IR7), cascadable to 64 lines.

- **Architecture:** IRR (request), ISR (in-service), IMR (mask) registers, priority resolver, control logic.
- Programmed with initialisation command words (ICW1–ICW4) and operation command words (OCW1–OCW3).
- Modes include fully nested, rotating priority, and auto end-of-interrupt.
- Vector base is set by ICW2; IR0 gets the base vector, IR1 base + 1, and so on.

**Exam tip:** the control words only need to be mentioned, not memorised; know the pin functions and the IRR/ISR/IMR roles.

## Interfacing Memory with 8086

The 8086 has a 20-bit address bus and 16-bit data bus, so memory is organised as two banks.

- **Even bank:** D0–D7, selected by A0 = 0 (and BHE = 1).
- **Odd bank:** D8–D15, selected by BHE = 0.
- A0 and BHE together select byte, word or both banks.
- Address lines A1–A19 plus chip-select decoding from the remaining lines; ALE demultiplexes the address/data bus.
- Timing: address and ALE in T1, data in T2–T4, wait states inserted via READY for slow memory.

Tiny example: to read a word at an even address, A0 = 0 and BHE = 0, so both banks are enabled.

## Quick self-check

1. Which vectors belong to NMI and INTR-driven hardware interrupts? NMI is vector 2; INTR gets its type from the 8259.
2. What does IRET restore? IP, CS and FLAGS.
3. Why are A0 and BHE used together in 8086 memory interfacing? To select the even/odd bank for byte or word transfers.
