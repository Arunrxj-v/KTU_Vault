# OPTIMIZATION TECHNIQUES (EC363) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces optimization as a formal engineering tool: how a practical decision problem becomes a mathematical model, what makes such a model well behaved, and how optimization methods are classified. It then covers classical analytical methods for single-variable, multivariable and constrained problems, ending with the Karush-Kuhn-Tucker conditions.

## Engineering Applications and Mathematical Formulation
Optimization seeks the best (minimum-cost or maximum-benefit) design among feasible alternatives, and it is used in structural design, process control, power scheduling, manufacturing and transportation planning.
- A problem is written as: minimize f(x) subject to g_j(x) ≤ 0 (j = 1..m) and h_k(x) = 0 (k = 1..p), with x ∈ R^n.
- f(x) is the objective function, x the decision variables, and g_j, h_k the inequality and equality constraints.
- The feasible region is the set of x satisfying all constraints; the optimum may be local or global.
- A well-posed model needs a clear objective, realistic constraints and a sensible variable set.

## The Transportation Problem as an Example
A transportation problem distributes goods from m sources (supplies a_i) to n destinations (demands b_j) at minimum cost.
- Minimize Σ_i Σ_j c_ij x_ij subject to Σ_j x_ij = a_i and Σ_i x_ij = b_j, x_ij ≥ 0.
- The cost coefficients c_ij form the unit shipping-cost matrix.
- It is a special linear program whose constraint matrix is totally unimodular, so integral solutions occur naturally.
- **Exam tip:** be able to write the transportation model from data and identify why it is a linear program.

## Convexity
A set S is convex if the line segment between any two of its points lies inside S; f(x) is convex on a convex set if f(λx1 + (1-λ)x2) ≤ λf(x1) + (1-λ)f(x2) for 0 ≤ λ ≤ 1.
- For a convex function, any local minimum is a global minimum.
- A twice-differentiable function is convex where its Hessian is positive semidefinite.
- Convex programs are "easy"; non-convex ones may have many local optima.
- **Exam tip:** check convexity before choosing a solution method - it decides whether a local search can be trusted.

## Classification of Optimization Techniques
- Constrained vs unconstrained: whether g_j and h_k are present.
- Global vs local: a global optimum is best overall; a local optimum beats only its neighbourhood.
- Stochastic vs deterministic: stochastic methods (e.g. genetic algorithms) use random moves; deterministic ones follow fixed rules.
- Also classified by function type (linear/nonlinear), variables (continuous/discrete) and number of objectives.

## Classical Optimization: Single Variable
For an unconstrained function of one variable the necessary condition at an interior optimum is f′(x*) = 0; the sufficient condition is f″(x*) > 0 (minimum) or f″(x*) < 0 (maximum).
- Bracket the optimum first, then check stationary points and interval endpoints.
- A zero second derivative is inconclusive and needs a higher-derivative test.

## Multivariable Optimization without Constraints
- Necessary condition: ∇f(x*) = 0.
- Sufficient condition: the Hessian matrix at x* is positive definite (minimum) or negative definite (maximum); a saddle point occurs when it is indefinite.
- Example: for f = x² + 2y², ∇f = (2x, 4y) = 0 gives (0,0), and the Hessian diag(2,4) is positive definite, so it is a minimum.

## Constrained Optimization and KKT Conditions
Equality constraints are handled with Lagrange multipliers: minimize f(x) + Σ μ_k h_k(x). Inequality constraints add multipliers λ_j.
- KKT conditions: ∇f + Σ λ_j ∇g_j + Σ μ_k ∇h_k = 0; g_j ≤ 0; h_k = 0; λ_j ≥ 0; λ_j g_j = 0 (complementary slackness).
- Active constraints have λ_j > 0; inactive ones have λ_j = 0.
- For convex problems the KKT conditions are also sufficient.
- **Exam tip:** state KKT conditions for a small two-variable problem and solve for λ, μ.

## Quick self-check
1. What distinguishes a local from a global optimum? - A local optimum is best only within a neighbourhood; a global optimum is best over the whole feasible set.
2. Why is convexity important? - For a convex objective on a convex set, any local minimum is global.
3. Write the KKT stationarity condition. - ∇f + Σ λ_j ∇g_j + Σ μ_k ∇h_k = 0 with λ_j ≥ 0 and λ_j g_j = 0.
