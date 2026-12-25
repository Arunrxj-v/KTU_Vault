# Operating Systems (CST206) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module explains how each process gets the illusion of a large private memory: address spaces, hardware-assisted translation, segmentation, paging with TLBs, and virtual memory backed by swap. It ends with replacement policies and thrashing.

## Address space and the memory API
A process's **address space** is the set of addresses it can reference - code, heap, stack and shared libraries - independent of physical placement. The memory API (`malloc`, `free`, `mmap`, `brk`) allocates heap or mapped regions; common bugs are memory leaks, use-after-free, buffer overflows and uninitialized reads. Each allocation must be balanced with a free, and pointers are virtual addresses, not physical ones.

## Address translation and dynamic relocation
Translation maps a virtual address (VA) to a physical address (PA). With **base and bounds** (dynamic relocation), `PA = VA + base` if `0 ≤ VA < bound`, else a fault. This gives protection and relocation but wastes memory through fragmentation, since each process needs a contiguous physical chunk.

## Segmentation
Generalized base/bounds divides the address space into logical segments (code, heap, stack), each with its own base and limit. A virtual address is `(segment, offset)`; the hardware checks `offset < limit`, then adds the segment base. Segmentation matches logical structure and enables sharing (read-only code segments) but causes external fragmentation; compaction is expensive.

## Paging and page tables
Paging splits memory into fixed-size pages and frames. `VA = VPN × page size + offset`, and `PA = PFN × page size + offset`. The **page table** maps VPN → PFN plus valid, protection, dirty and reference bits. Hardware support includes a page-table base register and a memory walk; a page fault traps when a PTE is not valid. Multi-level page tables save space for sparse address spaces - a 32-bit address with 4 KB pages and two levels uses 10 + 10 + 12 bits.

**Exam tip:** be able to split an address into VPN and offset, and compute the size of a page table: entries × entry size, divided per level.

## TLBs
A **translation lookaside buffer** caches recent VPN → PFN translations. On a hit, translation costs one TLB access; on a miss, the hardware or OS walks the page table and refills the TLB, possibly evicting an entry. TLB structure: fully associative or set-associative, with tags and ASIDs to distinguish processes.

Effective access time: `EAT = α(t_TLB + t_mem) + (1 − α)(t_TLB + 2t_mem)` for a one-level table, where α is the hit ratio.

Accessing an array sequentially shows good locality: one miss per page, then hits for every element in that page.

## Reducing page table size
Options include larger pages, multi-level or inverted page tables, and hashed structures. Larger pages reduce entries but increase internal fragmentation; multi-level tables allocate only used portions.

## Swap, page faults and replacement
With **swap space**, pages can be evicted to disk. On a page fault the OS: traps, finds a free frame or victim, writes back a dirty page, reads the needed page, updates the PTE and TLB, and restarts the instruction.

Replacement policies: FIFO (Belady's anomaly), LRU (good, but needs tracking), Optimal (benchmark), Clock/second-chance (practical LRU approximation). Working set and WSClock estimate demand to avoid over-eviction.

## Thrashing
**Thrashing** is when processes spend more time paging than executing because the sum of their working sets exceeds physical memory. Symptoms: high page-fault rate, low CPU utilization, long disk queues. Remedies: reduce multiprogramming, use working-set-based admission, add memory, or increase locality.

## Quick self-check
1. What does a TLB store? Recent virtual page number to physical frame number translations.
2. Why do multi-level page tables save memory? Unused regions do not need table entries allocated.
3. What is thrashing? Excessive paging caused by insufficient frames for the active working sets.
