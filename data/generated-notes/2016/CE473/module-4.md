# Advanced Computational Techniques and Optimization (CE473) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Optimization seeks the best value of a function subject to constraints, and is central to engineering design. This module covers the basic concepts, unconstrained optimisation in one and several variables, search methods, gradient-based methods, and constrained optimisation with Lagrange multipliers.

## Basic concepts
- **Objective function** f(x): the quantity to be minimised or maximised.
- **Design variables:** the unknowns x1, x2, ...
- **Constraints:** equality g(x) = 0 and inequality h(x) ≤ 0.
- **Feasible region:** all points satisfying the constraints.
- **Local vs global optimum:** a local optimum is best in a neighbourhood; a global optimum is best overall.
- **Unimodal function:** a function with a single optimum in the interval - this property guarantees a bracketing search will converge.
- **Gradient:** ∇f = (∂f/∂x1, ..., ∂f/∂xn); the direction of steepest ascent.

**Past KTU question:** Explain optimization procedure and constrained optimization.
**Past KTU question:** Explain: Unimodal function, gradient of a function, first-order method.

The general procedure: formulate the problem, choose a method, generate a search direction, take a step, check convergence, and verify the solution.

## Unconstrained optimisation - one variable
- **Optimality conditions:** f'(x) = 0 (stationary point) and f''(x) > 0 for a minimum.
- **Bracketing:** find an interval containing the optimum.
- **Exhaustive search / unrestricted search:** fixed step or accelerated step.
  Example: minimise f = x² - 1.5x starting at 0 with step 0.05 - evaluate at 0, 0.05, 0.10, ... until the function starts increasing; with an accelerated step, increase the step after each successful improvement.
- **Fibonacci and golden-section search:** efficient interval reduction for unimodal functions.

**Past KTU question:** Find the minimum of f = x² - 1.5x by starting from 0 with an initial step size 0.05 by unrestricted search with (i) fixed step size (ii) accelerated step size.

## Unconstrained optimisation - several variables
Common methods:
1. Direct search (Hooke-Jeeves, Nelder-Mead simplex).
2. Gradient methods (steepest descent, conjugate gradient).
3. Newton's and quasi-Newton methods.
4. Powell's method.
5. Random search.

**Past KTU question:** List out any five unconstrained optimization techniques.

**Steepest descent:** at each point move along -∇f with a suitable step. Example: minimise f(x, y) = 2x² + y² from (1, 2): ∇f = (4x, 2y), so the first direction is (-4, -4), and the optimal step is found by line search. Two iterations usually suffice for an exam answer.

**Past KTU question:** Using steepest descent method, minimize f(x, y) = 2x² + y² with the starting point (1, 2) (2 iterations only).
**Past KTU question:** Maximise f(x, y) = 4xy + 2x - x² - 2y² with initial guesses x = 1, y = 1 using steepest descent method.

**Extreme points by calculus:** for f(x, y), solve fx = 0, fy = 0; then classify with the Hessian: fxx fyy - (fxy)² > 0 and fxx > 0 gives a minimum.

**Past KTU question:** Find the extreme points of the function using multi-variable unconstrained optimization.

## Constrained optimisation
- **Lagrange multipliers:** for equality constraints, form L = f + λ g and solve ∇L = 0.
- **Kuhn-Tucker conditions:** for inequality constraints, the gradient conditions plus complementary slackness.
- **Penalty function methods:** convert constrained to unconstrained by adding a penalty for violations.

Key point: the Lagrange multiplier has an economic meaning - it is the sensitivity of the optimum to the constraint value (shadow price).

## Quick self-check
1. Define a unimodal function.
   - A function that increases then decreases (or vice versa) monotonically about a single optimum in the interval.
2. What are the first-order and second-order conditions for a minimum?
   - f'(x) = 0 and f''(x) > 0.
3. State the role of the Lagrange multiplier.
   - It enforces an equality constraint and measures the sensitivity of the optimum to that constraint.
