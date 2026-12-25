# Computational Methods For Engineers (221TME100) - Module 3
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Two classic problems dominate this module: finding where a function vanishes, and reconstructing a function from discrete data. Both illustrate the recurring themes of numerical analysis - bracketing, convergence order, and the danger of trusting a computed value without an error estimate.

## Root finding: bracketing methods
If `f` is continuous on `[a, b]` and `f(a) f(b) < 0`, a root exists in the interval (intermediate value theorem).

- Bisection: repeatedly halve the interval keeping the sign change. Always converges; after `n` steps the error is at most `(b - a)/2^n`. Slow but robust.
- False position (regula falsi): interpolate the secant between the bracket ends. Faster on some functions but can stall on one side.

**Exam tip:** Bisection's error bound formula is a standard derivation question - be able to compute the number of iterations needed for a given tolerance.

## Root finding: open methods
Open methods use one or more starting guesses without a bracket.

Newton-Raphson:

`x_{k+1} = x_k - f(x_k) / f'(x_k)`

Quadratic convergence near a simple root, but it needs the derivative and can fail if `f' ≈ 0` or the guess is poor.

Secant method replaces the derivative by a finite difference: superlinear (order ~1.618), two initial guesses.

Fixed-point iteration `x = g(x)` converges if `|g'(x)| < 1` near the root.

Tiny example: solving `x^2 - 2 = 0` by Newton from `x0 = 1` gives `x1 = 1.5`, `x2 ≈ 1.4167`, `x3 ≈ 1.41422`.

**Exam tip:** Compare methods on convergence order, derivative requirement and robustness - that table is a frequent short-answer question.

## Polynomial interpolation
Given `n + 1` data points there is a unique interpolating polynomial of degree at most `n`.

- Lagrange form: compact theory, but expensive to update.
- Newton divided differences: incremental and efficient.
- Error term: `f(x) - p_n(x) = f^(n+1)(ξ)/(n+1)! * Π(x - x_i)`.

High-degree polynomial interpolation can oscillate badly (Runge phenomenon).

**Exam tip:** More points do not always give a better polynomial approximation on the whole interval - mention Runge's phenomenon.

## Splines and piecewise interpolation
Splines use low-degree pieces joined smoothly.

- A cubic spline is `C^2` continuous, determined with natural or clamped end conditions.
- Linear interpolation is continuous but not smooth.
- Splines avoid the oscillation of high-degree polynomials and are standard in CAD and data analysis.

Fitting a tridiagonal system solves the spline coefficients - a nice link to Module 2.

**Exam tip:** For `n+1` points a cubic spline needs `4(n+1)` conditions: interpolation (2), internal continuity of value, slope and curvature, plus end conditions.

## Quick self-check
1. What guarantees that bisection converges? Continuity plus a sign change bracketing the root.
2. What is the convergence order of Newton's method at a simple root? Quadratic.
3. Why prefer a cubic spline over a high-degree interpolating polynomial? Smoothness and no Runge oscillation.
