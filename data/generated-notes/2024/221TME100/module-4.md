# Computational Methods For Engineers (221TME100) - Module 4
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module applies the earlier tools to the rest of the engineering workflow: integrating functions, solving differential equations that model dynamic systems, and fitting curves to noisy experimental data. Each topic is judged on accuracy, stability and cost.

## Numerical integration
Quadrature approximates `∫_a^b f(x) dx`.

- Trapezoidal rule: `h/2 [f0 + 2(f1 + ... + f_{n-1}) + fn]`, error `O(h^2)`.
- Simpson's 1/3 rule (even number of intervals): `h/3 [f0 + 4f1 + 2f2 + ... + 4f_{n-1} + fn]`, error `O(h^4)`.
- Gauss quadrature: optimal node placement; an `n`-point rule integrates polynomials up to degree `2n - 1` exactly.

Tiny example: `∫_0^1 x^2 dx` with one Simpson panel (`h = 0.5`) gives `(0.5/3)(0 + 4(0.25) + 1) = 0.3333`, exact for this cubic-free integrand.

**Exam tip:** Simpson's rule is exact for polynomials up to degree 3 - a favourite trick question.

## Numerical solution of ODEs
For `y' = f(t, y)`, `y(t0) = y0`, step `h`:

- Euler: `y_{n+1} = y_n + h f(t_n, y_n)`, local error `O(h^2)`, global `O(h)`.
- Modified Euler (Heun): predictor-corrector, global `O(h^2)`.
- Runge-Kutta 4 (RK4): four slope evaluations per step, global `O(h^4)`; the standard workhorse.

Stability matters: for stiff equations explicit methods need tiny steps, while implicit methods (e.g. backward Euler) remain stable.

**Exam tip:** Know the RK4 weighted average `(k1 + 2k2 + 2k3 + k4)/6` and the Euler update - both are common calculation questions.

## Curve fitting and least squares
When data is noisy, interpolating every point is wrong; instead fit a low-order model by least squares, minimising `S = Σ (y_i - f(x_i))^2`.

For a straight line `y = a + bx`, the normal equations are:

`a n + b Σx = Σy`
`a Σx + b Σx^2 = Σxy`

In matrix form, `A^T A c = A^T y` for any linear model. Coefficient of determination `R^2` measures the proportion of variance explained.

**Exam tip:** Interpolation passes through all points; least-squares regression does not. Choose based on whether errors are noise or exactness.

## Eigenvalue problems
Eigenvalues satisfy `det(A - λI) = 0`. The power method finds the dominant eigenvalue by repeated multiplication and normalisation; the inverse power method finds the eigenvalue nearest a shift. Eigenvalues are central to vibration modes, stability analysis and principal component analysis.

**Exam tip:** The power method converges to the largest-magnitude eigenvalue when it is unique - state that assumption.

## Quick self-check
1. Which rule is exact for cubic polynomials, trapezoidal or Simpson's? Simpson's 1/3 rule.
2. What is the global error order of classical RK4? Fourth order, `O(h^4)`.
3. What does least squares minimise? The sum of squared vertical deviations between data and model.
