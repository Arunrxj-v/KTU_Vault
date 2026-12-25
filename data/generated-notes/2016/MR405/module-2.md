# Embedded Systems (MR405) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module looks at the general-purpose processor at the heart of most embedded systems: its architecture, datapath, control unit and memory, then performance features (pipelining, superscalar, VLIW), DSP and ASIP alternatives, and finally how to select a microcontroller or processor for an application.

## Basic architecture of general-purpose processors
- Programmer's view: instruction set architecture (ISA), registers and memory model.
- Implementation: **datapath** + **control unit** + **memory**, executing the fetch-decode-execute cycle.
- **Von Neumann** architecture shares one memory for code and data; **Harvard** architecture uses separate instruction and data memories (common in DSPs and microcontrollers such as PIC), allowing simultaneous fetch of instruction and operand.

## Datapath and control unit
- **Datapath:** ALU, register file, program counter, instruction register, buses and multiplexers - it performs the operations.
- **Control unit:** generates the control signals; implemented as a hardwired FSM or a microprogrammed sequencer.
- **RISC vs CISC:** RISC uses simple fixed-length instructions, load-store architecture and many registers (good for pipelining); CISC uses complex variable-length instructions that do more per instruction.

## Memory
- Memory hierarchy: registers -> cache -> main memory -> secondary storage, exploiting locality of reference.
- Cache maps: direct-mapped, set-associative, fully associative; performance is described by hit ratio and miss penalty.
- Embedded systems may use scratchpad memory or tightly coupled memory instead of cache for determinism.

## Pipelining
- Instruction execution is split into stages (fetch, decode, execute, memory write-back), so ideally one instruction completes per cycle.
- Ideal speedup ≈ number of stages, but hazards limit it:
  - **Structural hazards** - resource conflicts.
  - **Data hazards** - a later instruction needs an earlier result; solved with forwarding or stalls.
  - **Control hazards** - branches; solved by prediction, delay slots or flushing.
- Performance: CPI (cycles per instruction) and execution time = instruction count × CPI × clock period.

**Exam tip:** Sketch a 5-stage pipeline and show a data hazard with and without forwarding.

## Superscalar and VLIW architectures
- **Superscalar:** hardware issues several instructions per cycle dynamically, using dependency checking and out-of-order execution; instruction-level parallelism is discovered at run time.
- **VLIW (very long instruction word):** the compiler packs several independent operations into one wide instruction; simple hardware, static scheduling, but compiler-dependent and less compatible across generations.
- **DSP:** specialised processor for signal processing - hardware multiply-accumulate (MAC), Harvard memory, circular addressing, saturation arithmetic, single-cycle MACs.
- **ASIP (application-specific instruction set processor):** a processor with an instruction set tailored to one application domain - adding custom instructions or hardware accelerators while keeping programmability.

## Selecting a microcontroller / general purpose processor
Selection criteria:
- Application performance (MIPS, MAC throughput, clock speed).
- On-chip peripherals (ADC, timers, PWM, UART/SPI/I2C, CAN).
- Memory (flash, RAM), power consumption, package and pin count.
- Cost, availability, development tools and library support.
- Real-time capability, interrupt latency and reliability features (watchdog, brown-out).

## Quick self-check
1. Von Neumann vs Harvard architecture? - Von Neumann shares one memory for code and data; Harvard has separate instruction and data memories.
2. Name the three pipeline hazards. - Structural, data and control hazards.
3. Superscalar vs VLIW in one line? - Superscalar schedules parallelism in hardware at run time; VLIW relies on the compiler's static schedule.
