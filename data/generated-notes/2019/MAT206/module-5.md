# Graph Theory (MAT206) - Module 5
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module turns graphs into matrices so that algorithms and proofs can work algebraically, then studies vertex colouring: the minimum number of colours needed, the chromatic polynomial, and greedy heuristics. It closes with matchings and coverings and the classic four- and five-colour problems.

## Matrix representations
Let $G$ have $n$ vertices and $m$ edges.
- Adjacency matrix $A$ ($n\times n$): $a_{ij}=1$ if $ij\in E$, else 0 (entry $k$ for $k$ parallel edges; loops on the diagonal). For simple graphs it is symmetric with zero diagonal, and $(A^k)_{ij}$ counts walks of length $k$ from $i$ to $j$.
- Incidence matrix $B$ ($n\times m$): $b_{ij}=1$ if vertex $i$ is incident with edge $j$, 0 otherwise (loops need special handling). Each column has exactly two 1s for an ordinary edge.
- Circuit matrix: rows are circuits, columns are edges, entries 1 when the circuit uses the edge.
- Path matrix: rows are paths between a chosen pair of vertices, columns are edges.

**Exam tip:** For a tree, the incidence matrix has $n-1$ columns and rank $n-1$; rank arguments are common in exams.

## Vertex colouring basics
A proper vertex colouring assigns colours so that adjacent vertices differ. The chromatic number $\chi(G)$ is the least number of colours needed. Examples: $\chi(K_n)=n$, $\chi(C_n)=2$ for even $n$ and $3$ for odd $n$, $\chi(\text{bipartite})\le2$, and $\chi(G)\ge\omega(G)$ (clique number). Brooks' theorem: $\chi(G)\le\Delta(G)$ unless $G$ is complete or an odd cycle.

## Chromatic polynomial
The chromatic polynomial $P(G,k)$ counts proper colourings with $k$ colours. For a tree on $n$ vertices, $P=k(k-1)^{n-1}$; for $K_n$, $P=k(k-1)\cdots(k-n+1)$. The deletion-contraction recurrence is $P(G,k)=P(G-e,k)-P(G\cdot e,k)$, and $\chi(G)$ is the smallest positive $k$ with $P(G,k)>0$. Coefficients alternate in sign and the degree equals $|V|$.

**Exam tip:** Compute $P$ for small graphs by recurrence, then read $\chi$ off as the first positive integer root.

## Matchings and coverings
A matching is a set of pairwise non-adjacent edges; it is maximum if no larger matching exists and perfect if it covers every vertex. A vertex cover is a vertex set touching every edge; an edge cover covers every vertex with edges. In bipartite graphs, Kőnig's theorem gives maximum matching size = minimum vertex cover size. A maximum matching has size at most $\lfloor n/2 \rfloor$.

## Four and five colour problems
The four-colour theorem states every planar graph is 4-colourable. The five-colour theorem is the classical proof that every planar graph is 5-colourable, using Euler's bound to show a planar graph has a vertex of degree at most 5 and induction. The four-colour statement was proved with computer assistance; the five-colour proof is the standard examinable argument.

## Greedy colouring
Order the vertices $v_1,\dots,v_n$; give each vertex the smallest colour not used by its already-coloured neighbours. The greedy algorithm uses at most $\Delta+1$ colours, but the order matters (Welsh-Powell orders vertices by decreasing degree for better results).

**Exam tip:** Greedy is a heuristic, not guaranteed optimal; a bad order can waste colours.

## Quick self-check
1. What is $\chi(C_5)$?
   - 3, since an odd cycle needs three colours.
2. How many proper 2-colourings does a path on 4 vertices have?
   - $2\cdot1^3=2$ with the chromatic polynomial $k(k-1)^3$ evaluated at $k=2$.
3. State the relationship between maximum matching and minimum vertex cover in bipartite graphs.
   - They are equal in size (Kőnig's theorem).
