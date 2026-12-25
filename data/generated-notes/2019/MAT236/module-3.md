# Mathematics For Artificial Intelligence (MAT236) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Training a model means differentiating and approximating functions of many variables. This module covers partial derivatives and the Jacobian, the chain rule and automatic differentiation (the engine behind backpropagation), Taylor expansions and linear approximation, and convexity - the property that makes optimization trustworthy.

## Partial derivatives, gradient and Jacobian

- For f : R^n -> R, the gradient ∇f = (∂f/∂x1, ..., ∂f/∂xn) points in the direction of steepest ascent.
- The **Jacobian** of f : R^n -> R^m collects all first partial derivatives in an m×n matrix J_ij = ∂f_i/∂x_j.
- The Hessian H_ij = ∂²f/∂x_i∂x_j describes curvature (symmetric for smooth f).

**Past KTU question:** Find the Jacobian of f(x, y) = x^T y, x, y ∈ R^n. (Since f = Σ x_i y_i, ∇_x f = y and ∇_y f = x; the Jacobian with respect to x is the row vector y^T.)

## Chain rule and automatic differentiation

For f = f(g(x)), df/dx = f'(g(x))·g'(x). In higher dimensions, J_{f∘g} = J_f · J_g - matrix multiplication of Jacobians.

**Automatic differentiation (AD)** applies the chain rule exactly to a computational graph, using floating-point values without symbolic manipulation:
- **Forward mode** propagates derivatives alongside values (good when inputs are few).
- **Reverse mode** propagates adjoints from output to inputs (good when outputs are few) - this is **backpropagation** in neural networks.

**Past KTU question:** Compute the derivative using the chain rule: f(z) = exp(−z), z = g(y) = y^T S^{-1} y, y = h(x) = x − μ. (Result: ∇_x f = −2S^{-1}(x − μ) exp(−(x−μ)^T S^{-1}(x − μ)).)

**Past KTU question:** Differentiate f(x) = √(x³ + e^{x³}) + cos(x³ + e^{x³}) by automatic differentiation. (Let u = x³ + e^{x³}; df/dx = (1/(2√u) − sin u)(3x² + 3x²e^{x³}).)

## Taylor expansion and linear approximation

The one-variable Taylor polynomial at x0 is

T_n(x) = Σ_{k=0}^{n} f^(k)(x0)/k! (x − x0)^k.

For two variables, the first-order expansion at (a, b) is the tangent-plane approximation:

f(x, y) ≈ f(a, b) + f_x(a, b)(x − a) + f_y(a, b)(y − b).

It is the basis of gradient descent and of error propagation.

**Past KTU question:** Compute the Taylor polynomials Tn, n = 0, 1, 2, 3, 4, 5 of f(x) = sin x + cos x at x0 = 0.

**Past KTU question:** Find the Taylor series expansion of f(x, y) = x²y + y² at P(1, 3).

**Past KTU question:** Find the linear approximation of f(x, y) = xy + x − y at (2, 3) and use it to estimate f(2.1, 2.99).

## Convexity

A set is convex if the segment between any two of its points stays inside. A function f is convex on a convex set when

f(λx + (1−λ)y) ≤ λf(x) + (1−λ)f(y),  for λ ∈ [0, 1].

- If f is twice differentiable, convexity is equivalent to a positive semi-definite Hessian.
- Strictly convex functions have at most one minimum; any local minimum is global.
- Sums of convex functions are convex; composition rules decide other cases.

**Past KTU question:** Check the convexity of the function.

**Exam tip:** Show the Hessian, its leading principal minors (≥ 0 for PSD), and conclude.

## Quick self-check

1. What is the Jacobian? - The matrix of first partial derivatives of a vector-valued function.
2. When is reverse-mode AD preferred? - When the function has many inputs and few outputs.
3. State the second-order test for convexity. - The Hessian is positive semi-definite everywhere.
