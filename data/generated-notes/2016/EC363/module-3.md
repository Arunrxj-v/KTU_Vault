# OPTIMIZATION TECHNIQUES (EC363) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module moves from network models - minimum spanning trees and shortest paths - to numerical search methods for nonlinear functions. You should be able to trace Prim's and Dijkstra's algorithms on a graph and to explain/apply Fibonacci search, Newton-Raphson, Hooke-Jeeves and steepest descent.

## Minimum Spanning Tree - Prim's Algorithm
A spanning tree of a connected graph touches every vertex with no cycle; a minimum spanning tree (MST) minimizes total edge weight (e.g. minimum cable length or cost).
- Start from any vertex, add the cheapest edge connecting the current tree to an unvisited vertex, repeat until all vertices are included.
- Greedy choice is provably optimal for MSTs.
- Complexity O(V²) with an adjacency matrix, better with priority queues.
- **Exam tip:** show the tree after each addition - the steps carry marks.

## Shortest Path Problem - Dijkstra's Algorithm
Finds the shortest path from a source to all nodes when all edge weights are non-negative.
- Maintain a tentative distance d(v): set d(source) = 0, others = ∞.
- Repeatedly finalize the unvisited node with the smallest tentative distance, then relax its neighbours: if d(u) + w(u,v) < d(v), update d(v).
- Backtrack predecessors to recover the path.
- Fails with negative edge weights (use Bellman-Ford there).
- **Exam tip:** write a table of distances per iteration; it is the expected answer format.

## Fibonacci Search Method
A line-search technique for a unimodal function on a bracketed interval; it reduces the interval using Fibonacci numbers.
- Choose the number of function evaluations n; initial interval length L; the first two points sit at distances L·F(n-2)/F(n) and L·F(n-1)/F(n) from the ends.
- Each iteration keeps one existing point, so only one new evaluation is needed - the main advantage over equal-interval search.
- The reduction ratio approaches 1/φ ≈ 0.618, the same as golden-section search.
- Stop when the interval is below tolerance.

## Newton-Raphson Method
Uses first and second derivatives to locate a stationary point: x_{k+1} = x_k − f′(x_k)/f″(x_k).
- Quadratic convergence near the optimum, but it needs an analytic second derivative and a good starting point.
- It may diverge or converge to a maximum if f″ is not positive; guard by checking f″ > 0.
- **Exam tip:** show derivative expressions before substituting numbers.

## Hooke-Jeeves Pattern Search Method
A derivative-free direct-search method for unconstrained multivariable optimization.
- Exploratory move: probe ± step size along each coordinate direction, keeping improvements.
- Pattern move: jump from the current point in the direction of the accumulated improvement.
- If the pattern move fails, return to the last good point and shrink the step size; stop when steps fall below tolerance.
- Simple and robust, but can stall at a non-optimal ridge.

## Cauchy's (Steepest Descent) Method
Uses the negative gradient as the search direction: x_{k+1} = x_k − α_k ∇f(x_k), where α_k is found by a line search.
- The gradient gives the locally steepest decrease, but convergence is slow (zig-zagging) near elongated valleys.
- For a quadratic f = xᵀQx/2, the optimal step is α_k = (g_kᵀg_k)/(g_kᵀQg_k).
- Stop when ‖∇f‖ < ε.

## Quick self-check
1. Why does Dijkstra fail with negative edges? - It finalizes a node believing its distance cannot improve later, which negative edges can violate.
2. What is the reduction factor of Fibonacci search as n grows? - It tends to 0.618, the golden-section ratio.
3. What distinguishes a pattern move from an exploratory move in Hooke-Jeeves? - The exploratory move probes coordinate directions; the pattern move extrapolates along the direction of progress.
