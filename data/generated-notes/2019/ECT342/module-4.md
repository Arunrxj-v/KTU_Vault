# EMBEDDED SYSTEMS (ECT342) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Building an embedded product is a hardware-software co-design exercise. This module presents the overall development process with its two classic models, the waterfall and the spiral, then discusses each phase: requirements, architecture, processor choice, platform and tools, coding and optimization, and testing/debugging. It closes with the formal vocabulary of verification and validation.

## Overview of the Embedded System Development Process
Phases:

1. Requirements capture and analysis
2. Specification and architecture design (hardware/software partitioning)
3. Component selection
4. Implementation (hardware design, coding)
5. Integration
6. Testing, verification and validation
7. Production, deployment and maintenance

Key properties: concurrent hardware and software tracks, prototypes, and late-discovered hardware problems that are very expensive to fix.

## Waterfall Model
- Linear and sequential: each phase is approved before the next begins.
- Strengths: simple, document-driven, easy to track and audit - a good fit for safety-critical work with stable requirements.
- Weaknesses: change is expensive, the customer sees the product only at the end, and errors are found late.
- In embedded work, long-lead hardware items often force a partially overlapping variant ("waterfall with overlaps").

## Spiral Model
- Iterative and risk-oriented. Each loop: objectives → risk analysis → develop/prototype → plan the next loop.
- Early prototypes retire the biggest risks (a new sensor, timing feasibility, the power budget).
- Strengths: handles uncertainty and evolving requirements. Weaknesses: needs risk-management expertise and can be costly for small projects.

**Exam tip:** Contrast the two on "sequential vs iterative" and "change tolerance vs documentation".

## Requirements Analysis
Functional requirements (what it does) and non-functional requirements (how well): timing/deadlines, memory, power, cost, temperature, EMI, mechanical size, safety standards and usability. Good requirements are measurable, traceable and testable - each should map to a later test case.

## System Architecture Design
Partition functions between hardware and software:

- Hardware is fast, parallel and power-hungry but inflexible; software is flexible, cheap and slower.
- Produce the block diagram: processor, memories, interfaces, power, sensors and actuators.
- Define interfaces and timing budgets, and identify tasks and data flows for the software design.

## Selection of Processor
Criteria: performance headroom (MIPS/DMIPS), memory, on-chip peripherals, power per MHz, voltage, package, temperature grade, cost at volume, support, toolchain quality, longevity and ecosystem/code reuse.

## Development Platform and Tools Selection
- Reference or evaluation board, emulator or simulator
- Cross-compiler, linker, librarian, IDE
- RTOS and middleware, BSP and drivers
- Debug probe (JTAG/SWD), logic analyzer, oscilloscope, protocol analyzer
- Continuous integration, static analysis, unit-test framework, version control

## Coding Issues and Code Optimization Basics
Coding issues:

- Fixed-width portable types; avoid dynamic allocation in constrained systems.
- volatile for hardware registers; interrupt-safe shared data.
- Deterministic code over clever code; MISRA-C or similar guidelines for safety.
- Reentrancy, stack depth, endianness, alignment and I/O timing.

Optimization:

- First optimize the algorithm (largest gain), then the data structures, then compiler flags (-O2, -Os, -flto), then hand tuning.
- The space-time-power trade-off: table lookup vs computation, inlining vs code size.
- Profile first - use cycle counters, GPIO toggles with an oscilloscope, or a profiler.

## Basics of Testing and Debugging
Test levels: unit → integration → system → acceptance → field.
Debug instruments: breakpoints, watchpoints, trace, printf/semihosting, memory dumps, logic analyzer, in-circuit emulator.
Common failure modes: stack overflow, race conditions, interrupt latency, uninitialized variables, buffer overruns, watchdog resets.
Techniques: white-box vs black-box, boundary values, fault injection, long-duration soak testing.

## Introduction to Verification and Validation
- **Verification:** "Did we build the product right?" - conformance to the specification (reviews, static analysis, unit tests, formal methods).
- **Validation:** "Did we build the right product?" - fulfilment of the customer's needs (system test, field trials, acceptance).
- Measurements: requirements coverage, code coverage, defect density, traceability matrix.

**Exam tip:** Give one concrete example of each: verification - a unit test checking the ADC conversion against the spec; validation - demonstrating the device to the customer and confirming the workflow matches their needs.

## Quick self-check
1. *Which model fits rapidly changing requirements?* - The spiral model, thanks to its iterative, risk-driven loops.
2. *What is a non-functional requirement?* - A quality constraint such as power consumption, response time or cost.
3. *Why profile before optimizing?* - Intuition is often wrong; measurement shows where time is really spent.
