# Algorithm Analysis And Design (CST306) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module presents dynamic programming as a design strategy built on the optimality principle, with matrix chain multiplication and Floyd–Warshall as examples. It then introduces backtracking through N-Queens and branch and bound through the travelling salesman problem.

## Control Abstraction of Dynamic Programming

Dynamic programming solves problems with overlapping subproblems by computing each subproblem once and storing its answer in a table.

```
DP(P):
    for each small subproblem: table[subproblem] = direct solution
    for larger subproblems in order:
        table[P] = combine(table of smaller subproblems)
    return table[P]
```

It may be implemented bottom-up (tabular) or top-down (memoised recursion). Time is proportional to the number of table entries times the cost of combining.

## The Optimality Principle

An optimal solution to a problem contains optimal solutions to its subproblems.

- If the principle holds, a recurrence over subproblems is valid.
- If it fails (for example, longest simple path), greedy or DP reasoning breaks down.
- It is the proof obligation for any DP or greedy solution.

## Matrix Chain Multiplication

Given matrices A1 ... An with dimensions p0 × p1, p1 × p2, ..., p(n−1) × pn, find the parenthesisation that minimises scalar multiplications.

- **Recurrence:** m[i, j] = min over k of (m[i, k] + m[k+1, j] + p(i−1)·p(k)·p(j)), with m[i, i] = 0.
- **Table s[i, j]** records the split k that achieved the minimum, used to reconstruct the order.
- **Analysis:** Θ(n²) entries, Θ(n) choices each → Θ(n³) time, Θ(n²) space.
- **Tiny example:** for p = (10, 20, 30), m[1,2] = 10·20·30 = 6000.

**Exam tip:** be prepared to fill the m and s tables by hand for three or four matrices.

## All Pairs Shortest Path: Floyd–Warshall

Computes shortest paths between every pair of vertices.

```
d[i][j] = weight(i,j) or ∞, d[i][i] = 0
for k = 1 to n:
    for i = 1 to n:
        for j = 1 to n:
            d[i][j] = min(d[i][j], d[i][k] + d[k][j])
```

- Invariant: after iteration k, d[i][j] is the shortest path using intermediate vertices only from {1, ..., k}.
- Analysis: Θ(n³) time, Θ(n²) space; simple and works with negative edges (provided there is no negative cycle).
- Tiny example: if d[1][2] = 8 and d[1][3] = 2, d[3][2] = 4, then k = 3 improves d[1][2] to 6.

## Control Abstraction of Backtracking: N-Queens Problem

Backtracking performs a depth-first search of a state-space tree, pruning partial solutions that cannot lead to a feasible solution.

```
Backtrack(state):
    if state is a solution: report it
    for each child c of state:
        if promising(c): Backtrack(c)
```

**N-Queens:** place N queens on an N × N board so that no two share a row, column or diagonal.

- Place queens column by column; a position is safe if |col_i − col_j| ≠ |row_i − row_j| for every earlier queen.
- If no safe row exists, backtrack to the previous column.
- Number of solutions: 2 for N = 4, 92 for N = 8.

## Branch and Bound for the Travelling Salesman Problem

Branch and bound searches the solution space while using bounds to discard subtrees that cannot beat the best solution found.

- **TSP:** find a minimum-cost Hamiltonian cycle in a weighted complete graph.
- **Lower bound:** half the sum of the two cheapest edges at each vertex, or the weight of a minimum spanning tree plus the cheapest edge incident to each endpoint.
- Best-first search explores the node with the smallest bound; a node is pruned when its bound ≥ the best complete tour cost.

**Exam tip:** state the bound used and show the pruning decision at each node.

## Quick self-check

1. What property must a problem have for dynamic programming to apply? Optimal substructure plus overlapping subproblems.
2. What is the time complexity of Floyd–Warshall? Θ(n³).
3. In N-Queens, when is a queen at (r, c) safe? When no earlier queen shares its row or either diagonal.
