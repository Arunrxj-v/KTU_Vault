# Advanced Database Management (221TCS001) - Module 3
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*
## Module overview
How data is stored on disk and how a query is turned into an efficient execution plan.
## Storage and file organization
A magnetic disk has seek time, rotational latency and transfer time; data moves in blocks. The buffer manager caches pages using replacement policies such as LRU or clock. Files may be heap or sorted; row stores suit OLTP while column stores suit analytics. RAID 0 (striping), RAID 1 (mirroring) and RAID 5 (parity) trade performance against redundancy.
## Indexing
- **B+ tree:** all keys in the leaves, balanced, high fanout, leaves linked for range scans; dense or sparse, clustered or secondary.
- **Hash index:** equality lookups only (static, extendible, linear hashing).
- Others: bitmap, inverted index, covering index, multi-level indexes.
**Exam tip:** Explain why B+ trees dominate disk indexes: with a fanout in the hundreds, a tree over millions of rows has a height of only three or four, so a lookup costs a handful of page I/Os.
## Query processing and optimization
Pipeline: parse, rewrite, plan, optimize, execute. Physical operators include table scan, index scan, nested-loop, block nested-loop, hash and sort-merge joins, plus external merge sort for large inputs. The optimizer estimates costs from statistics and histograms, enumerates plans (dynamic programming, System R style), and applies heuristics such as pushing selections down and choosing join order. Execution may materialize intermediate results or pipeline tuples.
## Cost model example
For a block nested-loop join of R (B_R blocks) with S as the outer relation and M buffer frames, cost is about B_R + B_R x B_S / (M - 1) block reads, compared with B_R + B_S for a hash join when the build side fits in memory, and sort cost plus scans for sort-merge. Making the smaller relation the outer one usually matters. Estimates use block counts and selectivity from statistics, so stale statistics are a common cause of bad plans.

## Quick self-check
1. When is hash join preferred over sort-merge join? - For equi-joins on large unsorted inputs when sorted output is unnecessary and one relation fits in memory.
2. What is index selectivity? - The fraction of rows matching a condition; highly selective predicates benefit most from an index.
3. Why are B+ tree leaves linked? - To support efficient range scans and ordered retrieval.
