# Mathematics for Machine Learning (MNCST419) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers optimization for machine learning: gradient descent and its momentum and stochastic variants, constrained optimization with Lagrange multipliers, convex optimization, linear programming and quadratic programming.

## Optimization using gradient descent
- Update rule: x_{k+1} = x_k - α ∇f(x_k), with learning rate α.
- For a smooth function with a suitable α, the iterates approach a local minimum.
- Convergence is slow on ill-conditioned problems (long narrow valleys).
**Exam tip:** Too large an α diverges; too small converges slowly - a standard exam discussion point.

## Gradient descent with momentum
- v_{k+1} = β v_k + ∇f(x_k); x_{k+1} = x_k - α v_{k+1}.
- Momentum smooths the trajectory and damps oscillations across the valley while accelerating along it.
- β is typically 0.9.

## Stochastic gradient descent
- Update with a minibatch gradient estimate: x_{k+1} = x_k - α ∇f_i(x_k).
- Cheaper per iteration and the noise can help escape shallow minima.
- Learning-rate schedules (decay) and minibatch size control the variance of the estimate.

## Constrained optimization and Lagrange multipliers
- Problem: minimize f(x) subject to g_i(x) = 0.
- Lagrangian: L(x, λ) = f(x) + Σ λ_i g_i(x).
- Stationarity: ∇f + Σ λ_i ∇g_i = 0 plus the constraint equations.
- KKT conditions extend this to inequalities: μ_i ≥ 0, μ_i g_i(x) = 0 (complementary slackness).
**Exam tip:** Solve the constraint and stationarity equations together; λ is the sensitivity of the optimum to the constraint.

## Convex optimization
- Convex set: the segment between any two points stays inside.
- Convex function: f(θx + (1-θ)y) ≤ θf(x) + (1-θ)f(y); any local minimum is global.
- A twice-differentiable function is convex iff its Hessian is positive semidefinite.

## Linear programming
- Minimize cᵀx subject to Ax ≤ b and x ≥ 0.
- The feasible region is a polytope; the optimum occurs at a vertex; the simplex method walks between vertices.
- Duality: the dual gives an upper bound on the primal minimization; strong duality holds under feasibility for LPs.

## Quadratic programming
- Minimize ½xᵀQx + cᵀx subject to linear constraints; Q positive semidefinite makes it convex.
- Applications: least squares with constraints, SVM training and portfolio optimization.

## Quick self-check
1. Write the gradient-descent update. → x_{k+1} = x_k - α∇f(x_k).
2. What is the Lagrangian for equality constraints? → L = f + Σ λ_i g_i.
3. When is a quadratic program convex? → When Q is positive semidefinite.
