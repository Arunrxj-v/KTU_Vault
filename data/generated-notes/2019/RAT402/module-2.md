# Ai And Machine Learning (RAT402) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers problem solving as search. It explains how a problem is represented as a state space and compares uninformed, informed and adversarial search strategies that underlie game playing and planning.

## Problem formulation and state space
A search problem is defined by the initial state, a set of actions, a transition model, a goal test and a path cost.

- The set of states reachable from the start forms the **state space**.
- A **solution** is a path from the initial state to a goal state; an **optimal** solution has minimum path cost.
- Formulation matters: a compact state representation keeps the search tractable.

**Exam tip:** For a puzzle question, always list the five components (initial state, actions, transitions, goal test, cost) before drawing the tree.

## Uninformed search
Uninformed (blind) strategies use only the information in the problem definition.

- **Breadth-first search** expands the shallowest node first; complete and optimal for unit costs, but memory grows exponentially with depth.
- **Depth-first search** expands the deepest node first; memory-light but not optimal and can loop without cycle checking.
- **Uniform-cost search** expands the node with the lowest path cost - Dijkstra's algorithm in disguise - and is optimal for non-negative costs.
- **Iterative deepening** combines DFS memory with BFS completeness by repeating depth-limited searches.

## Informed (heuristic) search
Informed search uses a heuristic estimate h(n) of the cost from node n to the goal.

- **Greedy best-first search** expands the lowest h(n); fast but not optimal.
- **A\*** expands the node with the lowest f(n) = g(n) + h(n), where g is the cost so far.
- A\* is optimal if h is **admissible** (never overestimates) and, for graph search, **consistent** (h(n) <= c(n, n') + h(n')).

**Exam tip:** Write the f = g + h table for each node in a small graph - A\* tracing questions are common.

## Adversarial search and games
Two-player games are searched with the **minimax** algorithm: MAX chooses the highest value, MIN the lowest.

- **Alpha-beta pruning** removes branches that cannot affect the result, giving the same answer as minimax with less work.
- Evaluation functions score non-terminal states when the full tree is too large.
- These ideas feed later into reinforcement learning and game-playing AI.

## Quick self-check
1. Why is BFS optimal only for unit step costs? - Because it expands by depth, so the first goal reached has fewest steps but not necessarily lowest cost when costs differ.
2. What property must a heuristic satisfy for A\* to be optimal? - Admissibility (and consistency for graph search).
3. What does alpha-beta pruning guarantee? - The same minimax value with fewer evaluated nodes.
