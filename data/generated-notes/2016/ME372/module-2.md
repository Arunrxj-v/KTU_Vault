# Operations Research (ME372) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
The transportation and assignment problems are special linear-programming models with wide practical use. This module covers their formulation, initial solution methods, optimality tests, the Hungarian algorithm and the travelling salesman problem.

## Transportation problem formulation
- Sources have supply ai, destinations have demand bj, and cij is the unit transport cost.
- Decision variable xij is the quantity shipped from source i to destination j.
- Minimise z = ΣΣ cij xij subject to Σj xij = ai and Σi xij = bj, xij ≥ 0.
- If total supply exceeds demand, add a dummy destination (and vice versa).

## Initial basic feasible solutions
- North-west corner rule: start at the top-left cell and allocate as much as possible, moving right or down.
- Least-cost method: allocate to the cheapest available cell first.
- Vogel's approximation method (VAM): use row and column penalties (difference between the two cheapest costs) and fill the highest-penalty row/column first.
- VAM usually gives the best starting solution, reducing later iterations.

## Optimality tests: stepping stone and MODI
- Stepping-stone: for an unused cell, trace a closed loop with alternating + and − signs through occupied cells; if the net cost change is negative, improve the solution.
- MODI (u–v) method: for occupied cells solve ui + vj = cij; opportunity cost Δij = cij − (ui + vj); enter the most negative cell.
- A basic feasible solution needs m + n − 1 occupied cells; otherwise the solution is degenerate.
**Exam tip:** Show the loop or the u, v values clearly; allocate a zero to a cell if the solution is degenerate.

## Assignment problem and Hungarian algorithm
- Assign n people to n jobs, one-to-one, to minimise total cost; it is a transportation problem with unit supply and demand.
- Hungarian steps: subtract row minima; subtract column minima; cover zeros with minimum lines; if lines < n, subtract the smallest uncovered element and add it to covered intersections; repeat.
- Variants: maximisation (convert to opportunity loss), unbalanced (add dummy rows/columns), and forbidden assignments (use a large cost M).

## Travelling salesman problem
- Find the shortest closed tour that visits every city once.
- It is an assignment problem plus the no-subtour condition.
- Exact methods: branch and bound, cutting planes; practical heuristics: nearest neighbour, 2-opt and 3-opt.
**Exam tip:** State that TSP is an extension of assignment; solve small cases by branch and bound and larger ones heuristically.

## Quick self-check
1. When is a transportation problem balanced? → When total supply equals total demand.
2. Which method usually gives the best initial transportation solution? → Vogel's approximation method.
3. How many occupied cells are needed for a non-degenerate solution? → m + n − 1.
