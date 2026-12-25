# MATHEMATICS FOR MACHINE LEARNING (CST284) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers optimisation methods used to train machine learning models: gradient descent and its variants, constrained optimisation with Lagrange multipliers, convex optimisation, and linear and quadratic programming. The aim is to understand when a problem is solvable reliably and how algorithms find the optimum.

## Gradient descent
Gradient descent minimises f(x) by iterating in the direction of steepest descent:
**x_(k+1) = x_k - alpha grad f(x_k)**, where alpha is the learning rate.
- Too large alpha diverges or oscillates; too small converges slowly.
- Converges for convex, smooth f with Lipschitz gradient; global for convex functions.
Example: minimise f(x) = x^2 starting at x0 = 1 with alpha = 0.1: x1 = 0.8, x2 = 0.64...
**Exam tip:** State the update rule, the role of alpha, and the stopping criterion ||grad f|| < epsilon.

## Gradient descent with momentum and stochastic gradient descent
- **Momentum:** accumulates an exponentially weighted average of past gradients: v_(k+1) = beta v_k + grad f(x_k), x_(k+1) = x_k - alpha v_(k+1). It damps oscillation across ravines and speeds convergence along consistent directions (beta typically 0.9).
- **Stochastic gradient descent (SGD):** replaces the full gradient by an unbiased estimate from a mini-batch: x_(k+1) = x_k - alpha grad f_i(x_k). Each step is cheap, enabling large datasets; noise helps escape shallow minima and the step size should decay over time.
- Variants: AdaGrad, RMSProp, Adam (adaptive step sizes).
**Exam tip:** Compare batch GD (accurate but expensive per step) with SGD (noisy but cheap) - a guaranteed comparison question.

## Constrained optimisation and Lagrange multipliers
For minimise f(x) subject to g(x) = 0:
- **Lagrangian:** L(x, lambda) = f(x) + lambda g(x); stationary points satisfy grad_x L = 0 and grad_lambda L = g(x) = 0.
- **Inequality constraints** h(x) <= 0 use Karush-Kuhn-Tucker conditions: grad f + lambda grad h = 0, lambda >= 0 and lambda h(x) = 0 (complementary slackness).
- Geometric meaning: grad f is parallel to grad g at the optimum.
Example: maximise xy subject to x + y = 10: L = xy + lambda(10 - x - y) gives y = lambda, x = lambda, so x = y = 5, maximum 25.
**Exam tip:** Always verify the constraint is satisfied at the end - the lambda equation is easy, the check is forgotten.

## Convex optimisation
A problem is convex if the objective is convex and the feasible set is convex.
- **Convex function:** f(tx + (1-t)y) <= tf(x) + (1-t)f(y); equivalently the Hessian is positive semidefinite.
- Any local minimum of a convex problem is global; strong duality and efficient interior-point algorithms apply.
- Examples: least squares, logistic regression, SVM (QP), linear programming.
**Exam tip:** To test convexity, compute the Hessian and check its definiteness - that is the standard exam method.

## Linear programming
Minimise **c^T x** subject to **Ax <= b, x >= 0**.
- The feasible region is a polyhedron; the optimum (if finite) occurs at a vertex.
- Methods: graphical (two variables), simplex, and interior-point.
- Standard form converts inequalities to equalities with slack variables.
Example: maximise 3x + 2y subject to x + y <= 4, x <= 2, y <= 3, x,y >= 0 - the vertices are (0,0), (2,0), (2,2), (1,3), (0,3); objective values 0, 6, 10, 9, 6 give the maximum 10 at (2,2).

## Quadratic programming
Minimise **(1/2) x^T Q x + c^T x** subject to **Ax <= b**, with Q positive semidefinite for convexity.
- Includes constrained least squares, SVMs and portfolio optimisation.
- Solvers: active-set and interior-point; KKT conditions characterise the optimum.
**Exam tip:** Link QP to SVM: maximise the margin becomes minimise (1/2)||w||^2 subject to y_i(w^T x_i + b) >= 1.

## Quick self-check
1. Write the gradient descent update. - x_(k+1) = x_k - alpha grad f(x_k).
2. What do Lagrange multipliers enforce? - That the gradient of the objective is a linear combination of constraint gradients at the optimum.
3. Why is convexity desirable in optimisation? - Every local minimum is global, so algorithms reliably find the optimum.
