# Algorithms And Data Structures (RAT401) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Module 5 covers sorting and the main algorithm-design paradigms: divide and conquer, greedy, dynamic programming, backtracking, branch and bound, randomized algorithms, and the theory of NP-completeness.

## Sorting

**Past KTU question:** Explain what is meant by sorting and the different types of sorting algorithms.

Sorting arranges data in a defined order. Categories:

- Comparison sorts: bubble, selection, insertion, merge, quick, heap. The lower bound is Ω(n log n) in the comparison model.
- Non-comparison sorts: counting, radix, bucket. These use key structure and can run in O(n) with suitable ranges.
- Internal (in memory) versus external (disk-based) sorts.
- Stable sorts keep equal keys in their original order (insertion, merge); unstable ones may not (quick, heap).

**Past KTU question:** Write an algorithm to sort an array in ascending order using insertion sort.

```
for i = 1 to n-1:
  key = A[i]
  j = i - 1
  while j >= 0 and A[j] > key:
      A[j+1] = A[j]
      j = j - 1
  A[j+1] = key
```

Best case O(n) for nearly sorted input, worst and average O(n²), stable and in-place.

**Past KTU question:** Explain the merging process with an example.

Merging combines two sorted runs into one sorted run by comparing their fronts and appending the smaller. [2, 5, 9] and [1, 6, 8] → 1, 2, 5, 6, 8, 9. Merge sort uses this recursively: split, sort each half, merge. Time O(n log n), space O(n).

## Divide and conquer

**Past KTU question:** Describe the divide and conquer approach with a suitable example.

Divide the problem into subproblems, solve them recursively, and combine the results. Examples: merge sort, quicksort, binary search, and the maximum-subarray problem. The recurrence T(n) = aT(n/b) + f(n) is solved with the master theorem.

## Greedy algorithms

**Past KTU question:** Describe the greedy approach with a suitable example.

A greedy algorithm makes the locally best choice at each step, hoping it leads to a global optimum. It works when the problem has the greedy-choice property and optimal substructure. Examples: Kruskal's and Prim's MST, Dijkstra, fractional knapsack, Huffman coding. Counter-example: greedy coin change fails for some coin systems.

## Dynamic programming

**Past KTU question:** Examine the use of dynamic programming for solving problems.

DP solves problems with overlapping subproblems and optimal substructure by storing subproblem results (memoization or tabulation). Examples: Fibonacci, matrix-chain multiplication, longest common subsequence, 0/1 knapsack, Floyd–Warshall. It trades memory for time, often turning exponential recursion into polynomial time.

## Backtracking and branch and bound

**Past KTU question:** Explain backtracking with an example.

Backtracking builds a solution incrementally and abandons a partial solution as soon as it cannot lead to a valid one. Example: N-queens, sudoku, graph colouring, subset generation. The state-space tree is pruned by feasibility checks.

**Past KTU question:** Explain the branch and bound technique.

Branch and bound also explores a state-space tree, but for optimisation: each node gets a bound on the best possible completion, and nodes whose bound cannot beat the current best are pruned. It is used for travelling salesman, knapsack and scheduling.

## Randomized algorithms

**Past KTU question:** Discuss different types of randomized algorithms.

- Las Vegas: always correct, random running time (randomized quicksort).
- Monte Carlo: fixed time, may err with small probability (Miller–Rabin primality test).
- Randomized data structures (skip lists, hashing) and random sampling.
They avoid worst-case inputs and are often simpler than deterministic algorithms.

## NP-completeness

**Past KTU question:** Describe the concept of NP-complete problems.

P is the class of problems solvable in polynomial time. NP is the class verifiable in polynomial time. A problem is NP-complete if it is in NP and every NP problem reduces to it in polynomial time (Cook–Levin: SAT is the first). Examples: SAT, 3-SAT, clique, vertex cover, Hamiltonian cycle, travelling salesman (decision). If any NP-complete problem has a polynomial algorithm, P = NP; practical approaches are approximation, heuristics and exponential algorithms for small instances.

## Quick self-check

1. Lower bound for comparison sorting? Answer: Ω(n log n).
2. Which paradigm does merge sort use? Answer: divide and conquer.
3. Define NP-complete informally. Answer: an NP problem as hard as any other NP problem under polynomial reductions.
