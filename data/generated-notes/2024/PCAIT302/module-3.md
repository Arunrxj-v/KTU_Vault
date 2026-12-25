# Foundations of Artificial Intelligence (PCAIT302) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers two classical AI problem families: adversarial search in games (minimax and alpha-beta pruning) and constraint satisfaction problems (constraint propagation, inference and backtracking search).

## Adversarial search: games
A game is defined by the initial state, players, actions, result, terminal test and utility function (payoff). Two-player zero-sum games with perfect information are the standard model.
- Optimal decisions are found by searching the game tree and backing up values.
- In games, search is limited: the tree is too large, so evaluation functions and depth limits are used.
- A good evaluation function is an estimate of the utility of a position and should correlate with the chance of winning.

## Minimax algorithm
- MAX chooses the maximum backed-up value; MIN chooses the minimum, assuming both play optimally.
- Values propagate up from terminal states: the minimax value of a node is the best outcome MAX can guarantee.
- Time is O(b^m) and space O(bm) for depth m - exponential, hence pruning and depth limits.
**Exam tip:** Work a small tree bottom-up and show the values at every internal node.

## Alpha-beta pruning
Alpha is the best value found so far on the MAX path; beta is the best on the MIN path. A branch is pruned when alpha ≥ beta - it cannot affect the final decision.
- Pruning does not change the minimax result; it only skips irrelevant branches.
- With good move ordering the effective depth roughly doubles, O(b^(m/2)); worst case is no gain.
- Move ordering (e.g. trying best moves first) maximises pruning.

## Constraint satisfaction problems (CSPs)
A CSP has variables, domains and constraints; a solution assigns every variable a value satisfying all constraints. Examples: map colouring, n-queens, sudoku, scheduling.
- A state is a partial assignment; the search considers assignments consistent with the constraints.

## Constraint propagation and inference
- Node consistency: unary constraint on a variable's domain.
- Arc consistency (AC-3): for every arc X → Y, each value of X must have a compatible value of Y; remove values with no support.
- Forward checking: after assigning a variable, prune the domains of its neighbours.
- Inference interleaves with search and cuts the branching factor, but is not a complete search by itself.

## Backtracking search for CSPs
Backtracking is depth-first search over assignments choosing one variable at a time and undoing an assignment when it violates a constraint.
- Variable ordering heuristics: minimum remaining values (MRV), degree heuristic as tie-breaker.
- Value ordering: least constraining value.
- Forward checking plus MRV often gives large speed-ups.
- Local search (min-conflicts) is an alternative for large CSPs such as n-queens.

## Quick self-check
1. What does alpha-beta pruning guarantee? - The same minimax decision, with fewer nodes examined.
2. What is arc consistency? - Every value of a variable has some compatible value in each adjacent variable's domain.
3. Which heuristic picks the next variable in backtracking? - Minimum remaining values.
