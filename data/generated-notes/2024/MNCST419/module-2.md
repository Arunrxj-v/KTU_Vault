# Mathematics for Machine Learning (MNCST419) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers vector calculus for machine learning: derivatives of scalar and vector functions, gradients of matrices, backpropagation and automatic differentiation, higher-order derivatives and multivariate Taylor series.

## Differentiation of univariate functions
- f'(x) = lim_{h→0}[f(x+h) - f(x)]/h.
- Product, quotient and chain rules apply as usual.
- Taylor series: f(x) = Σ f^(k)(x0)(x - x0)^k/k!.
- Know the derivatives of polynomials, sin, cos, exp and log.

## Partial differentiation and gradients
- ∂f/∂x_i differentiates with respect to one variable, holding the others constant.
- Gradient ∇f = (∂f/∂x1, ..., ∂f/∂xn)ᵀ points in the direction of steepest ascent.
- Critical points have ∇f = 0; the Hessian classifies them as maxima, minima or saddles.
**Exam tip:** For composition use the chain rule: ∇(f∘g) = J_gᵀ ∇f.

## Gradients of vector-valued functions
- For f: R^n → R^m, the Jacobian has entries J_ij = ∂f_i/∂x_j.
- Chain rule: J(f∘g) = J(f) J(g).
- Useful identities: ∇(aᵀx) = a, ∇(xᵀAx) = (A + Aᵀ)x, ∇||x||² = 2x.

## Gradients of matrices
- For a scalar function of a matrix, ∂f/∂X is the matrix of elementwise partial derivatives.
- Identities: ∇_X tr(AX) = Aᵀ, ∇_X det(X) = det(X) X⁻ᵀ, ∇_X log det(X) = X⁻ᵀ.

## Backpropagation and automatic differentiation
- Automatic differentiation differentiates a program exactly by applying the chain rule to elementary operations.
- Reverse mode (backpropagation) computes gradients of a scalar output with respect to all inputs in one backward pass - ideal for neural networks.
- Forward mode suits few inputs and many outputs; reverse mode suits many inputs and few outputs.
- Cost of one backward pass is about the same as one forward pass.

## Higher-order derivatives and multivariate Taylor series
- Hessian: H_ij = ∂²f/∂x_i∂x_j, symmetric for smooth f.
- Multivariate Taylor: f(x) ≈ f(x0) + ∇f(x0)ᵀ(x - x0) + ½(x - x0)ᵀH(x0)(x - x0).
- Linearization is the first-order truncation, used in e.g. the extended Kalman filter and Newton's method.

## Quick self-check
1. What is the Jacobian? → The matrix of first partial derivatives of a vector-valued function.
2. Why is reverse mode preferred in deep learning? → It computes all parameter gradients of a scalar loss in one backward pass.
3. Write the second-order Taylor approximation. → f(x0) + ∇fᵀΔx + ½ΔxᵀHΔx.
