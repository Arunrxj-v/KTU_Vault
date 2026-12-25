# Mathematics For Intelligent Computing Systems (HNAIT409) - Module 2
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Learning algorithms are optimisation problems: minimise a loss over parameters. This module gathers the differential calculus needed to build those problems - partial derivatives, gradients and Jacobians - and the optimisation theory and algorithms used to solve them.

## Multivariable calculus essentials
For `f: R^n -> R`, the gradient collects partial derivatives:

`∇f = (∂f/∂x_1, ..., ∂f/∂x_n)`

The gradient points in the direction of steepest ascent; `-∇f` is steepest descent. The Hessian `H` is the matrix of second derivatives and describes curvature.

Chain rule for compositions is the basis of backpropagation: if `z = f(y)` and `y = g(x)`, then `dz/dx = f'(y) g'(x)`.

**Exam tip:** Be able to compute gradients of common losses, e.g. `∇_w (y - w^T x)^2 = -2(y - w^T x) x`.

## Jacobians and vector calculus
For `F: R^n -> R^m`, the Jacobian is the `m x n` matrix `J_{ij} = ∂F_i/∂x_j`. It generalises the derivative to vector-valued functions and linearises them locally: `F(x + δ) ≈ F(x) + J δ`.

In deep learning, a network is a composition of layers, and the Jacobian of each layer is multiplied backward - that is backpropagation in matrix form.

**Exam tip:** Distinguish gradient (scalar output), Jacobian (vector output) and Hessian (second derivatives).

## Convexity
A function is convex if for all `x, y` and `t ∈ [0, 1]`:

`f(t x + (1 - t) y) ≤ t f(x) + (1 - t) f(y)`

Properties:
- Any local minimum of a convex function is global.
- A twice differentiable function is convex iff its Hessian is positive semidefinite.
- Linear functions are convex; `x^2` is convex; `-x^2` is not.

**Exam tip:** Convexity is the standard reason a gradient method is guaranteed to find the global optimum.

## Gradient-based optimisation
Gradient descent updates:

`θ_{k+1} = θ_k - η ∇L(θ_k)`

with learning rate `η`. Variants:
- Stochastic gradient descent (SGD): noisy estimates from mini-batches.
- Momentum: accumulates past gradients to smooth progress.
- Adam: adaptive per-parameter learning rates from first and second moment estimates.

Small `η` is slow; large `η` can diverge or oscillate.

**Exam tip:** Explain the learning-rate trade-off and one acceleration idea - this is a common short-answer combination.

## Constrained optimisation
For `min f(x)` subject to `g(x) = 0`, the Lagrange function is:

`L(x, λ) = f(x) + λ g(x)`

Stationarity requires `∇f + λ ∇g = 0` plus feasibility. Inequality constraints `h(x) ≤ 0` use the Karush-Kuhn-Tucker conditions with multipliers and complementary slackness.

**Exam tip:** For equality constraints, solve the Lagrange system - do not ignore feasibility when reporting the candidate point.

## Quick self-check
1. What is the direction of steepest descent? The negative gradient `-∇f`.
2. Why does convexity matter in optimisation? Every local minimum is a global minimum.
3. What is the Jacobian? The matrix of first partial derivatives of a vector-valued function.
