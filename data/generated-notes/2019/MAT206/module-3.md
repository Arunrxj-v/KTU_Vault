# Graph Theory (MAT206) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
Trees are the simplest connected graphs and the backbone of graph algorithms. This module states their characterizations, describes distance, centre, rooted and binary trees, and counts labelled trees. It then applies trees to two classic optimization problems: minimum spanning trees (Prim, Kruskal) and shortest paths (Dijkstra, Floyd-Warshall).

## Trees and their properties
A tree is a connected acyclic graph. Equivalent characterizations:
- Every two vertices are joined by exactly one path.
- It has $n-1$ edges and is connected (or acyclic).
- Removing any edge disconnects it (every edge is a bridge).

A pendant vertex (leaf) has degree 1. Every tree with at least two vertices has at least two pendant vertices: take a longest path; its endpoints cannot have other neighbours without creating a cycle.

**Exam tip:** The count "$n$ vertices, $n-1$ edges" is the fastest test, but only together with connectedness (or acyclicity).

## Distance, centres, rooted and binary trees
The distance $d(u,v)$ is the length of the unique path between them; the eccentricity of $v$ is the maximum distance from $v$. The radius is $\min_v e(v)$ and the diameter is $\max_{u,v} d(u,v)$. The centre of a tree consists of the vertex or vertices of minimum eccentricity (one vertex if the diameter is even, two adjacent ones if odd).

A rooted tree has a distinguished root, giving parent-child levels and a height. A binary tree has at most two children per node; a full binary tree has every internal node with exactly two children.

## Counting trees
Cayley's formula: the number of distinct labelled trees on $n$ vertices is $n^{n-2}$. For $n=4$ this gives $4^2=16$. The number of spanning trees of a graph is given by the Matrix-Tree theorem: any cofactor of its Laplacian matrix equals that count.

## Spanning trees: Prim's and Kruskal's algorithms
A spanning tree of a connected graph is a tree containing all vertices. A minimum spanning tree (MST) has minimum total edge weight.

Prim's algorithm (grow from one vertex):
1. Start with any vertex.
2. Repeatedly add the lightest edge connecting the current tree to a new vertex.

Kruskal's algorithm (grow by edges):
1. Sort edges by increasing weight.
2. Add each edge unless it creates a cycle (use union-find); stop after $n-1$ edges.

Both are greedy and correct (cut property). Kruskal is convenient for sparse graphs; Prim is often better on dense graphs.

**Exam tip:** If edge weights are distinct, the MST is unique; with ties different picks may give different but equal-weight trees.

## Shortest paths: Dijkstra and Floyd-Warshall
Dijkstra's algorithm (non-negative weights):
1. Set $d(s)=0$, others $\infty$; keep an unvisited set.
2. Pick the unvisited vertex with smallest tentative distance, mark it visited, and relax its outgoing edges: if $d(u)+w(u,v)<d(v)$, update $d(v)$ and its predecessor.
3. Repeat until all vertices are visited (or the target is settled).

Floyd-Warshall (all pairs, handles negative edges but no negative cycles): initialize $D^0$ from the weight matrix and iterate $d^{(k)}_{ij}=\min(d^{(k-1)}_{ij},\,d^{(k-1)}_{ik}+d^{(k-1)}_{kj})$ for $k=1\dots n$. Complexity is $O(n^3)$.

**Exam tip:** Dijkstra fails on negative edges; use Floyd-Warshall or Bellman-Ford there.

## Quick self-check
1. How many edges does a tree on 10 vertices have?
   - 9.
2. Which algorithm is preferred for an MST over sorted edge lists?
   - Kruskal's, especially for sparse graphs.
3. What does a single Floyd-Warshall iteration compare?
   - The current path from $i$ to $j$ with the path that passes through intermediate vertex $k$.
