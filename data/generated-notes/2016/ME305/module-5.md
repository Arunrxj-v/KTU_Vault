# Computer Programming & Numerical Methods (ME305) - Module 5
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module begins numerical analysis: the nature and sources of errors, direct and iterative solution of linear systems, and polynomial interpolation. Programs for each method follow naturally from the algorithms.

## Errors and approximations
**Definition:** numerical methods give approximate answers because real numbers are represented finitely.

Sources of error:
- **Modelling error** - simplifying assumptions in the mathematical model.
- **Data error** - inaccurate input measurements.
- **Truncation error** - cutting off an infinite series (e.g. Taylor series).
- **Round-off error** - limited significant digits in floating-point arithmetic.
- **Propagation error** - accumulation of errors through operations.

Measures: absolute error \(= |x - \bar{x}|\), relative error \(= |x - \bar{x}|/|x|\), percentage error.

**Exam tip:** subtracting nearly equal numbers causes catastrophic cancellation - avoid it in program design.

## Solution of linear systems
For \(Ax = b\):

- **Gauss elimination:** forward elimination converts \(A\) to upper triangular form, then back substitution solves for \(x\). Complexity O(n^3). Pivoting (partial) is needed when a pivot is zero or small to control round-off.
- **Gauss-Jordan:** eliminates unknowns in all other equations, not only below the pivot, reducing the matrix to the identity; more operations than Gauss elimination but gives the inverse directly.
- **Gauss-Seidel:** an iterative method that uses the newest values as they become available; converges for diagonally dominant matrices. Stop when the relative change is below a tolerance.

**Exam tip:** diagonally dominant matrices guarantee Gauss-Seidel convergence - check \(|a_{ii}| > \sum_{j\ne i}|a_{ij}|\).

## Interpolation
**Definition:** interpolation estimates a function between known data points.

**Lagrange interpolation:** for points \((x_i, y_i)\),

\[
P(x) = \sum_{i=0}^{n} y_i \prod_{j\ne i} \frac{x-x_j}{x_i-x_j}
\]

- No need for equally spaced points; adding a point requires recomputation.
- Error term involves \(f^{(n+1)}(\xi)\prod(x-x_i)\).

**Aitken's method:** an iterative scheme that improves a polynomial estimate by successive linear interpolation, converging quickly to the value at the required point.

**Tiny example (Lagrange):** given (0, 1), (1, 3) and (2, 7), estimate at x = 1.5. The basis terms give \(P(1.5) = 1\cdot\frac{(0.5)(-0.5)}{( -1)(-2)} + 3\cdot\frac{(1.5)(-0.5)}{(1)(-1)} + 7\cdot\frac{(1.5)(0.5)}{(2)(1)} = -0.125 + 2.25 + 2.625 = 4.75\). Note that the true quadratic \(x^2 + x + 1\) gives exactly 4.75.

**Comparison of methods:** direct methods (Gauss, Gauss-Jordan) finish in a fixed number of steps but need O(n^3) work and full storage; iterative methods are cheap per sweep and suit large sparse systems, provided the matrix is diagonally dominant. Interpolation is appropriate for exact data, while curve fitting is used when the data contain measurement error.

## Quick self-check
1. *Name four sources of numerical error.* Modelling, data, truncation and round-off error.
2. *Why is pivoting used in Gauss elimination?* To avoid division by zero or a very small pivot, reducing round-off error.
3. *Give one advantage of Lagrange interpolation.* It works for unequally spaced points and needs no divided-difference table.
