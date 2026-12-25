# Introduction to Artificial Intelligence (AIT307) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers search strategies for solving problems: uninformed search (BFS, DFS), heuristic search (hill climbing, A*), problem reduction, and adversarial search with minimax, alpha-beta pruning and evaluation functions.

## Uninformed Search: BFS and DFS
- Uninformed (blind) search uses only the problem definition, with no heuristic estimate.
- Breadth-first search expands the shallowest node: complete when branching is finite, optimal for unit step costs; time and space are O(b^d) (frontier is a FIFO queue), so memory is the main limit.
- Depth-first search expands the deepest node: space O(bm), not optimal and may not terminate in infinite spaces; the frontier is a LIFO stack.
- Variants: uniform-cost search (priority by path cost), depth-limited search and iterative deepening (combines DFS memory with BFS-like completeness).

## Heuristic Search: Hill Climbing and A*
- A heuristic h(n) estimates the cost from n to the goal; informed search uses it.
- Hill climbing moves to a better neighbour: simple and memory-light, but can get stuck at local maxima, plateaus and ridges; variants include random restart and stochastic hill climbing.
- A* evaluates f(n) = g(n) + h(n), where g is the cost so far; it is complete and optimal with an admissible heuristic (never overestimating), and with a consistent heuristic no node needs reopening.
- Examples: the 8-puzzle with Manhattan distance, and route finding with straight-line distance.

## Problem Reduction
- Problem reduction decomposes a problem into subproblems whose solutions are combined, represented as an AND-OR graph (e.g. Tower of Hanoi, symbolic integration).
- Search returns a solution subtree rather than a single path; cost depends on AND (all children) and OR (one child) semantics.

## Adversarial Search and Game Theory
- Adversarial search plans against an opponent in competitive multi-agent environments.
- A game is formulated with initial state, players, actions, result function, terminal test and utility function.
- Zero-sum games: one player's gain is the other's loss; the game tree alternates MAX and MIN levels.

## Minimax Algorithm
- Minimax computes the optimal strategy assuming the opponent also plays optimally: MAX picks the maximum value and MIN the minimum.
- Values propagate from terminal utilities up the tree; time is O(b^m) and space O(bm) for depth m.
- Example: tic-tac-toe with utilities +1, 0, −1 for win, draw and loss.

## Challenges in Multiplayer Games and Game Playing
- With more than two players, each has its own utility, so the simple zero-sum minimax does not apply and coalition effects appear.
- Other challenges: enormous state spaces, chance (dice), imperfect information, real-time constraints and evaluation uncertainty.
- Practical systems combine depth limits with evaluation functions.

## Alpha-Beta Pruning
- Alpha-beta pruning discards branches that cannot influence the result: α is the best value MAX can guarantee so far, β the best MIN can guarantee.
- Prune when β ≤ α; the result is identical to minimax.
- Best case is O(b^(m/2)) with good move ordering; move ordering and iterative deepening improve pruning.

## Evaluation Functions and Heuristics
- Evaluation functions estimate the utility of non-terminal states, usually as weighted features (material, mobility, positional terms).
- They should be fast, normalized and well correlated with the chance of winning.
- Heuristics in games guide move ordering and search cutoff, trading optimality for speed.

## Quick self-check
1. Why is BFS memory-hungry? It stores the whole frontier, which grows exponentially with depth.
2. What condition makes A* optimal? An admissible (and ideally consistent) heuristic.
3. What does alpha-beta pruning change about minimax's result? Nothing; it returns the same value but examines fewer nodes.
