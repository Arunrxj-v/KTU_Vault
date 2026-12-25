# MATHEMATICS FOR MACHINE LEARNING (CST284) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers differential calculus for machine learning: derivatives of scalar and vector functions, gradients of matrices, useful gradient identities, backpropagation and automatic differentiation, higher-order derivatives, and linearisation through multivariate Taylor series. These are the tools behind training by gradient-based optimisation.

## Differentiation of univariate functions
The derivative of f: R -> R at x is **f'(x) = lim (h->0) [f(x+h) - f(x)]/h**.
- Rules: power, product (fg)' = f'g + fg', quotient, and chain rule (f(g(x)))' = f'(g(x)) g'(x).
- Examples: (x^n)' = n x^(n-1), (e^x)' = e^x, (ln x)' = 1/x.
- The chain rule is the single most important rule for deep learning.
**Exam tip:** Differentiate a composite like exp(-x^2) as a warm-up: -2x exp(-x^2).

## Partial differentiation and gradients
For f: R^n -> R, the partial derivative df/dxi holds all other variables fixed.
- **Gradient:** grad f = [df/dx1, ..., df/dxn]^T - a column vector pointing in the direction of steepest ascent.
- **Hessian:** the matrix of second partials, describing curvature; positive definite at a critical point means a minimum.
**Exam tip:** Find critical points by setting the gradient to zero, then classify with the Hessian.

## Gradients of vector-valued functions and matrices
- For f: R^n -> R^m, the Jacobian J = df/dx is an m x n matrix with J_ij = dfi/dxj.
- For scalar f(A) of a matrix A, df/dA is a matrix of the same shape with entries df/dA_ij.
- Chain rule in matrix form: if y = Ax and f = f(y), then df/dx = A^T df/dy.
**Exam tip:** For f(x) = x^T A x with symmetric A, the gradient is 2Ax - a result used constantly in least squares.

## Useful gradient identities
For vectors x, a and constant matrix A:
- grad_x (a^T x) = a
- grad_x (x^T A x) = (A + A^T) x, and 2Ax if A is symmetric
- grad_x (||x||^2) = 2x
- grad_x (||Ax - b||^2) = 2 A^T (Ax - b) - the normal-equation gradient
**Exam tip:** Derive the least-squares gradient once by hand - it appears in almost every ML derivation.

## Backpropagation and automatic differentiation
Backpropagation is reverse-mode automatic differentiation applied to a computation graph.
- Forward pass: compute intermediate values; backward pass: apply the chain rule from output to inputs, accumulating gradients.
- For a node z = f(x, y), the local derivatives df/dx and df/dy are multiplied by the upstream gradient dz/dLoss.
- Reverse mode costs about one forward pass for the full gradient - efficient for a scalar loss, hence its use in deep learning.
- Automatic differentiation differs from symbolic (exact expressions) and numerical (finite differences) differentiation.
Example: for y = (wx + b)^2, dL/dw = 2(wx + b) x and dL/db = 2(wx + b).
**Exam tip:** Draw the computation graph and annotate each edge with its local derivative - examiners look for the chain rule made explicit.

## Higher-order derivatives and multivariate Taylor series
- Higher-order derivatives: the second derivative measures curvature; the Hessian generalises it; mixed partials are equal when continuous (Schwarz).
- **Multivariate Taylor series around x0:** f(x0 + d) ~ f(x0) + grad f(x0)^T d + (1/2) d^T H(x0) d + ...
- **Linearisation:** the first-order truncation is used by Newton-type methods.
Example: linearise f(x,y) = 2 - sin(-x - 3y) at (0, pi): f = 2 - sin(pi) = 2; gradient = [cos(-x-3y), 3cos(-x-3y)] at (0,pi) = [-1, -3]; so f ~ 2 - x - 3(y - pi).
**Exam tip:** In Taylor questions, compute value, gradient and Hessian at the point, then assemble terms in order.

## Quick self-check
1. What is the gradient of f(x) = ||Ax - b||^2? - 2A^T(Ax - b).
2. Why is reverse-mode automatic differentiation preferred for training neural networks? - It computes all parameter gradients in roughly one forward-pass cost when the output is scalar.
3. Write the second-order Taylor approximation. - f(x0) + grad f(x0)^T d + (1/2) d^T H(x0) d.
