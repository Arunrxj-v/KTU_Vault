# Graph Theory (MAT206) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module studies graphs that can be traversed in one sweep (Eulerian), graphs that visit every vertex exactly once (Hamiltonian), and the directed graph models that arise in relations and routing. It also covers standard graph operations and Fleury's algorithm, which constructs an Euler tour without lifting the pen. The Travelling Salesman Problem connects Hamiltonian circuits to optimization.

## Euler graphs
An Euler line (Euler circuit) is a closed trail containing every edge exactly once; a graph possessing one is Eulerian. An Euler path is an open trail using every edge once.

Euler's theorem: a connected graph is Eulerian if and only if every vertex has even degree. It has an Euler path (but no circuit) if and only if exactly two vertices have odd degree; the path must start and end at those vertices.

**Exam tip:** Check connectivity first, then parity of degrees. "All degrees even" alone is not enough if the graph is disconnected.

## Operations on graphs
Given graphs $G_1$ and $G_2$:
- Union $G_1\cup G_2$: vertex and edge sets are the unions.
- Intersection $G_1\cap G_2$: common vertices and edges.
- Ring sum $G_1\oplus G_2$: edges in exactly one of the graphs.
- Edge deletion $G-e$ and vertex deletion $G-v$ (remove the vertex and its incident edges).
- Complement $\bar G$: same vertices, edges exactly those missing from $G$.
- Fusion: identify two vertices into one.

**Exam tip:** Remember that $\bar G$ has $\binom{n}{2}-|E|$ edges for a simple graph.

## Fleury's algorithm
To construct an Euler circuit in an Eulerian graph:
1. Start at any vertex (for an Euler path, start at an odd-degree vertex).
2. At each step, choose an incident edge whose removal does not disconnect the remaining non-isolated edges, unless there is no alternative.
3. Delete the chosen edge and move to the next vertex; stop when all edges are used.

The "avoid a bridge unless forced" rule is what makes the algorithm correct.

## Hamiltonian graphs
A Hamiltonian path visits every vertex exactly once; a Hamiltonian circuit returns to the start. Dirac's theorem: if $G$ is simple with $n\ge3$ and $\delta(G)\ge n/2$, then $G$ is Hamiltonian. Ore's theorem: if $d(u)+d(v)\ge n$ for every pair of non-adjacent $u,v$, then $G$ is Hamiltonian.

The Travelling Salesman Problem (TSP) asks for a minimum-weight Hamiltonian circuit in a weighted complete graph. It is NP-hard in general, so practical solutions use heuristics (nearest neighbour, 2-opt) or exact methods for small instances.

**Exam tip:** No simple necessary-and-sufficient condition for Hamiltonicity is known; use Dirac/Ore to prove existence and degree arguments or cut vertices to disprove it.

## Directed graphs
A digraph has ordered pairs (arcs). Types include symmetric (both $u\to v$ and $v\to u$ for every arc), asymmetric (at most one direction), and tournament (exactly one direction for every pair). Every digraph corresponds to a binary relation on its vertex set: an arc $u\to v$ means $uRv$, and reflexivity, symmetry, and transitivity correspond to loops, symmetric arcs, and transitive arcs. A directed path respects arc direction; a directed graph is strongly connected when a directed path joins every ordered pair, and weakly connected when the underlying undirected graph is connected.

## Quick self-check
1. Is a graph with all even degrees always Eulerian?
   - Only if every non-isolated vertex lies in one connected component.
2. Which theorem guarantees a Hamiltonian circuit from a minimum degree condition?
   - Dirac's theorem ($\delta(G)\ge n/2$ for $n\ge3$).
3. In Fleury's algorithm, which edge should be avoided?
   - A bridge of the remaining graph, unless no other edge is available.
