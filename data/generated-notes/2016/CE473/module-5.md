# Advanced Computational Techniques and Optimization (CE473) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Linear programming (LP) optimises a linear objective subject to linear constraints and is widely used in resource allocation, transportation and production planning. This module covers formulation, standard form, the simplex method, duality and special LP models.

## Formulation of an LP
A typical problem: a company produces AM radios (2 h each, profit Rs. 40) and AM-FM radios (3 h each, profit Rs. 80) in a 48 h/week plant, with market limits of 15 AM and 10 AM-FM radios.

Maximise Z = 40x1 + 80x2
subject to 2x1 + 3x2 ≤ 48; x1 ≤ 15; x2 ≤ 10; x1, x2 ≥ 0.

The optimum is at a corner of the feasible region: (15, 6) gives Z = 1080 (or check all corners). The simplex method confirms it.

**Past KTU question:** Formulate and solve the production-mix linear programming model (ABC company radios) by the simplex method.

**Exam tip:** define the decision variables first, then write the objective, then each resource constraint, then non-negativity. Include a corner-point check.

## Definitions
- **Solution:** any assignment of values to the variables.
- **Feasible solution:** a solution satisfying all constraints.
- **Basic feasible solution (BFS):** a feasible solution with the non-basic variables set to zero, obtained from the constraint equations by setting n - m variables to zero.
- **Optimal solution:** the feasible solution that maximises or minimises the objective.
- **Slack variable:** added to a ≤ constraint to convert it to equality.
- **Surplus variable:** subtracted from a ≥ constraint.
- **Artificial variable:** added to get an initial basis in = and ≥ constraints (Big-M or two-phase method).

**Past KTU question:** Explain solution, feasible solution, and basic feasible solution of a LPP.
**Past KTU question:** Define slack variable, surplus variable, and artificial variables.

## Standard form
An LP is in standard form when all constraints are equations, all variables are non-negative, and the objective is to be maximised (or minimised uniformly).

Example: Maximise Z = 3x1 + 5x2 + 7x3 subject to 6x1 - 4x2 ≤ 5; 3x1 + 2x2 + 5x3 ≥ 11; 4x1 + 3x2 ≤ 2; x1, x2 ≥ 0.

Standard form: add slack to ≤ rows, subtract surplus and add artificial to ≥ rows:
6x1 - 4x2 + s1 = 5
3x1 + 2x2 + 5x3 - s2 + A1 = 11
4x1 + 3x2 + s3 = 2
Maximise 3x1 + 5x2 + 7x3 - M A1 (Big-M).

**Past KTU question:** Convert the following LPP to standard form.

## Simplex method
Steps:
1. Convert to standard form and find an initial BFS.
2. Compute the net evaluation (Zj - Cj) row.
3. If all Zj - Cj ≥ 0 for maximisation, the solution is optimal.
4. Otherwise enter the most negative variable and apply the minimum-ratio test to leave.
5. Pivot and repeat.

Example: maximise z = x1 + x2 + 3x3 subject to x1 + 2x2 + x3 ≤ 3; 2x1 + x2 + 2x3 ≤ 2; x1, x2, x3 ≥ 0. After pivoting, the optimum is at x3 = 1, z = 3 (verify by tableaux).

**Past KTU question:** Using simplex method solve the LPP: Maximize z = x1 + x2 + 3x3 subject to x1 + 2x2 + x3 ≤ 3; 2x1 + x2 + 2x3 ≤ 2; x1, x2, x3 ≥ 0.

Key points: degeneracy, unboundedness and multiple optima are detected from the tableau.

## Duality
Every LP (the primal) has a dual: maximise ↔ minimise, constraint matrix transposed, RHS becomes the objective coefficients, and ≤ constraints correspond to non-negative dual variables.

Example primal: Minimise z = 2x1 + 3x2 + 4x3 subject to 2x1 + 3x2 + 5x3 ≥ 2; 3x1 + x2 + 7x3 = 3; -x1 + 4x2 + 6x3 ≤ 5; x1, x2 ≥ 0, x3 unrestricted.

Dual: Maximise w = 2y1 + 3y2 + 5y3 subject to 2y1 + 3y2 - y3 ≤ 2; 3y1 + y2 + 4y3 ≤ 3; 5y1 + 7y2 + 6y3 = 4; y1, y3 ≥ 0, y2 unrestricted.

**Past KTU question:** Write the dual of the given LPP.

Key point: strong duality - optimal primal and dual objectives are equal, and dual variables are shadow prices.

## Transportation and assignment models
- **Transportation:** minimise the cost of moving goods from sources to destinations; initial solutions from the northwest-corner, least-cost or Vogel method, improved by the MODI (u-v) method.
- **Assignment:** a one-to-one special case solved by the Hungarian method.

## Quick self-check
1. What is a basic feasible solution?
   - A feasible solution in which n - m variables are zero, corresponding to a vertex of the feasible region.
2. Why is an artificial variable needed?
   - To provide an initial basis when constraints are equalities or ≥ inequalities.
3. State the primal-dual relationship.
   - The dual swaps objective and RHS, transposes the constraint matrix, and at optimum the objectives are equal.
