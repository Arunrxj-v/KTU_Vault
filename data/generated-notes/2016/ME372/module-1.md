# Operations Research (ME372) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
Operations research applies mathematical models to decision making. This module introduces OR models and applications, linear programming formulation, the graphical and simplex methods, the Big-M and two-phase methods, and duality.

## Basics of operations research: models and applications
- OR uses scientific and mathematical methods to help managers make better decisions.
- Models may be deterministic or stochastic, linear or nonlinear, static or dynamic.
- Applications include production planning, transportation, resource allocation, inventory, queuing, finance, health care and defence.

## Linear programming formulation
- Identify decision variables, the objective function, constraints and non-negativity conditions.
- Standard form: maximise z = cᵀx subject to Ax ≤ b, x ≥ 0.
- Example: a product-mix problem with limited machine hours, where each product consumes hours of several machines and earns a known profit.

## Graphical method
- Suitable for two decision variables: plot each constraint as a line, shade the feasible region, and draw an iso-profit line.
- The optimum lies at a corner point of the feasible region.
- Evaluate the objective at every corner point to confirm the best solution.

## Simplex method
- Convert to standard form with slack variables and build a tableau.
- Entering variable: the most negative reduced cost (maximisation); leaving variable: minimum positive ratio test.
- Pivot and repeat until no reduced cost is negative.
- Detect unboundedness, degeneracy and multiple optima from the tableau.

## Big-M and two-phase methods
- Used when constraints are ≥ or = and a starting basis needs artificial variables.
- Big-M: add artificial variables with a large penalty ±M in the objective.
- Two-phase: phase 1 minimises the sum of artificial variables to get a feasible basis; phase 2 optimises the original objective.

## Duality
- Every LP has a dual: a primal maximisation with ≤ constraints becomes a dual minimisation with ≥ constraints.
- Primal: max z = cᵀx, Ax ≤ b, x ≥ 0 → Dual: min w = bᵀy, Aᵀy ≥ c, y ≥ 0.
- Dual variables are shadow prices; weak duality gives z ≤ w, strong duality gives z* = w*.
- Complementary slackness links positive primal variables to tight dual constraints.
**Exam tip:** Construct the dual from a table: constraints ↔ dual variables, objective coefficients ↔ right-hand side.

## Quick self-check
1. State the standard form of a maximisation LP. → max z = cᵀx subject to Ax ≤ b, x ≥ 0.
2. When is the graphical method used? → For problems with two decision variables.
3. What is a shadow price? → The change in the optimal objective per unit increase in a constraint's right-hand side (the dual variable).
