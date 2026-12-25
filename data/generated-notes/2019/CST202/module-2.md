# Computer Organisation and Architecture (CST202) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview

This module applies the analysis tools of Module 1 to classic divide-and-conquer algorithms: sorting, searching, matrix multiplication and computational geometry. For each algorithm you should be able to state the recurrence, solve it, and justify the resulting bound.

## Merge Sort & Quick Sort

**Merge sort** splits the array in half, sorts each half recursively and merges the two sorted halves in linear time.

- Recurrence: T(n) = 2T(n/2) + Θ(n) → Θ(n log n) in all cases.
- Stable, needs Θ(n) auxiliary space; the merge step compares the smallest remaining elements of both halves.

**Quick sort** picks a pivot, partitions elements smaller/larger around it, then recurses on each part.

- Best/average: T(n) = 2T(n/2) + Θ(n) → Θ(n log n).
- Worst (already sorted with extreme pivot): T(n) = T(n−1) + Θ(n) → Θ(n²); randomized pivots avoid this in expectation.
- In-place and usually faster in practice, but not stable.

**Exam tip:** Merge sort guarantees n log n; quick sort's worst case is quadratic but its constant factor is smaller.

## Binary Search

Search for a key in a sorted array by comparing with the middle element and discarding half.

- Recurrence: T(n) = T(n/2) + Θ(1) → Θ(log n).
- Requires sorted input; the sorted order is what makes discarding half valid.
- Iterative version uses two indices low/high and mid = low + (high−low)/2.

**Exam tip:** Pre-sorting costs Θ(n log n), so binary search pays off for many searches over one fixed array.

## Strassen's Matrix Multiplication

Standard multiplication of two n×n matrices takes Θ(n³). Strassen splits each matrix into four n/2 blocks and uses seven block multiplications (instead of eight) combined by additions.

- Recurrence: T(n) = 7T(n/2) + Θ(n²) → Θ(n^log₂7) ≈ Θ(n^2.81).
- The gain is asymptotic; for small n the overhead of extra additions makes the naive method faster.
- Trade-off: more memory and less numerical stability.

**Exam tip:** Remember the recurrence, not the seven messy formulas; state the exponent log₂7 ≈ 2.81.

## Closest Pair of Points

Given n points in a plane, find the pair with minimum Euclidean distance.

- Naive check of all pairs is Θ(n²).
- Divide-and-conquer: split by median x-coordinate, solve both halves recursively, then check points within distance δ of the dividing line (sorted by y, each compared with at most 7 neighbours).
- Recurrence: T(n) = 2T(n/2) + Θ(n log n) → Θ(n log² n); with a pre-sorted y list it becomes Θ(n log n).

**Exam tip:** The key insight is the strip argument: only a constant number of neighbour comparisons per point are needed.

## Quick self-check

1. What is the worst-case recurrence of quick sort? T(n) = T(n−1) + Θ(n), giving Θ(n²).
2. Why does Strassen win asymptotically? Seven instead of eight multiplications gives exponent log₂7 < 3.
3. What extra structure makes closest-pair linear-logarithmic? Points sorted by y inside the strip, limiting comparisons per point.
