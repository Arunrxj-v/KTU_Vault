# Computer Organization (ITT204) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Memory must be fast, large and cheap at once, which one technology cannot deliver. This module explains the cache and virtual-memory hierarchy that bridges that gap: how addresses are split, how lines are placed and replaced, how misses are reduced, and how translation and protection work together.

## Memory systems and performance
The hierarchy registers → L1/L2/L3 cache → main memory → disk trades speed for capacity and cost. Programs exhibit **temporal locality** (recently used data is reused) and **spatial locality** (nearby data is used next), which is what makes the hierarchy effective.

Average memory access time: `AMAT = hit time + miss rate × miss penalty`. Effective CPI adds `memory stalls per instruction = misses × miss penalty`.

## Cache basics and mapping
A cache stores blocks (lines) of memory with a tag and valid bit. An address splits into tag, index and offset.

- **Direct-mapped:** each block maps to exactly one line - index selects the line, tag is compared. Simple and fast, but conflict misses are high.
- **Set-associative (N-way):** each block maps to a set and can occupy any of N ways; better hit rate at the cost of N comparators and a replacement decision.
- **Fully associative:** any block in any line - the most flexible, the most expensive to search.

Tiny example: 4 KB direct-mapped cache with 32-byte lines → 128 lines, 7-bit index, 5-bit offset, remaining bits tag.

**Exam tip:** given an address and cache parameters, draw the tag/index/offset split and decide hit or miss.

## Replacement and multilevel caches
On a set-associative miss the cache evicts a victim: **LRU** (least recently used), **FIFO**, **random**, or pseudo-LRU for speed. Multilevel caches keep a small fast L1 and larger slower L2/L3; L2 absorbs L1 misses, so the L1 miss penalty is really the L2 access time.

## Reducing miss rate and write policy
Misses are compulsory (first access), capacity (working set too big) or conflict (mapping collisions). Reduce them with bigger blocks (fewer compulsory misses, but more conflict and longer transfer), higher associativity, better replacement, prefetching and compiler data layout.

Write policies:
- **Write-through:** write memory as well as cache - simple, but costly traffic; a write buffer helps.
- **Write-back:** update the cache and mark the line dirty; write to memory on eviction - less traffic, more complexity.
- **Write allocate vs no-write allocate:** load the line on a write miss, or write straight through.

## Virtual memory
Virtual memory gives each process an address space larger than physical memory and isolates processes. Address translation: `VA = VPN × page size + offset`; the **page table** maps VPN → PFN with valid, dirty, reference and protection bits. The **TLB** caches recent translations; on a TLB miss the hardware walks the page table (or the OS handles it on some architectures), then refills the TLB.

Memory protection: page-table entries carry read/write/execute and user/supervisor bits; a violation raises a fault or trap. Each process has its own page table, switched on a context change (saved in a register such as RISC-V's `satp`).

**Exam tip:** separate the two translations: virtual→physical for memory (page table/TLB) and cache indexing after translation (or in parallel with it, if physically vs virtually indexed).

## Quick self-check
1. State the AMAT formula. Hit time + miss rate × miss penalty.
2. Which cache mapping has the highest conflict-miss probability? Direct-mapped.
3. What does a TLB miss require? A page-table walk (or OS trap) to find the translation and refill the TLB.
