# Optimization Techniques (CS365) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module introduces what optimization is, how a problem is formulated, how optimization problems are classified, and the mathematical ideas - convexity, local and global minima, unimodality - that decide whether a solution can be trusted. It also covers decision-making frameworks where optimization meets uncertainty.

## What optimization means and where it is applied
Optimization is the process of choosing values of decision variables that make an objective function as large (maximization) or as small (minimization) as possible while satisfying the constraints.

**Past KTU question:** "What are the five typical applications of optimization?" Standard answers:
- production planning and resource allocation;
- transportation, distribution and routing;
- inventory and supply-chain management;
- engineering design (minimum weight, cost or energy);
- portfolio selection and financial planning;
- model fitting and machine learning.

## Standard formulation
A general optimization problem is written as:

min f(x) subject to g_i(x) ≤ 0 (i = 1..m), h_j(x) = 0 (j = 1..p), x ∈ X ⊂ Rⁿ

Here f is the objective function, x the decision vector, g and h the inequality and equality constraints, and X an optional set restriction (e.g. integers or bounds). The set of points satisfying all constraints is the feasible region.

**Exam tip:** always state variables, objective and constraints explicitly; marks are given for correct formulation even when the solution is not attempted.

## Constrained versus unconstrained optimization
**Past KTU question:** "Distinguish between constrained and unconstrained optimization problem."

- **Unconstrained:** every x in Rⁿ is allowed; the optimum is found from ∇f = 0 plus Hessian tests. Example: minimising a cost function of parameters with no limits.
- **Constrained:** the feasible region is restricted by equalities or inequalities; the optimum may lie on the boundary and is found from Lagrange multipliers or KKT conditions. Example: linear programming, blending, portfolio limits.

## Continuous optimization
**Past KTU question:** "What do you mean by continuous optimization? Give at least two examples."

Continuous optimization deals with problems whose decision variables take real values, so the feasible region is a subset of Rⁿ and calculus or linear algebra can be used. Examples: linear programming (resource allocation), quadratic programming (least-squares fitting), nonlinear parameter estimation, optimal control. It is contrasted with discrete or combinatorial optimization (travelling salesman, scheduling, knapsack), where the feasible set is finite or integer-valued.

## Convex sets and convex functions
A set S is convex if, for every x, y ∈ S and λ ∈ [0,1], the point λx + (1−λ)y also lies in S. A function f on a convex set is convex if

f(λx + (1−λ)y) ≤ λf(x) + (1−λ)f(y)

For twice-differentiable f, convexity is equivalent to a positive semidefinite Hessian (f″(x) ≥ 0 in one dimension).

**Past KTU question:** "Define convex function. Prove that f(x) = cos x is a convex function." Proof: f(x) = cos x, f′(x) = −sin x and f″(x) = −cos x. Hence f″(x) ≥ 0 exactly where cos x ≤ 0, for example on [π/2, 3π/2]. So cos x is convex on such intervals - it is concave where cos x > 0 (around 0) - and the statement holds only when an interval is understood.

**Past KTU question:** "Differentiate between convex and concave functions using their graphs."

- **Convex:** the graph lies below every chord joining two points (a cup shape); f″ ≥ 0; a local minimum is global.
- **Concave:** the graph lies above every chord (a cap shape); f″ ≤ 0; a local maximum is global.
- A linear function is both convex and concave.

**Exam tip:** convexity is the reason many optimization problems have a single global optimum.

## Minima and unimodal functions
**Past KTU question:** "Differentiate between relative minimum and global minimum."

- **Relative (local) minimum:** f(x*) ≤ f(x) for all x in some neighbourhood of x*.
- **Global minimum:** f(x*) ≤ f(x) for all x in the feasible set.
- Every global minimum is a local minimum, but not conversely; for a convex function the two coincide.

**Past KTU question:** "What are unimodal functions?" A function is unimodal on an interval if it has a single extremum there (one "peak" or one "valley"), so it rises then falls (or falls then rises). Elimination methods such as golden-section and Fibonacci search require unimodality, because it guarantees the optimum lies between the sample points.

## Analytical optimization of unconstrained functions
For one variable, an interior optimum satisfies f′(x) = 0; f″(x) > 0 gives a minimum, f″(x) < 0 a maximum. On a closed interval the endpoints must also be compared.

**Past KTU question (style):** maximise f(x) on [0, 20] (the paper used a quadratic of the form x(k − x)). Method: f′(x) = k − 2x = 0 gives x = k/2; f″ = −2 < 0, so it is a maximum, and the endpoint values are compared to confirm it.

For several variables: solve ∇f = 0 for stationary points, then classify with the Hessian H - positive definite gives a minimum, negative definite a maximum, indefinite a saddle point, and semidefinite cases need further investigation.

**Past KTU question (style):** "Find the points of extremum of a two-variable polynomial." Example f(x, y) = x² + y² − 2x − 4y: ∇f = (2x − 2, 2y − 4) = (0,0) gives (1, 2); H = diag(2, 2) is positive definite, so it is a minimum (f(1,2) = −5).

## Decision making and waiting lines
**Past KTU question:** "What is decision making under certainty with the help of a suitable example?" Each alternative has a known outcome, so the best alternative is chosen by direct comparison - e.g. choosing the supplier with the lowest known price. "What are the steps involved in decision making procedure?" Typical steps: define the problem, list alternatives, identify states of nature, estimate payoffs, choose a criterion, implement, and review.

**Past KTU question:** "With the help of a schematic representation, introduce the characteristics of a waiting line system and differentiate the investment cost and operating cost in the objective function." Characteristics: arrival pattern (usually Poisson), service pattern (usually exponential), number of servers, queue discipline (FIFO), system capacity and calling population. In design optimization, investment (service) cost grows with more servers or faster service, while operating (waiting) cost falls; the objective balances the two. For M/M/1, ρ = λ/μ, Lq = ρ²/(1−ρ) and Wq = Lq/λ.

## Quick self-check
1. **Define convexity.** Answer: f(λx + (1−λ)y) ≤ λf(x) + (1−λ)f(y) for all λ ∈ [0,1].
2. **Give one difference between a local and a global minimum.** Answer: a local minimum only beats nearby points; a global minimum beats every feasible point.
3. **Why do search methods need unimodal functions?** Answer: with a single extremum, the interval containing it can be shrunk safely by comparing two sampled points.
