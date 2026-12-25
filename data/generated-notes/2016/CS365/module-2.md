# Optimization Techniques (CS365) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module develops linear programming (LP): how to formulate a model, solve it graphically in two variables, and solve larger models with the simplex and Big M methods. It closes with duality, which gives a second way to interpret an LP optimum.

## Formulating a linear programming model
An LP has a linear objective, linear constraints and non-negative decision variables.

Ingredients: decision variables (what you choose), objective coefficients (profit or cost per unit), constraint coefficients (resource use per unit), right-hand sides (resource availability), and sign restrictions.

Example - product mix: maximise Z = 40x + 30y subject to 2x + y ≤ 100 (machine hours), x + 2y ≤ 80 (labour hours), x ≤ 40 (market limit), x, y ≥ 0.

**Past KTU question (LP formulation - handicraft worker):** let x = units of thread and y = units of patterns produced per day.
- maximise Z = 10x + 15y (her earnings; use 10x + 20y if the centre's selling profit is meant)
- x + y ≤ H (working hours per day)
- 10x + 15y ≥ 60 (she wants to earn at least $60)
- x − y ≤ 2 (thread spun exceeds thread consumed by at most 2 units)
- 15y − 10x ≤ 40 (earnings from knitting exceed earnings from spinning by at most $40)
- x, y ≥ 0

The exact constants in the original paper are partly illegible; the structure - a profit objective with resource, minimum-income and balance constraints - is what matters.

## Graphical method
Steps:
1. Plot each constraint as a straight line and shade the feasible side; the intersection is the feasible region.
2. Find every corner point (vertex).
3. Evaluate Z at each vertex.
4. Choose the best value. If the objective line is parallel to an edge, there are multiple optima; if the region is unbounded in the improving direction, the problem is unbounded.

Worked example: minimise Z = 3x + 2y subject to x + 2y ≤ 12, 2x + y ≥ 6, x, y ≥ 0. Vertices: (0, 6) → Z = 12; (3, 0) → Z = 9; (12, 0) → Z = 36. The minimum is Z = 9 at (3, 0).

**Past KTU question:** solve graphically min Z = 3x + 2y and min Z = 20x₁ + 40x₂. The method is always as above; check each corner and compare.

**Exam tip:** for a two-variable LP, always list all vertices in a table with their Z values - it is the easiest way to earn full marks.

## Simplex method
Standard form: maximise Z = cᵀx subject to Ax = b, x ≥ 0, with slack variables added to ≤ constraints.

Tableau steps:
1. Start from the basic feasible solution given by the slacks.
2. Entering variable: the most negative c_j − z_j (for maximisation).
3. Leaving variable: the minimum ratio b_i/a_ij among rows with a_ij > 0 (ratio test).
4. Pivot on that element and repeat until no c_j − z_j is negative.

Small example: maximise Z = 3x + 2y subject to x + y ≤ 4, x + 3y ≤ 6, x, y ≥ 0. Enter x (reduced cost 3); ratios 4/1 and 6/1 → x replaces the first slack. The tableau becomes Z = 12 − y − 3s₁ with x = 4, and no reduced cost is positive, so the optimum is x = 4, y = 0, Z = 12 (matching the corner (4, 0)).

**Past KTU question:** "Solve by Simplex method Max Z = 10x₁ + 15x₂ + 20x₃ subject to ..." Follow the same pivot rules; with three variables the tableau is larger but the logic is unchanged.

**Exam tip:** if no ratio is available (all a_ij ≤ 0 in the entering column), the LP is unbounded.

## Big M method
Used when constraints contain ≥ or = signs, because no slack basis is available. Surplus variables are subtracted and artificial variables are added; the artificials are penalised with −M (maximisation) or +M (minimisation), where M is very large.

Example (minimisation): min Z = 2x + 3y subject to x + y ≥ 10, x ≥ 4, y ≥ 2 becomes min Z = 2x + 3y + M a₁ + M a₂ + M a₃ with x + y − s₁ + a₁ = 10, x − s₂ + a₂ = 4, y − s₃ + a₃ = 2.

Diagnosis: if an artificial variable remains positive in the final tableau, the LP is infeasible; if it stays in the basis at zero, that constraint is redundant.

**Past KTU question:** "Solve the LPP using Big M method: min Z = 3x + 4y + 5z subject to ..." Apply the standard simplex with the M-penalised objective.

## Duality and interpretation
Every LP (the primal) has a dual obtained by transposing the coefficient matrix and swapping objective and right-hand side. Weak duality says cᵀx ≤ bᵀy for feasible x and y; strong duality says the two optima are equal. The dual variables are shadow prices - the marginal value of one more unit of each resource - and complementary slackness links binding constraints to positive dual prices.

## Quick self-check
1. **What are the components of an LP model?** Answer: decision variables, linear objective, linear constraints and non-negativity restrictions.
2. **When does the graphical method give multiple optima?** Answer: when the objective line is parallel to an edge of the feasible region containing optimal vertices.
3. **What does a positive artificial variable at the Big M optimum indicate?** Answer: the LP is infeasible.
