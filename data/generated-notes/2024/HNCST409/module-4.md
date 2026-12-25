# Advanced Mathematics For Computer Science (HNCST409) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Calculus describes change, and optimisation finds the best input among many. Together they power machine learning, computer graphics and numerical algorithms.

## Differential Calculus and Taylor Series
The derivative measures the instantaneous rate of change of a function.
- Standard rules: product, quotient and the chain rule d/dx f(g(x)) = f'(g(x)) g'(x).
- Taylor's theorem expands around a: f(x) = f(a) + f'(a)(x-a) + f''(a)(x-a)^2/2! + ... + R_n.
- The remainder R_n controls truncation error and is bounded by the next derivative on the interval.
- At a critical point, f'' > 0 indicates a local minimum and f'' < 0 a local maximum.
**Example:** e^x is approximately 1 + x + x^2/2 near 0, with error below |x|^3 e^|x| / 6.
**Exam tip:** Always state where an expansion is valid and give the error term.

## Multivariable Calculus
Functions of several variables describe surfaces and loss landscapes.
- The gradient points in the direction of steepest ascent; the directional derivative along unit u is grad f dot u.
- The Hessian collects second partials and classifies critical points by its eigenvalues: all positive is a minimum, all negative a maximum, mixed a saddle.
- For constrained problems, Lagrange multipliers solve grad f = lambda grad g together with g = 0.
**Example:** maximising f = x^2 + y^2 subject to x + y = 1 gives x = y = 1/2 and f = 1/2.
**Exam tip:** Check second-order conditions after finding stationary points; first-order conditions alone are inconclusive.

## Convex Optimisation
A convex set contains every segment between its points; a convex function lies below the chord between any two points on its graph.
- For convex functions every local minimum is global, and a zero gradient is necessary and sufficient.
- A twice-differentiable function is convex iff its Hessian is positive semidefinite everywhere.
- Gradient descent iterates theta_{t+1} = theta_t - eta grad f(theta_t) with learning rate eta.
- Too large a rate diverges, too small converges slowly; momentum and adaptive methods reduce this sensitivity.
**Exam tip:** To prove convexity show the Hessian is positive semidefinite, which is fastest for polynomials.

## Numerical Methods
Numerical methods approximate solutions when closed forms are unavailable.
- Bisection needs a sign change f(a) f(b) < 0 and halves the error each step (linear convergence).
- Newton-Raphson: x_{k+1} = x_k - f(x_k) / f'(x_k), with quadratic convergence near a simple root.
- Fixed-point iteration x_{k+1} = g(x_k) converges when |g'| < 1 near the fixed point.
- Error order: |e_{k+1}| is about C |e_k|^p, with p = 1 for bisection and p = 2 for Newton.
**Exam tip:** Newton can diverge when the derivative is small or the initial guess is poor; mention the derivative condition.

## Quick self-check
1. **What does a positive definite Hessian imply at a critical point?** A local minimum.
2. **Why is every local minimum of a convex function global?** Convexity guarantees the function lies above its tangent planes everywhere.
3. **What is Newton's convergence order near a simple root?** Quadratic.
