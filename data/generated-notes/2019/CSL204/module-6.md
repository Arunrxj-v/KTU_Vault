# Operating Systems Lab (CSL204) - Module 6
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
The final experiments cover memory and storage management: translating a virtual address through a page table, comparing page-replacement algorithms on a random reference string, and simulating disk-scheduling algorithms. All three follow the same pattern - generate or accept parameters, simulate a simple model, and report metrics.

## Paging address translation
Given virtual address space size (MB), page size (KB) and a decimal virtual address:

- Offset bits = log2(page size), e.g. 4 KB → 12 bits.
- Page number = virtual address / page size (integer division).
- Offset = virtual address % page size.
- Look up the page table array: `frame = page_table[page]`; if no valid entry, report a page-table miss.
- Physical address = frame × page size + offset, printed as `<frame number, offset>`.

Tiny example: 16 MB space, 4 KB pages, address 9000 → page 2, offset 808; if page 2 maps to frame 7, the result is `<7, 808>`.

**Exam tip:** show both the bit split (page number | offset) and the division arithmetic - examiners look for both.

## Page replacement: FIFO, LRU, Optimal
Generate a random reference string with page numbers 0-9 and run each algorithm for 1 to 7 frames, counting faults.

- **FIFO:** evict the page that arrived earliest; suffers Belady's anomaly (more frames can mean more faults).
- **LRU:** evict the least recently used page; needs a stack or timestamps, approximates future locality.
- **Optimal (OPT/MAX):** evict the page whose next use is farthest in the future; the theoretical minimum, used as a benchmark.

Implementation hints: keep an array of frames plus, per page, an arrival counter (FIFO), last-use counter (LRU), or next-index scan (OPT). Tabulate faults per algorithm and frame count; OPT should be lowest, and FIFO may occasionally increase with more frames.

## Disk scheduling: SSTF, LOOK, CSCAN
Disk with 5000 cylinders (0-4999), a random list of 10 requests and a given initial head position. Report total head movement.

- **SSTF (Shortest Seek Time First):** serve the request nearest the head. Low total movement but possible starvation of far requests.
- **LOOK:** move in one direction serving requests, then reverse at the last pending request (no travel to the physical end). The elevator algorithm bounded by requests.
- **CSCAN (Circular SCAN):** serve in one direction to the end, wrap to cylinder 0 (or the lowest request) and continue in the same direction. More uniform wait time than LOOK.

Tiny example: head = 50, requests 10, 100, 40. SSTF serves 40 (10), 10 (30), 100 (90) = 130 total; LOOK moving up serves 100 (50), then 40 (60), 10 (30) = 140.

## Quick self-check
1. How is the frame number obtained from a virtual address? Page number = address / page size, then index the page table.
2. Which algorithm can exhibit Belady's anomaly? FIFO.
3. Why does CSCAN give more uniform waiting time than LOOK? It always sweeps in one direction and wraps, instead of reversing at the last request.
