# Computational Fundamentals for Machine Learning (CST294) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module develops vector calculus for machine learning: derivatives of univariate functions, partial derivatives and gradients, gradients of vector-valued and matrix functions, and useful identities. It then covers backpropagation and automatic differentiation, higher-order derivatives and multivariate Taylor linearization.

## Differentiation of univariate functions
- The derivative f'(x) = lim_{h→0} (f(x + h) - f(x))/h measures the slope and the local linear approximation: f(x + h) ≈ f(x) + h f'(x).
- Standard rules: sum, product (fg)' = f'g + fg', quotient, and chain rule (f ∘ g)' = f'(g(x))·g'(x).
- Common derivatives: (x^n)' = nx^(n-1), (e^x)' = e^x, (ln x)' = 1/x, (sin x)' = cos x.
- Taylor series for smooth f: f(x) = Σ f^(k)(x0)(x - x0)^k / k!.

## Partial differentiation and gradients
- For f : R^n → R, the partial derivative ∂f/∂x_i holds the other variables fixed; the **gradient** ∇f(x) = (∂f/∂x_1, ..., ∂f/∂x_n)ᵀ collects them.
- The gradient points in the direction of steepest increase; -∇f is steepest descent, which motivates gradient descent.
- The **Hessian** H = ∇²f, with entries ∂²f/∂x_i∂x_j, describes curvature; symmetric when second partials are continuous (Schwarz/Clairaut).
- Chain rule for composition: for g(t) = f(x(t)), dg/dt = Σ (∂f/∂x_i)(dx_i/dt) = ∇f(x)·x'(t).

## Gradients of vector-valued functions and matrices
- For f : R^n → R^m, the **Jacobian** J is the m×n matrix with J_ij = ∂f_i/∂x_j; it gives the best linear approximation f(x) ≈ f(x0) + J(x0)(x - x0).
- Matrix calculus: ∇_X tr(AX) = Aᵀ, ∇_X tr(XᵀA) = A, ∇_x xᵀAx = (A + Aᵀ)x, ∇_x ||x||² = 2x, ∇_X log det X = X^{-ᵀ}, and ∇_x bᵀx = b.
- These identities let one differentiate losses written as matrix expressions without expanding entries.

## Backpropagation and automatic differentiation
- A computational graph breaks a function into primitive operations; **forward mode** propagates values and derivatives in one direction, **reverse mode** propagates adjoints from the output backwards.
- **Backpropagation** is reverse-mode autodiff on neural networks: for each layer z = Wx + b, a = σ(z), compute the local Jacobians and multiply them by the upstream gradient (chain rule).
- Cost: forward pass O(edges), backward pass O(edges) - the gradient of a scalar loss with respect to all parameters in roughly the cost of one evaluation.
- Gradients in deep networks suffer from vanishing/exploding products of Jacobians, motivating careful initialization, normalization and ReLU-like activations.

**Exam tip:** For a "derive the gradient of the loss" question, draw the computational graph and write each local derivative; the chain-rule bookkeeping is where most marks are lost.

## Higher-order derivatives and Taylor series
- Second derivatives give curvature: the Hessian in optimization, and the second-order Taylor expansion f(x) ≈ f(x0) + ∇f(x0)ᵀ(x - x0) + ½(x - x0)ᵀH(x0)(x - x0).
- Multivariate Taylor series up to order k generalizes this with higher-order tensors.
- **Linearization** is the first-order truncation, used in Newton's method (x ← x - H^{-1}∇f), in error propagation, and in local stability analysis.

## Quick self-check
1. What is ∇_x xᵀAx for symmetric A? 2Ax.
2. Which mode of autodiff computes all parameter gradients from one scalar loss efficiently? Reverse mode (backpropagation).
3. What does the Hessian tell an optimizer? Curvature - positive definite means a local minimum for a stationary point.
