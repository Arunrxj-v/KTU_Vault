# DATA STRUCTURES (CST201) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module studies the classical sorting and searching algorithms and elementary hashing. It compares selection, insertion, quick and merge sort, covers linear and binary search, and explains the division hash function with two collision-resolution strategies: linear probing and open hashing.

## Selection Sort
Selection sort repeatedly finds the minimum of the unsorted suffix and swaps it into the next position. After i passes the first i elements are sorted. Comparisons are O(n²) regardless of input, swaps at most n − 1, extra space O(1). It is simple but inefficient for large n; useful when swap cost dominates.

## Insertion Sort
Insertion sort grows a sorted prefix by inserting each new element into its correct place, shifting larger elements right. Best case (already sorted) is O(n); worst and average are O(n²); space O(1). It is stable, adaptive, and fast for small or nearly sorted arrays, which is why it is used as a base case inside quicksort-heavy library sorts.

## Quick Sort
Quick sort picks a pivot, partitions elements into those ≤ pivot and those > pivot, then recurses on both sides. Average time is O(n log n); worst case is O(n²) (already sorted data with a bad pivot), avoided by random or median-of-three pivots. Extra space is O(log n) for the recursion stack. It is in-place and usually the fastest comparison sort in practice, but not stable.

## Merge Sort
Merge sort divides the array into halves, sorts each recursively, and merges the two sorted halves in linear time. Recurrence T(n) = 2T(n/2) + O(n) gives Θ(n log n) in all cases, with O(n) auxiliary space. It is stable and predictable, well suited to linked lists and external sorting, at the cost of extra memory.

## Linear Search
Linear search scans elements one by one until the key is found or the list ends. It works on any sequence, sorted or unsorted, with O(n) worst-case time and O(1) space. It is the only option for unsorted data or linked structures without random access.

## Binary Search
Binary search requires a sorted array: compare the key with the middle element and discard the half that cannot contain it. Each step halves the range, giving O(log n) time and O(1) space iteratively (O(log n) recursion depth if recursive). Example: searching 7 in [1,3,5,7,9] checks 5, then 7 in the right half - found in two comparisons. **Exam tip:** be able to trace the low/mid/high indices on a small array; this is a standard short-answer item.

## Hashing Functions: Division Method
Hashing maps a key to a table index, ideally distributing keys uniformly. The division method uses h(k) = k mod m. Choosing m prime (or with few common factors with the key distribution) reduces clustering; m should not be a power of 2 if keys share low-order patterns. A good hash function is fast, deterministic, and spreads keys evenly.

## Collision Resolution: Linear Probing
Linear probing resolves collisions by checking slots (h(k) + i) mod m for i = 1, 2, ... until an empty slot is found. It needs no extra pointers and has good cache locality, but suffers primary clustering - long runs of occupied slots that increase probe length, especially as the load factor α approaches 1. Deletion is awkward and requires tombstones.

## Collision Resolution: Open Hashing
Open hashing (separate chaining) keeps an array of buckets, each a linked list; colliding keys are appended to their bucket. Load factor α can exceed 1, deletion is simple, and performance degrades gracefully to O(1 + α) expected search. Closed addressing variants also exist, but chaining is the standard "open hashing" in this syllabus.

## Quick self-check
1. Which sort is stable and guarantees O(n log n)? Merge sort.
2. How many comparisons does binary search need on n = 1024? At most about log2(1024) = 10.
3. Why is the load factor important in linear probing? As α → 1, clusters grow and probe lengths (and search time) rise sharply.
