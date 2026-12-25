# Foundations of Artificial Intelligence (PCAIT302) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers problem solving by searching: problem formulation, uninformed search strategies, heuristic functions and informed search with Greedy, A* and AO*.

## Problem-solving agents and searching for solutions
A problem-solving agent formulates a goal, then a problem, then searches for a solution and executes it.
- A problem is defined by an initial state, actions (successor function), goal test and path cost.
- A solution is a sequence of actions from the initial state to a goal; an optimal solution has the lowest path cost.
- The state space is the set of all reachable states; the search tree unfolds it.
- Search evaluation: completeness, optimality, time complexity and space complexity, with b (branching factor), d (depth of the shallowest goal) and m (maximum depth).

## Uninformed search strategies
- Breadth-first search: expands the shallowest node, uses a FIFO queue. Complete when b is finite; optimal when all step costs are equal. Time and space O(b^d) - space is the limiting factor.
- Uniform-cost search: expands the node with the lowest path cost g(n), using a priority queue. Complete and optimal for non-negative step costs.
- Depth-first search: expands the deepest node, uses a LIFO stack. Space O(bm), but not complete in infinite spaces and not optimal.
- Depth-limited search: DFS with a depth limit l - complete if l ≥ d, but not optimal.
- Iterative deepening DFS: repeated depth-limited searches with growing limits; combines BFS completeness at DFS space cost O(bd), with repeated work overhead.

**Exam tip:** Compare strategies in a table of completeness/optimality/time/space - the most common question in this module.

## Heuristic functions
A heuristic h(n) estimates the cost from node n to the goal. It is admissible if it never overestimates, and consistent if h(n) ≤ c(n, a, n′) + h(n′).
- Example: straight-line distance for the Romania map problem; misplaced tiles and Manhattan distance for the 8-puzzle.
- A better heuristic dominates a weaker one and expands fewer nodes.

## Informed search strategies
- Greedy best-first search: expands the node with the lowest h(n); fast but not complete (can loop) and not optimal.
- A* search: expands the node with the lowest f(n) = g(n) + h(n). With an admissible heuristic it is optimal for tree search; with a consistent heuristic it is optimal and graph-search safe.
- AO* search: for AND-OR graphs, it finds an optimal solution (conditional plan) by backing up costs and marking the best sub-graph. It does not need to explore both branches of every OR node.

## Quick self-check
1. When is BFS optimal? - When all step costs are equal.
2. What makes a heuristic admissible? - It never overestimates the true cost to the goal.
3. What does A* minimise? - f(n) = g(n) + h(n), the estimated total cost of a solution through n.
