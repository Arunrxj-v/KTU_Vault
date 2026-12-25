# Optimization Techniques (CS365) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers network-structured optimization: transportation and assignment models with their special algorithms, maximum flow in networks, and shortest-path methods. These are all special cases of LP whose structure permits much faster solution than the general simplex method.

## Transportation problem
A homogeneous product is shipped from m sources (supplies s_i) to n destinations (demands d_j) at unit cost c_ij; minimise ΣΣ c_ij x_ij.

- Balanced when Σs_i = Σd_j; otherwise add a dummy source or destination with zero cost.
- A basic feasible solution has at most m + n − 1 positive allocations.

**North-west corner method (NWC):** start at the top-left cell, allocate min(supply, demand), cross out the exhausted row or column, and move right or down. It is simple but ignores costs, so it usually gives a poor starting solution.

**Past KTU question:** "Find an initial basic feasible solution to the transportation problem using north-west corner method."

**Vogel's approximation method (VAM):** for each row and column compute the penalty = (second-lowest cost − lowest cost); allocate as much as possible to the lowest-cost cell in the row or column with the largest penalty; repeat until done. It accounts for costs and usually gives a near-optimal start.

**Past KTU question:** "Find an initial basic feasible solution using Vogel's Approximation Method."

**Degeneracy:** the number of positive allocations is fewer than m + n − 1 (a row and a column are satisfied simultaneously). It can break the MODI/stepping-stone improvement procedure. Remedy: assign an allocation of zero (ε) to an independent empty cell so the basis has m + n − 1 cells.

**Past KTU question:** "What is meant by degeneracy in Transportation Problem?"

## Assignment problem
Assign n jobs to n machines one-to-one, minimising total cost c_ij with binary x_ij. It is the transportation problem with all supplies and demands equal to one.

**Past KTU question:** "What is an assignment problem? Can it be considered a special case of a transportation problem? If yes, why do we prefer to solve it by an algorithm other than the transportation algorithm?" It is a special case (unit supplies and demands, integer solutions), but the Hungarian method exploits this structure: it is much faster and avoids the degeneracy that the transportation simplex suffers when every allocation is 1.

**Hungarian method steps:**
1. Subtract the smallest element of each row from that row.
2. Subtract the smallest element of each column from that column.
3. Cover all zeros with the minimum number of lines.
4. If the number of lines equals n, an optimal assignment exists at the zeros; otherwise subtract the smallest uncovered element from uncovered entries and add it to doubly covered ones, then repeat.

**Past KTU question:** "Solve the assignment problem using Hungarian Method" (a 4×4 cost matrix).

**Past KTU question (five workers, six machines):** with more machines than workers, add a dummy worker row of zeros to make the matrix square, apply the Hungarian method, then compare the optimal cost with and without the sixth machine to decide whether it replaces an existing one.

## Maximum flow
A network has a source s, a sink t, and arcs with capacities. A flow respects capacity and conservation at every intermediate node; the value is the net flow out of s. The max-flow min-cut theorem states that the maximum flow equals the capacity of the minimum cut separating s from t.

**Ford-Fulkerson / augmenting path method:**
1. Start with zero flow.
2. Find an augmenting path from s to t in the residual network (forward arcs with spare capacity, backward arcs with positive flow).
3. Push the bottleneck capacity along it.
4. Repeat until no augmenting path remains; the flow is then maximum and the reachable set from s defines the minimum cut.

**Past KTU question:** "Determine the maximum flow from Node A to Node B" and "Find the maximum flow in the given graph." BFS for the augmenting path gives the Edmonds-Karp variant, which has polynomial running time.

## Shortest path
**Dijkstra's algorithm** (non-negative lengths):
1. Set distance(source) = 0 and all others ∞; all nodes unvisited.
2. Select the unvisited node with the smallest distance.
3. Relax each outgoing edge: if d(u) + w(u,v) < d(v), update d(v) and its predecessor.
4. Mark u visited and repeat until the target is settled (or all nodes are).

Complexity is O(V²) with an array or O(E log V) with a priority queue.

**Past KTU question:** "State the steps in Dijkstra's Algorithm" and "Determine the shortest route from city 1 to each of the remaining four cities."

**Floyd-Warshall algorithm** (all pairs, handles directed arcs):
d_ij^(k) = min(d_ij^(k−1), d_ik^(k−1) + d_kj^(k−1)), initialised with arc lengths (∞ where no arc exists, 0 on the diagonal). It runs in O(n³), works with negative weights as long as there is no negative cycle, and gives every shortest route at once.

**Past KTU question:** "Apply Floyd's Algorithm to find the shortest route between every two nodes; arc (3,5) is directional so no traffic is allowed from 5 to 3." Initialise that arc as a one-way entry and run the triple loop.

**Exam tip:** use Dijkstra for one source with non-negative weights, Floyd for all pairs or when negative arcs appear.

## Quick self-check
1. **How many basic allocations should a non-degenerate transportation solution have?** Answer: m + n − 1.
2. **Why is the Hungarian method preferred for assignment problems?** Answer: it exploits the unit-supply structure and is faster than the transportation simplex.
3. **Which algorithm finds all-pairs shortest paths and what is its complexity?** Answer: Floyd-Warshall, O(n³).
