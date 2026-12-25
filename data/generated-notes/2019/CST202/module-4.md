# Computer Organisation and Architecture (CST202) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview

This module introduces dynamic programming (DP) and backtracking: solving problems by combining optimal solutions of overlapping subproblems, and systematically searching a solution space with pruning. Worked recurrences for knapsack, matrix chains, LCS, N-Queens and sum of subsets are the core exam material.

## DP Principles (Overlapping Subproblems)

Dynamic programming applies when a problem has **optimal substructure** (an optimal solution contains optimal sub-solutions) and **overlapping subproblems** (the same subproblem is solved many times).

- **Memoization (top-down):** recursion plus a table that caches results.
- **Tabulation (bottom-up):** fill a table in a dependency order, often using the recurrence directly.
- A DP is characterized by: state definition, recurrence/transition, base cases, and answer extraction.
- DP avoids the exponential blow-up of naive recursion by paying once per distinct subproblem.

**Exam tip:** Always state the state meaning (e.g. "dp[i][j] = best value using first i items and capacity j") before writing the recurrence.

## 0/1 Knapsack Problem

Choose a subset of items (each taken whole) maximizing value within capacity W.

- State: dp[i][j] = maximum value using items 1..i with capacity j.
- Recurrence: dp[i][j] = max(dp[i−1][j], vᵢ + dp[i−1][j−wᵢ]) when wᵢ ≤ j; else dp[i−1][j].
- Base: dp[0][j] = 0. Answer: dp[n][W].
- Complexity: O(nW) time and space (space can be reduced to O(W) by iterating j downwards).
- Note this is pseudo-polynomial, not polynomial in the number of bits of W.

**Exam tip:** Iterating j upwards in the 1-D version would allow reuse of an item (unbounded knapsack); downwards enforces 0/1.

## Matrix Chain Multiplication

Given matrices A₁..Aₙ with dimensions p₀..pₙ, find the parenthesization with minimum scalar multiplications.

- State: m[i][j] = minimum cost to multiply Aᵢ..Aⱼ.
- Recurrence: m[i][j] = min over i ≤ k < j of m[i][k] + m[k+1][j] + pᵢ₋₁·pₖ·pⱼ; m[i][i] = 0.
- Complexity: O(n³) time, O(n²) space; fill by increasing chain length.
- Multiplying a p×q by a q×r matrix takes p·q·r scalar multiplications.

**Exam tip:** Dimensions p = (10, 20, 30, 40): optimal split gives (A₁A₂)A₃ = 10·20·30 + 10·30·40 = 18000, better than A₁(A₂A₃) = 20·30·40 + 10·20·40 = 32000.

## Longest Common Subsequence (LCS)

Find the longest sequence appearing in both X[1..m] and Y[1..n] in order (not necessarily contiguous).

- State: L[i][j] = LCS length of prefixes X[1..i], Y[1..j].
- Recurrence: if xᵢ = yⱼ then L[i][j] = L[i−1][j−1] + 1; else L[i][j] = max(L[i−1][j], L[i][j−1]).
- Base: L[0][j] = L[i][0] = 0. Complexity O(mn).
- Reconstruct the sequence by walking back from L[m][n].

**Exam tip:** LCS ≠ longest common substring: for "ABCBDAB" and "BDCABA" the LCS is "BCBA" (length 4).

## N-Queens Problem (Backtracking)

Place n queens on an n×n board so that no two attack each other.

- Backtracking explores one column per row, placing a queen only if it is safe, and undoes the choice when dead ends appear.
- Safety check: no shared row, column or diagonal; diagonals are identified by r−c and r+c.
- Pruning is what makes the search feasible: dead ends are abandoned early.

**Exam tip:** Pruning is what makes backtracking feasible; show the board at each placement and the undo step.

## Sum of Subsets

Find subsets of a set of positive numbers w₁..wₙ whose sum equals a target d.

- Backtracking with bounds: include/exclude each element; prune if current sum + remaining < d or current sum > d.
- Sort the weights ascending to prune earlier and assume w₁ ≤ d and Σwᵢ ≥ d.
- Worst case is O(2ⁿ), but pruning cuts most branches for typical inputs.

**Exam tip:** Draw the binary decision tree with running sums; mark pruned nodes with the reason (exceeds target or cannot reach it).

## Quick self-check

1. What two properties must a problem have for DP? Optimal substructure and overlapping subproblems.
2. Why is 0/1 knapsack O(nW) called pseudo-polynomial? Its running time is polynomial in W's value, but exponential in W's bit length.
3. How do you prune the sum-of-subsets search? Reject a branch when its partial sum exceeds d or cannot reach d even with all remaining weights.
