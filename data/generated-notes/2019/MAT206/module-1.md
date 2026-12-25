# Graph Theory (MAT206) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module lays the vocabulary of graph theory: what a graph is, how vertices and edges relate, and how to describe movement through a graph. It also introduces the classification of graphs (finite, infinite, bipartite, null) and the idea of structural equivalence through isomorphism. These definitions are used in every later module, so precision with terminology matters more here than computation.

## Basic definitions and applications
A graph $G=(V,E)$ consists of a non-empty set $V$ of vertices and a set $E$ of edges, each edge joining a pair of vertices. An edge with the same endpoint twice is a loop; two edges joining the same pair are parallel edges. A graph without loops or parallel edges is simple.

Key points:
- An edge $e=\{u,v\}$ is incident with $u$ and $v$, and $u$, $v$ are adjacent.
- Graphs model road networks, circuits, social relations, scheduling conflicts, and state transitions.
- A graph with a finite vertex and edge set is finite; otherwise it is infinite.
- A bipartite graph has $V=V_1 \cup V_2$ with every edge joining $V_1$ to $V_2$ (e.g. a $K_{3,3}$).

**Exam tip:** Be able to draw a graph from a word description and to state whether it is simple or bipartite.

## Incidence and degree
The degree $d(v)$ is the number of edges incident with $v$, a loop counting twice. The handshaking theorem states $\sum_{v\in V} d(v)=2|E|$, so the number of odd-degree vertices is always even.

- A vertex of degree 0 is isolated.
- A vertex of degree 1 is pendant (a leaf).
- The graph with no vertices (or no edges, depending on convention) is the null graph.
- A graph is $k$-regular if every vertex has degree $k$.

**Exam tip:** The handshaking theorem is the standard tool for "prove no such graph exists" questions.

## Walks, paths, circuits and components
A walk is a sequence $v_0 e_1 v_1 \dots e_k v_k$. A trail repeats no edge; a path repeats no vertex; a closed path is a circuit. A graph is connected if a path joins every pair of vertices; otherwise it splits into connected components. A disconnected graph has at least two components.

## Isomorphism and subgraphs
Two graphs $G$ and $H$ are isomorphic if a bijection $f:V(G)\to V(H)$ preserves adjacency, i.e. $uv\in E(G) \iff f(u)f(v)\in E(H)$. Isomorphic graphs have the same degree sequence, order, size, and cycle structure, but these invariants are necessary, not sufficient. A subgraph is obtained by deleting vertices and/or edges; an induced subgraph keeps all edges among a chosen vertex set.

**Exam tip:** To disprove isomorphism, find an invariant that differs (degree sequence is usually fastest).

## Quick self-check
1. Can a simple graph have exactly three vertices of odd degree?
   - No; the number of odd-degree vertices must be even.
2. What is the degree sum of a graph with 7 edges?
   - 14, by the handshaking theorem.
3. Is every path a walk?
   - Yes; a path is a walk with no repeated vertices, so every path is a walk (the converse fails).
