# Graph Theory (MAT206) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module measures how robust a graph is (connectivity, cuts) and when it can be drawn in the plane without crossings (planarity). It covers cut sets and cut vertices, fundamental circuits relative to a spanning tree, Euler's formula for plane graphs, and geometric duality. Kuratowski's theorem gives an exact forbidden-subgraph characterization of planar graphs.

## Vertex and edge connectivity
A vertex cut is a set whose removal disconnects the graph (or leaves one vertex). The vertex connectivity $\kappa(G)$ is the minimum size of such a set; $\kappa(K_n)=n-1$. An edge cut is a set of edges whose removal disconnects the graph; the edge connectivity $\lambda(G)$ is its minimum size. A cut vertex is a single vertex whose removal increases the number of components; a bridge is a single edge of that kind.

Whitney's inequality: $\kappa(G)\le\lambda(G)\le\delta(G)$ (minimum degree).

**Exam tip:** Find $\delta(G)$ first; it bounds both connectivities and often settles small examples.

## Cut sets and fundamental circuits
A cut set is a minimal edge cut (no proper subset is a cut). Given a spanning tree $T$ of a connected graph, each non-tree edge $e$ determines a unique fundamental cycle: $e$ plus the tree path between its endpoints. Dually, each tree edge determines a fundamental cut set: that edge plus non-tree edges crossing the cut created by deleting it. The set of fundamental cycles forms a cycle basis of dimension $|E|-|V|+1$ (cyclomatic number).

## Planar graphs
A graph is planar if it can be drawn in a plane with no edge crossings. Such a drawing divides the plane into faces (regions), including the unbounded outer face.

Euler's theorem for a connected plane graph: $V-E+F=2$. Consequences for a simple connected planar graph with $V\ge3$: $E\le3V-6$; if bipartite, $E\le2V-4$. Hence $K_5$ and $K_{3,3}$ are non-planar.

Kuratowski's theorem (statement): a graph is planar if and only if it contains no subdivision of $K_5$ or $K_{3,3}$ (proof not required).

**Exam tip:** Use $E\le3V-6$ to prove non-planarity quickly; use Kuratowski only when the bound is inconclusive.

## Representations and geometric dual
Planar graphs can be represented by an embedding (rotation system of edges around each vertex), by face lists, or combinatorially via dual graphs. The geometric dual $G^*$ has one vertex per face of a planar embedding; each primal edge $e$ yields a dual edge $e^*$ joining the faces on its two sides. Properties: $G^{**}\cong G$ for connected plane graphs, and $|V(G^*)|=|F(G)|$, $|E(G^*)|=|E(G)|$. A graph is planar iff its dual is planar, and a plane graph is Eulerian iff its dual is bipartite.

## Quick self-check
1. A connected plane graph has 8 vertices and 12 edges. How many faces?
   - $F=2-V+E=2-8+12=6$.
2. Can a simple planar graph on 6 vertices have 13 edges?
   - No; $3V-6=12$, and $13>12$.
3. What is the dimension of the cycle space of a connected graph with 10 edges and 7 vertices?
   - $|E|-|V|+1=4$.
