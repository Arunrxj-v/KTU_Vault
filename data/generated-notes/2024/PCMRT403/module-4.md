# Computer Architecture and Microcontroller (PCMRT403) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
The final module moves to advanced processor organisation: the ARM architecture and programmer's model, the system software chain, the memory hierarchy including cache and virtual memory, and input/output organisation. These ideas explain why a modern microcontroller feels far faster than its clock suggests.

## ARM architecture
ARM is a family of RISC processors, licensed as cores and widely used in microcontrollers and phones. The instruction set is load-store, fixed-length (originally 32-bit), with many general-purpose registers, conditionally executed instructions and pipelining. ARM7TDMI is a classic 3-stage pipeline core (fetch, decode, execute) with Thumb (16-bit) instruction support, a Debug interface and a hardware multiplier.

**ARM7 programmer's model:**
- **r0-r12** - general-purpose registers.
- **r13 (SP)** - stack pointer; **r14 (LR)** - link register holding the return address; **r15 (PC)** - program counter.
- **CPSR** - current program status register: condition flags N, Z, C, V, interrupt masks, Thumb bit and the processor mode bits.
- **SPSR** - saved CPSR when an exception occurs.
- Modes include User, Supervisor, IRQ, FIQ, Abort and Undefined, each (except User) with a banked SP and LR.

Instructions such as LDR/STR move data between memory and registers; data processing (ADD, SUB, AND, CMP) works register-to-register.

## System software
- **Assembler** - translates assembly mnemonics into machine code (one instruction at a time, resolving labels).
- **Interpreter** - executes a program line by line without producing an executable.
- **Compiler** - translates a high-level language into machine code, applying optimisation.
- **Linker** - combines object files and libraries, resolving symbols and relocating addresses into an executable.
- **Loader** - places the executable into memory and starts it.
- **Debugger** - sets breakpoints, inspects registers and memory, steps through code.

## Memory types and hierarchy
- **RAM** - read/write, volatile (DRAM: dense, needs refresh; SRAM: fast, used for cache).
- **ROM** - non-volatile: mask ROM, PROM, EPROM, EEPROM, Flash (used for firmware).

**Hierarchy:** registers -> cache (L1/L2/L3) -> main memory -> secondary storage. Higher levels are faster, smaller and costlier per bit; the aim is to exploit locality. **Temporal locality** - recently used data is likely reused; **spatial locality** - nearby addresses are likely used next.

## Cache memory and mapping
A cache stores blocks (lines) copied from main memory:
- **Direct mapping:** each block goes into exactly one line, address = tag + line index + offset. Simple and fast, but conflict misses occur.
- **Fully associative:** a block can go anywhere, requiring a tag comparison against every line.
- **Set associative:** a compromise - a block maps to one set of several ways.

Performance measures: hit ratio h = hits / accesses; average memory access time AMAT = hit time + miss rate x miss penalty. Improving performance: larger blocks, higher associativity, better replacement (LRU) and write policies (write-through vs write-back).

## Virtual memory
Virtual memory gives each process a large, contiguous address space mapped to physical memory:
- **Overlay** - manual technique where program segments share the same memory region.
- **Memory management** - pages (fixed size) or segments (variable) are moved between disk and RAM on demand.
- **Address translation** - the CPU issues a virtual address; a page table (via the MMU/TLB) translates the virtual page number to a physical frame number while the offset is unchanged. A page fault brings the page from disk; a TLB caches recent translations.

Benefits: process isolation, programs larger than RAM, simpler linking. Costs: page-fault latency and table overhead.

## Input/output organisation
- **Synchronous I/O** - transfers are tied to a clock/timing signal; the CPU waits for the device.
- **Asynchronous I/O** - the device signals when ready (handshake/status flag).
- **Programmed I/O (polling)** - the CPU repeatedly checks a status bit and transfers data; simple but wastes CPU time.
- **Interrupt-driven I/O** - the device requests service through an interrupt, the CPU jumps to a service routine; efficient for slow or sporadic devices.
- **Direct Memory Access (DMA)** - a controller moves blocks directly between device and memory, the CPU is interrupted only at the end; best for high-speed transfers (disk, display).

**Exam notes:** Compare the I/O methods in a table - a standard 9-mark answer.

## Quick self-check
1. What does the link register hold? - The return address for a subroutine.
2. AMAT formula? - Hit time + miss rate x miss penalty.
3. Which I/O method frees the CPU during a large transfer? - DMA.
