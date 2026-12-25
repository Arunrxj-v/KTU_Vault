# Data Structures and Algorithms (PCCST303) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module surveys the standard sorting algorithms, the two basic searching methods, and hashing: hash-function design (mid-square, division, folding, digit analysis) and collision resolution (linear and quadratic probing, double hashing, open hashing). It compares their complexities and trade-offs.

## Sorting techniques
- **Selection sort:** repeatedly select the minimum of the unsorted part and swap it into place. Comparisons O(n²), swaps O(n), not stable, in-place.
- **Insertion sort:** insert each element into its sorted prefix, shifting larger elements right. O(n²) worst/average, O(n) best (nearly sorted), stable, good for small n.
- **Quick sort:** partition around a pivot (Lomuto or Hoare), then recurse. Average O(n log n), worst O(n²) on already sorted input with a bad pivot, expected O(log n) stack; not stable.
- **Merge sort:** split in half, sort recursively, merge. Always O(n log n), O(n) extra space, stable; good for linked lists and external sorting.
- **Heap sort:** build a heap (O(n)), repeatedly swap the root with the last element and sift down. O(n log n) worst case, in-place, not stable.
- **Radix sort:** sort digit by digit with a stable bucket sort (LSD) or MSD recursively; O(d(n + k)) for d digits and radix k, non-comparison based, stable.

**Exam tip:** Write the recurrence for quick sort/merge sort and justify the master-theorem case; examiners look for both the recurrence and the complexity conclusion.

## Searching techniques
- **Linear search:** scan until found; O(n) worst case, works on unsorted data.
- **Binary search:** on a sorted array, compare with the middle and discard half; O(log n), requires random access and sorted input.

## Hash functions
A hash function h(k) maps a key to an index in [0, m - 1]; a good one distributes keys uniformly and is cheap to compute.
- **Mid-square:** square the key and extract middle digits - the middle bits depend on all digits.
- **Division:** h(k) = k mod m; choose m prime or with no small factors (often prime) for good distribution.
- **Folding:** split the key into parts, add or XOR them, then take the result modulo m.
- **Digit analysis:** use statistical properties of the key digits, dropping or reordering highly skewed digits (useful when keys come from a known dataset).

## Collision resolution
Collisions occur when distinct keys hash to the same index; load factor α = n/m drives performance.
- **Linear probing:** probe h(k), h(k)+1, ... mod m; simple and cache friendly, but causes primary clustering (O(1/(1-α)²) probes on average for successful search).
- **Quadratic probing:** probe h(k) + i² mod m; reduces primary clustering but has secondary clustering and may not examine every slot unless m is prime.
- **Double hashing:** probe h1(k) + i·h2(k) mod m; the step is key-dependent, giving the best distribution if h2 is relatively prime to m.
- **Open hashing (chaining):** each table slot is a bucket (linked list) holding all colliding keys; no clustering, load factor may exceed 1, extra pointer space; worst case O(n) per operation, average O(1 + α).
- **Closed hashing** (probing) stores keys in the table itself; deletions need tombstones.

## Quick self-check
1. Which sorts are stable and O(n log n) in the worst case? Merge sort, and heap sort is O(n log n) but not stable; radix sort is stable and O(d(n+k)).
2. Why is the division method usually paired with a prime table size? It avoids patterns when keys share factors with m.
3. What problem does chaining avoid? Clustering of the probing schemes; each bucket can hold arbitrarily many keys.
