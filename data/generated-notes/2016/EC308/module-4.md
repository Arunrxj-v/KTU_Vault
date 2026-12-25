# EMBEDDED SYSTEMS (EC308) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module follows an embedded product from an idea to a verified release. It compares the waterfall and spiral process models, then walks through requirements analysis, architecture design, processor and tool selection, coding and optimization, and finally testing, debugging, verification and validation.

## Overview of the Embedded System Development Process
The process moves through: requirements → specification → architecture → component selection → implementation → integration → testing → release and maintenance. Because embedded products mix hardware and software, the process is iterative and involves co-design.

**Waterfall model**
- Sequential phases, each completed before the next: requirements, design, implementation, testing, maintenance.
- Simple to plan and document, but defects found late are very expensive, and it assumes stable requirements.
- A good fit for well-understood, safety-critical, documentation-heavy projects.

**Spiral model**
- Iterative; each loop is: determine objectives → risk analysis → engineering → evaluation.
- Risk-driven: prototypes are built early to retire the riskiest parts (new hardware, tricky real-time behaviour).
- Better for novel or high-risk products, but harder to manage and it demands risk expertise.

**Exam tip:** The classic answer: waterfall is sequential and change-averse; spiral is iterative and risk-driven.

## Requirements Analysis
- **Functional requirements:** what the system must do (control the motor at X rpm, display the reading).
- **Non-functional requirements:** timing, power, cost, reliability, size, safety and regulatory constraints.
- Requirements should be measurable, traceable and agreed with the customer; ambiguity here is a leading cause of project failure.

## System Architecture Design
Partition the system into hardware and software (hardware/software co-design): which functions go into hardware (fast, parallel, inflexible) and which into software (flexible, slower). Define block diagrams, interfaces, data flow and the task structure for later.

## Selection of Processor
Considerations: required MIPS, memory, on-chip peripherals (ADC, PWM, UART, CAN), power consumption, package size, temperature range, cost, availability and lifecycle, toolchain quality and existing code base.

## Development Platform and Tools Selection
- Evaluation board or reference design, plus a JTAG/SWD debugger
- Compiler, assembler, linker, IDE
- RTOS or bare-metal framework
- Simulator/emulator, logic analyzer, oscilloscope, in-circuit debugger
- Version control and automated build/test

## Coding Issues and Code Optimization Basics
Coding issues:
- Use fixed-width types (uint8_t) and avoid dynamic allocation in small systems.
- Use volatile for memory-mapped registers; beware of non-reentrant functions.
- Estimate stack size; watch endianness, alignment and I/O timing.

Optimization trade-offs:
- Algorithm choice gives the largest gain; then compiler flags (-O2/-Os); then manual tuning.
- Speed vs size vs power: unrolling and caching improve speed but grow code.
- Profile before optimizing; measure with timers or counters.

**Exam tip:** State clearly that optimization is a trade-off and should follow measurement.

## Basics of Testing and Debugging
- **Unit testing:** test each module, often host-based with mocks.
- **Integration testing:** test the modules together.
- **Debugging tools:** breakpoints and watchpoints (JTAG), printf instrumentation, logic analyzers, oscilloscopes, boundary scan, memory-fill-pattern checks.
- Common bugs: race conditions, stack overflow, interrupt latency, uninitialized variables, buffer overruns.

## Introduction to Verification and Validation
- **Verification:** "Are we building the product right?" - checking conformance to the specification (reviews, formal checks, unit tests).
- **Validation:** "Are we building the right product?" - checking that the product satisfies the user's actual needs (system tests, field trials).
- Techniques: static analysis, model checking, hardware-in-the-loop testing, code coverage metrics.

**Exam tip:** Mnemonic: verification is against the *specification*, validation against the *customer needs*.

## Quick self-check
1. *Which model suits a project with many unknowns?* - The spiral model, because each iteration begins with risk analysis and prototyping.
2. *Distinguish verification and validation.* - Verification checks conformance to the specification; validation checks that the product meets the user's real needs.
3. *Why avoid dynamic memory allocation in small embedded systems?* - Heap fragmentation and unpredictable timing can cause failures; static allocation is safer.
