# Foundations Of Computer Science (221TCS002) - Module 4
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*
## Module overview
Practical foundations: analysing algorithms, the core data structures and the machine-level representation of information.
## Algorithm analysis
Asymptotic notation O (upper bound), Omega (lower bound) and Theta (tight). Analyse best, worst and average cases, and account for space as well as time; amortized analysis averages cost over operations.
Sorting: insertion O(n^2), merge sort O(n log n), heapsort O(n log n), quicksort average O(n log n) but worst O(n^2). Any comparison sort needs Omega(n log n) comparisons. Binary search runs in O(log n) on sorted data.
## Core data structures
Arrays, linked lists, stacks, queues and deques; hash tables with chaining or open addressing giving expected O(1) operations; binary search trees and balanced variants (AVL, red-black) guaranteeing O(log n) height; heaps as priority queues; tries; graph representations; persistent structures. Distinguish abstract data type from implementation.
**Exam tip:** Justify operation costs from the structure's invariant - e.g., a balanced tree keeps height O(log n), which bounds search, insert and delete.
## Computer organization
- **Representation:** binary and hexadecimal, fixed-width integers, two's complement (negate = invert bits and add 1), overflow; IEEE 754 floating point (sign, exponent, mantissa) with rounding error; characters and Unicode/UTF-8.
- **Digital logic:** Boolean algebra, gates, combinational circuits (adders, multiplexers), sequential circuits (flip-flops), registers.
- **Architecture:** the memory hierarchy (registers, cache, RAM, disk) exploits locality; the CPU fetch-decode-execute cycle, pipelining, and virtual memory with paging.
## Programming languages and systems
Compilation versus interpretation, syntax and semantics, type systems; operating-system roles (processes, memory, file systems); concurrency basics; version control and testing as engineering practice.
## Virtual memory in detail
Virtual addresses are translated through a (often multi-level) page table with the TLB caching recent translations. A page fault traps to the OS, which loads the page from disk using a replacement policy such as an LRU approximation; thrashing occurs when the working set exceeds physical memory. Effective access time = TLB hit time plus miss rate times page-fault cost, which is why even a small miss rate with a huge fault penalty dominates performance.

## Quick self-check
1. Why is comparison sorting Omega(n log n)? - The decision tree has n! leaves, so its height is at least log2(n!) = Theta(n log n).
2. What does two's complement simplify in hardware? - Addition and subtraction share one circuit, and zero has a single representation.
3. Why can a hash table degrade to O(n)? - All keys colliding into one bucket forces a linear scan.
