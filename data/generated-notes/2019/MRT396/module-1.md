# Advanced Computer Concept For Automation (MRT396) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module reviews computer architecture and organization as the hardware foundation of automation controllers. It covers the CPU, memory hierarchy, input/output, buses, and the performance ideas (pipelining, parallelism) that shape industrial computing platforms.

## CPU organization
The central processing unit executes instructions in the fetch-decode-execute cycle.
- **ALU:** performs arithmetic and logical operations.
- **Control unit:** decodes instructions and sequences the datapath.
- **Registers:** program counter, instruction register, accumulator, general-purpose registers.
- **Cache:** small fast memory close to the core.

Key points:
- Instruction set architecture (ISA) defines the programmer-visible interface; microarchitecture defines its implementation.
- RISC uses simple fixed-length instructions and many registers; CISC uses richer variable-length instructions.
- Clock frequency alone does not determine performance: instructions per cycle and memory access matter too.

**Exam tip:** write the CPU performance equation: time = instruction count x CPI x clock period.

## Memory hierarchy
From fastest and smallest to slowest and largest: registers, L1/L2/L3 cache, main memory (DRAM), solid-state storage, magnetic/optical storage.

Key points:
- Locality of reference (temporal and spatial) makes caches effective.
- Cache hit rate and miss penalty determine average access time.
- Industrial controllers often use SRAM/DRAM with ECC for reliability.

Average access time = hit time + miss rate x miss penalty.

## Input/output and buses
I/O connects the CPU to sensors, drives, displays and networks.
- **Programmed I/O:** CPU polls the device.
- **Interrupt-driven I/O:** device signals the CPU when ready.
- **DMA:** a controller transfers data to memory without CPU involvement.

Buses carry address, data and control signals; modern systems use point-to-point links (PCIe) instead of shared buses.

Key points:
- Interrupts improve CPU utilization; DMA improves throughput for bulk transfers.
- Industrial I/O modules often sit on fieldbuses rather than on the CPU bus.

**Exam tip:** compare polling, interrupts and DMA in a table of CPU involvement versus latency.

## Parallelism and performance
- **Pipelining:** overlapping instruction stages.
- **Superscalar:** issuing several instructions per cycle.
- **Multicore:** several cores on one die, requiring synchronization and cache coherence.
- **SIMD:** one instruction over many data elements.

Key points:
- Hazards (data, control, structural) limit pipeline gains.
- Parallel speedup is bounded by Amdahl's law: speedup = 1 / ((1-p) + p/N).
- Real-time automation often prefers deterministic latency over peak throughput.

## Embedded and industrial computers
Programmable logic controllers and industrial PCs use ruggedized CPUs, watchdog timers, non-volatile storage and real-time operating systems. Reliability features include ECC memory, brown-out detection and redundant power supplies.

Key points:
- A watchdog resets the controller if software hangs.
- Real-time deadlines are more important than average speed in control applications.

## Quick self-check
1. What does DMA do? Answer: transfers data between devices and memory without continuous CPU involvement.
2. State Amdahl's law. Answer: speedup = 1/((1-p) + p/N) for a fraction p parallelized over N processors.
3. Why do caches work? Answer: programs exhibit temporal and spatial locality.
