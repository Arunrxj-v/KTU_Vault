# Computer Organisation and Architecture (CST202) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview

This module covers the greedy strategy: build a solution step by step, always taking the locally best choice, and prove optimality with an exchange argument. It then applies the method to knapsack, coding, shortest paths and minimum spanning trees.

## General Greedy Method

A greedy algorithm constructs a solution piece by piece, at each step choosing the option that looks best now and never reconsidering it.

- Components: a candidate set, a selection function, a feasibility check and an objective function.
- Greedy works only when the problem has the **greedy-choice property** (a local optimum leads to a global optimum) and **optimal substructure**.
- Prove correctness by exchange argument: show any optimal solution can be transformed to include the greedy choice without losing optimality.
- Counterexample where greedy fails: coin change with coins {1, 3, 4} for amount 6 (greedy gives 4+1+1, optimum 3+3).

**Exam tip:** Never claim an algorithm is correct just because it is greedy; a short counterexample disproves it.

## Fractional Knapsack Problem

Items have weight wᵢ and value vᵢ; a knapsack holds capacity W and items may be split.

- Greedy criterion: sort by value density vᵢ/wᵢ descending and take items until capacity is full, taking a fraction of the last one.
- Optimal for the fractional version because the exchange argument applies: replacing a lower-density fraction with a higher-density one never decreases value.
- Complexity: O(n log n) dominated by sorting.
- Contrast with 0/1 knapsack, where greedy can fail (items cannot be split).

**Exam tip:** W = 10, items (w, v) = (6, 30), (5, 25), (4, 24): densities 5, 5, 6 → take the 4 kg item, then 5 kg, then 1/6 of the first → value 24 + 25 + 5 = 54.

## Huffman Coding

Builds an optimal prefix-free binary code for symbols with known frequencies.

- Algorithm: insert all symbols as leaves in a min-priority queue; repeatedly remove the two least frequent nodes, merge them into a parent whose frequency is the sum, and reinsert, until one tree remains.
- Left/right edges become bits 0/1; more frequent symbols end up with shorter codewords.
- Complexity O(n log n) with a heap.
- Optimal among prefix-free codes; it minimizes total weighted external path length.

**Exam tip:** Frequencies 5, 9, 12, 13, 16, 45 give a total encoded length of 224; always draw the tree and read codes leaf-to-root.

## Dijkstra's Shortest Path

Finds single-source shortest paths in a graph with non-negative edge weights.

- Maintain dist[v] (tentative distance), initialized to ∞ except dist[s] = 0, and a set of unvisited vertices.
- Repeatedly extract the unvisited vertex u with minimum dist, mark it final, and relax each edge (u, v): if dist[u] + w(u,v) < dist[v], update.
- With a binary heap: O((V + E) log V); with an array: O(V²).
- Fails on negative edges, because a finalized vertex may later be improved; use Bellman-Ford there.

**Exam tip:** Relaxation is the core step; trace the dist array after each extraction for full marks.

## Prim's & Kruskal's Algorithms

Both find a minimum spanning tree (MST) of a connected weighted graph.

- **Prim's:** grow one tree from a start vertex, repeatedly adding the cheapest edge connecting the tree to a new vertex (heap → O(E log V)).
- **Kruskal's:** sort all edges by weight and add each edge that does not form a cycle, using union-find (O(E log E)).
- Both are greedy and correct by the cut property: the lightest edge crossing any cut belongs to some MST.
- Prim is convenient on dense graphs; Kruskal on sparse graphs.

**Exam tip:** For small graphs, both must give the same total MST weight; use that as a self-check.

## Quick self-check

1. When does the greedy method fail? When the greedy-choice property does not hold, e.g. 0/1 knapsack.
2. What data structure speeds up Kruskal's cycle test? Union-find (disjoint sets).
3. Why does Dijkstra reject negative edges? A finalized vertex could later receive a shorter path, breaking correctness.
