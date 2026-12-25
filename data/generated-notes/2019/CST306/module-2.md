# Algorithm Analysis And Design (CST306) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers two balanced-tree and set structures, AVL trees and disjoint sets, and the fundamental graph traversals. It then applies traversal machinery to strongly connected components and topological sorting.

## AVL Trees

An AVL tree is a binary search tree that is height-balanced: for every node, the heights of the left and right subtrees differ by at most one.

- **Balance factor** = height(left subtree) − height(right subtree) ∈ {−1, 0, +1}.
- Height is at most about 1.44 log₂(n + 2), so search, insertion and deletion are O(log n).
- **Rotations:** LL (single right rotation), RR (single left rotation), LR (left then right), RL (right then left).
- **Insertion:** insert as in a BST, update balance factors upward, and rotate at the first unbalanced ancestor.
- **Deletion:** delete as in a BST (possibly replacing with predecessor/successor), then rebalance upward; several rotations may be needed.

Tiny example: inserting 30, 20, 10 leaves 30 with balance factor +2 (LL case); a right rotation at 30 makes 20 the root with children 10 and 30.

**Exam tip:** typically asked to draw the tree after each insertion and name the rotation; detailed algorithms are not expected.

## Disjoint Sets

A disjoint-set data structure maintains a collection of non-overlapping dynamic sets, each identified by a representative.

- **MAKE-SET(x):** create a set containing x.
- **FIND-SET(x):** return the representative of x's set.
- **UNION(x, y):** merge the two sets.

With union by rank (or size) and path compression, a sequence of m operations on n elements costs O(m α(n)) amortised, where α is the inverse Ackermann function (practically constant).

Tiny example: sets {1,2} and {3}; UNION(2,3) gives {1,2,3} with one representative.

**Exam tip:** Kruskal's MST uses FIND-SET to test whether an edge creates a cycle.

## DFS and BFS Traversals

- **DFS:** explores as deep as possible using recursion or an explicit stack; colours are white (unvisited), gray (active), black (finished); discovery/finish timestamps give the parenthesis structure. With adjacency lists it is Θ(V + E).
- **BFS:** explores level by level with a queue; it computes shortest-path distances in unweighted graphs. Also Θ(V + E).

Tiny example: with edges 1-2, 1-3, 2-4, BFS from 1 visits 1 (level 0), then 2 and 3 (level 1), then 4 (level 2).

## Strongly Connected Components

A strongly connected component is a maximal set of vertices such that each vertex is reachable from every other vertex in the set.

- **Kosaraju's algorithm:** DFS on G to obtain finishing order; reverse all edges; run DFS in decreasing finishing order. Each DFS tree is one SCC. Time Θ(V + E).
- Tarjan's algorithm uses low-link values and a stack, finding SCCs in a single DFS pass.

**Exam tip:** condensation of SCCs is always a DAG.

## Topological Sorting

A topological order of a directed acyclic graph is a linear ordering of vertices such that for every edge u → v, u appears before v.

- **DFS-based:** output vertices in reverse finishing order.
- **Kahn's algorithm:** repeatedly remove a vertex with in-degree zero and decrease the in-degree of its neighbours.

A topological order exists if and only if the graph is acyclic; Kahn's algorithm detects a cycle when fewer than V vertices are output.

Tiny example: for edges A→B, A→C, B→D, one order is A, C, B, D.

## Quick self-check

1. What is the maximum height of an AVL tree with n nodes? About 1.44 log₂(n + 2).
2. Which traversal finds shortest paths in an unweighted graph? BFS.
3. When does a topological sort fail? When the digraph contains a cycle.
