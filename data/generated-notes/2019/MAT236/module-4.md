# Mathematics For Artificial Intelligence (MAT236) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

AI systems reason under uncertainty and improve by optimization. This module covers random variables and conditional probability, joint distributions and Gaussians, gradient-based optimization including SGD, and constrained optimization with Lagrange multipliers and linear programming.

## Random variables and expectation

A random variable maps outcomes to numbers. For discrete X, E[X] = Σ x·p(x); Var(X) = E[X²] − (E[X])². For continuous X the sums become integrals against the density.

**Past KTU question:** If X is the number that turns up when rolling a balanced die, find the expected value. (E[X] = (1+2+...+6)/6 = 3.5.)

## Conditional probability and independence

P(A|B) = P(A ∩ B)/P(B); A and B are independent when P(A ∩ B) = P(A)P(B). De Morgan's laws give P(A' ∩ B') = 1 − P(A ∪ B), and P(A' ∩ B) = P(B) − P(A ∩ B).

**Past KTU question:** Given probabilities P(A) and P(B), compute (i) P(A' ∩ B') and (ii) P(A' ∩ B).

**Past KTU question:** Two dice are rolled: A = sum equals 3, B = sum equals 7, C = at least one die shows 1. Compute P(A|C), P(B|C), and decide whether A and C, and B and C, are independent.

## Joint distributions and Gaussians

For discrete X, Y: marginals p(x) = Σ_y p(x, y); conditionals p(x|Y = y) = p(x, y)/p(y); X and Y are independent iff p(x, y) = p(x)p(y) for every pair.

The univariate Gaussian is f(x) = (1/(σ√(2π))) exp(−(x−μ)²/(2σ²)). The multivariate Gaussian in d dimensions is

f(x) = (2π)^{-d/2} |Σ|^{-1/2} exp(−½ (x−μ)^T Σ^{-1} (x−μ)),

where μ is the mean vector and Σ the covariance matrix; contours are ellipses from eigendecomposition of Σ.

**Past KTU question:** Consider a bivariate distribution p(x, y) of discrete variables; compute marginals p(x), p(y) and conditional distributions.

**Past KTU question:** Explain univariate and multivariate Gaussian distributions with their probability density functions and graphs.

**Past KTU question:** X is continuous with density f(x); find the constant k, the mean and the variance. (Set ∫f = 1 to get k, then integrate xf and x²f.)

## Gradient descent and SGD

Gradient descent updates x_{k+1} = x_k − α∇f(x_k), where α is the learning rate. It moves downhill along the negative gradient; for convex f with a suitable α it converges to the global minimum.

**Past KTU question:** Explain the principle of the gradient descent algorithm.

**Past KTU question:** Apply gradient descent to f(x) = 2x1x2 + 2x2 − x1 starting from (x1, x2) = (0, 0); perform two iterations. (∇f = (2x2 − 1, 2x1 + 2). At (0,0): (−1, 2). With step size α = 0.1: x1 = (0.1, −0.2); gradient (−1.4, 2.2); x2 = (0.24, −0.42).)

**Stochastic gradient descent** uses the gradient of one sample or mini-batch per step. Advantages: much cheaper per iteration, scales to huge datasets, and the noise can help escape shallow local minima and supports online learning.

**Past KTU question:** Write any three advantages of stochastic gradient descent.

## Constrained optimization

For equality constraints, the Lagrange function is L(x, λ) = f(x) − Σ λ_j g_j(x); at an extremum ∇f = Σ λ_j ∇g_j together with the constraints.

**Past KTU question:** Minimize f = 2x1² − 8x2 + 200 subject to x1 + x2 = c using Lagrange multipliers. (∂L/∂x1 = 4x1 − λ = 0, ∂L/∂x2 = −8 − λ = 0 gives λ = −8, x1 = −2, x2 = c + 2.)

For linear programming (maximize c^T x subject to Ax ≤ b, x ≥ 0), the optimum lies at a vertex of the feasible region; evaluate the objective at each corner point or use the simplex method.

**Past KTU question:** Solve: Maximize Z = 6x1 + 5x2 subject to the given constraints, x1, x2 ≥ 0.

## Quick self-check

1. What is P(A|B)? - P(A∩B)/P(B).
2. What is the gradient descent update? - x_{k+1} = x_k − α∇f(x_k).
3. State one advantage of SGD. - Much cheaper per iteration and scales to large datasets.
