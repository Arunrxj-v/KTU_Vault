# OPTIMIZATION TECHNIQUES (EC363) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module treats linear programming (LP) - the most widely used optimization model - and game theory. You should be able to formulate an LP, solve small ones graphically, carry out simplex iterations, and solve two-person zero-sum games including mixed-strategy cases.

## Mathematical Formulation of Linear Programming Problems
A linear program optimizes a linear objective over linear constraints.
- Standard form: maximize z = cᵀx subject to Ax ≤ b, x ≥ 0 (or Ax = b with slack/surplus variables).
- Components: decision variables, objective function, technological coefficients, resource limits and non-negativity.
- Assumptions: proportionality, additivity, divisibility and certainty.
- Formulation steps: define variables, write the objective, write each restriction, add non-negativity.

## Graphical Method
For two variables, plot each constraint as a line, shade the feasible region, and evaluate z at corner points.
- Draw the objective line and slide it parallel to find the extreme point.
- Optimal solutions occur at a vertex; if the objective is parallel to a binding edge, infinitely many optima exist.
- **Exam tip:** always list corner coordinates and evaluate z at each - examiners give marks for the table.

## Simplex Method
The simplex algorithm moves between basic feasible solutions (BFs) along edges, improving z each time.
- Convert to standard form with slack variables; start from the slack basis.
- Compute the net evaluation row z_j - c_j; if all are ≥ 0 for a maximization (with the usual sign convention), the solution is optimal.
- Entering variable: most negative (or most positive, depending on convention) net evaluation; leaving variable: minimum ratio b_i / a_ik over a_ik > 0 (ratio test).
- Pivot on the intersection element and repeat; degeneracy can cause cycling.
- Special cases: unbounded solution (no positive ratio), alternative optima (zero net evaluation for a nonbasic variable), infeasibility (artificial variable in basis at positive level).
- **Exam tip:** practice one full tableau iteration - one arithmetic slip invalidates the answer.

## Linear Programming Applications
Typical uses include production-mix planning, transportation and assignment, blending, diet formulation, manpower scheduling and portfolio selection. Formulation is usually worth more marks than the arithmetic.

## Introduction to Game Theory
A two-person zero-sum game has conflict between two players where one's gain equals the other's loss.
- Payoff matrix: entry a_ij is the gain of the row player (maximizer).
- Saddle point exists when maximin value = minimax value; the corresponding entry is the value of the game and the strategies are pure.
- If no saddle point, players must randomize - mixed strategies.
- Solution approaches: algebraic method for 2×2, dominance to reduce the matrix, and graphical method for 2×n or m×2 games.
- **Exam tip:** check for a saddle point first - if it exists the game is solved instantly.

## Graphical Solution to Games with Mixed Strategy
For a 2×n game, plot the expected payoff of the row player against the probability p of choosing row strategy 1; the lower envelope's highest point gives the maximin value.
- For an m×2 game, plot against q for the column player and take the upper envelope's lowest point.
- Read off optimal probabilities from the intersection of active lines.
- The value v satisfies both players' expected payoffs equal to v under optimal mixing.

## Quick self-check
1. When is an LP solution unbounded in simplex? - When the entering column has no positive entries, so no leaving variable exists.
2. What is a saddle point in a zero-sum game? - An entry equal to both the maximin and minimax values, giving pure optimal strategies.
3. Why reduce a game by dominance? - Eliminating dominated rows/columns shrinks the matrix without changing the value.
