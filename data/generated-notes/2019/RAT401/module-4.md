# Algorithms And Data Structures (RAT401) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Module 4 covers graphs and their representations, graph traversal, spanning trees and shortest paths, then searching (binary search) and hashing.

## Graph basics

A graph G = (V, E) has vertices and edges, directed or undirected, weighted or unweighted.

**Past KTU question:** Explain the in-degree and out-degree of a graph with an example.

In-degree is the number of edges entering a vertex; out-degree is the number leaving it. For a directed edge u→v, u contributes one out-degree and v one in-degree. In a directed graph the sum of in-degrees equals the sum of out-degrees equals |E|. For an undirected graph, degree is the number of incident edges (a loop counts twice).

## Graph representation

**Past KTU question:** Illustrate the various ways of representing a graph with their advantages and disadvantages.

- Adjacency matrix: an n×n array, entry 1 or weight if an edge exists. O(1) edge check; O(n²) space, wasteful for sparse graphs.
- Adjacency list: an array of lists, each vertex storing its neighbours. O(n + e) space; edge check O(degree), good for sparse graphs and traversal.
- Edge list: an array of (u, v, w); simple for Kruskal's algorithm.
- Incidence matrix: vertices × edges; less common.

## Graph traversal

**Past KTU question:** Design an algorithm to traverse a graph using Depth First Search.

```
DFS(v, visited):
  visited[v] = true
  visit(v)
  for each neighbour u of v:
      if not visited[u]:
          DFS(u, visited)
```

A stack version avoids recursion:

```
push(start)
while stack not empty:
  v = pop
  if not visited[v]:
      visited[v] = true; visit(v)
      for each neighbour u: if not visited[u]: push(u)
```

DFS is O(V + E) with an adjacency list. It is used for connectivity, cycle detection, topological sorting and finding paths. Breadth First Search uses a queue instead and finds shortest paths in unweighted graphs.

## Spanning trees

**Past KTU question:** Differentiate between spanning tree and minimum spanning tree.

A spanning tree of a connected graph is a subgraph with all vertices and no cycles, using exactly V−1 edges. A minimum spanning tree (MST) is the spanning tree with the smallest total edge weight. Every connected graph has at least one spanning tree; the MST is chosen by Kruskal's (sort edges, add if no cycle, union-find) or Prim's (grow from a vertex with the cheapest crossing edge) algorithm. Both are greedy and run in O(E log V) or better.

## Shortest paths

**Past KTU question:** Apply Dijkstra's algorithm to find the shortest path from vertex a to all other vertices.

Dijkstra maintains a distance array, initially ∞ except dist[a] = 0, and repeatedly extracts the unvisited vertex with the smallest distance, relaxing its outgoing edges:

```
if dist[u] + w(u,v) < dist[v]: dist[v] = dist[u] + w(u,v)
```

It is correct for non-negative weights and runs in O(V²) or O(E log V) with a heap. Example: with a–b = 4, a–c = 1, c–b = 2, the shortest a→b is 3 via c, not the direct edge 4. Negative edges require Bellman–Ford.

## Searching

**Past KTU question:** Write an algorithm for binary search on n numbers and search for 23 in [12, 23, 34, 44 …].

```
BINARY_SEARCH(A, n, key):
  low = 0; high = n-1
  while low <= high:
      mid = (low + high) // 2
      if A[mid] == key: return mid
      if A[mid] < key: low = mid + 1
      else: high = mid - 1
  return -1
```

The array must be sorted. For [12, 23, 34, 44], key 23: mid = 1 gives A[1] = 23, found at index 1. Complexity O(log n), best O(1).

## Hashing

**Past KTU question:** Differentiate between hash tables and dictionaries.

A hash table is a concrete array-based implementation of a map using a hash function; a dictionary (map/associative array) is the abstract data type supporting key→value lookup, insert and delete. In Python, dict is a hash-table implementation; in general a dictionary may also be a tree map. A hash table gives O(1) average lookup but O(n) worst case and does not keep keys ordered; a balanced tree dictionary gives O(log n) and ordered operations.

**Past KTU question:** For a hash table of size 10 with h(k) = k % 10 and linear probing, insert 12, 18, 13, 2, 3, 23, 5, 15.

12 → 2; 18 → 8; 13 → 3; 2 → 2 occupied → 3 occupied → 4; 3 → 3 occupied → 4 occupied → 5; 23 → 3 occupied → 4, 5 occupied → 6; 5 → 5 → 6 → 7; 15 → 5 → 6 → 7 → 8 → 9. Final table indices: 2:12, 8:18, 3:13, 4:2, 5:3, 6:23, 7:5, 9:15. Clustering is the main weakness of linear probing; quadratic probing and chaining reduce it.

## Quick self-check

1. Space of an adjacency matrix? Answer: O(V²).
2. When is Dijkstra invalid? Answer: with negative edge weights.
3. Load factor of a hash table? Answer: number of stored keys divided by table size.
