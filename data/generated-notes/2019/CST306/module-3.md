# Algorithm Analysis And Design (CST306) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module studies two major algorithm design strategies, divide and conquer and greedy, through canonical examples. Each example is paired with its recurrence or running-time analysis, so the design idea and the complexity argument should be learned together.

## Control Abstraction of Divide and Conquer

Divide and conquer solves an instance by splitting it into smaller instances of the same problem, solving them recursively, and combining their solutions.

```
DAndC(P):
    if small(P): return S(P)
    divide P into P1, P2, ..., Pk
    return combine(DAndC(P1), ..., DAndC(Pk))
```

Its cost satisfies T(n) = g(n) for small n, and T(n) = T(n1) + ... + T(nk) + f(n) otherwise.

## 2-way Merge Sort

Merge sort splits an array into two halves, sorts each half, then merges two sorted lists.

- **Merge step:** keep pointers i and j into the two lists, copy the smaller element, then copy the remainder. Cost Θ(m + n) for lists of size m and n.
- **Recurrence:** T(n) = 2T(n/2) + Θ(n), which is Θ(n log n) by the Master theorem (case 2).
- It is stable and needs Θ(n) auxiliary space.

## Strassen's Matrix Multiplication

Standard multiplication of n × n matrices takes Θ(n³). Strassen splits each matrix into four n/2 blocks and uses seven multiplications instead of eight:

M1 = (A11 + A22)(B11 + B22), M2 = (A21 + A22)B11, M3 = A11(B12 − B22), M4 = A22(B21 − B11),
M5 = (A11 + A12)B22, M6 = (A21 − A11)(B11 + B12), M7 = (A12 − A22)(B21 + B22).

Then C11 = M1 + M4 − M5 + M7, C12 = M3 + M5, C21 = M2 + M4, C22 = M1 − M3 + M2 + M6.

Recurrence: T(n) = 7T(n/2) + Θ(n²), giving T(n) = Θ(n^log₂7) ≈ Θ(n^2.81).

**Exam tip:** the improvement comes from saving one multiplication at the cost of more additions.

## Control Abstraction of Greedy Strategy

A greedy algorithm builds a solution step by step, always taking the locally best choice and never undoing it.

```
Greedy(A):
    S = empty
    while not solution(S):
        x = select(A)          // best candidate
        if feasible(S ∪ {x}): S = S ∪ {x}
    return S
```

It is correct only when the problem has the **greedy-choice property** and **optimal substructure**.

## Fractional Knapsack Problem

Items have value v_i and weight w_i; a knapsack holds weight W and fractions of items are allowed.

- Compute value density v_i/w_i for each item and sort decreasing.
- Take whole items while they fit, then take a fraction of the next item.
- Time Θ(n log n) for sorting. This greedy choice is optimal for the fractional version, unlike 0/1 knapsack.

Tiny example: W = 10, items (60,10), (100,20), (120,30). Densities 6, 5, 4: take the first item fully → value 60.

## Minimum Cost Spanning Tree: Kruskal's Algorithm

A spanning tree connects all vertices with no cycles; the minimum cost spanning tree minimises total edge weight.

- Sort all edges by increasing weight.
- Process each edge: add it if its endpoints lie in different components (FIND-SET), then UNION them.
- Stop after n − 1 edges have been added.
- Analysis: Θ(E log E) for sorting plus almost-linear union-find; best for sparse graphs, while Prim's algorithm suits dense graphs.

**Exam tip:** Kruskal is greedy on edges, Prim is greedy on vertices.

## Single Source Shortest Path: Dijkstra's Algorithm

Computes shortest distances from a source s when all edge weights are non-negative.

```
dist[s] = 0; others = ∞
repeat:
    u = unvisited vertex with minimum dist
    mark u visited
    for each edge (u, v): if dist[u] + w(u,v) < dist[v]: dist[v] = dist[u] + w(u,v)
```

- Time: Θ(V²) with an array, Θ((V + E) log V) with a binary heap.
- Tiny example: edges s-a (2), s-b (5), a-b (1): after visiting a, dist[b] becomes 3 instead of 5.
- It fails for negative edges, because a vertex's distance is finalised when it is visited.

## Quick self-check

1. Why is Strassen faster than the naive method asymptotically? Its recurrence has 7 instead of 8 submultiplications.
2. Does the greedy strategy give an optimal solution for 0/1 knapsack? No, only for fractional knapsack.
3. What data structure makes Kruskal efficient? Union-find (disjoint sets).
