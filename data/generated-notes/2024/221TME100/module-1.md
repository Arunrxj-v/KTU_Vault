# Computational Methods For Engineers (221TME100) - Module 1
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Numerical methods solve engineering problems approximately when exact solutions are impossible or impractical. This module establishes the vocabulary of error, the behaviour of floating-point arithmetic, and the Taylor-series reasoning used to derive and judge every algorithm that follows.

## Why numerical methods
Engineering models often lead to nonlinear equations, large linear systems, integrals with no closed form, or differential equations without analytic solutions. Numerical methods approximate these with a finite number of arithmetic operations.

- Algorithms must be accurate, stable, efficient and robust.
- Computers introduce their own limits: finite precision and rounding.

**Exam tip:** State the trade-off explicitly: more accuracy usually costs more computation; numerical methods balance the two.

## Sources of error
Total error has several contributions:

- Modelling error: simplifications in the mathematical model.
- Truncation (discretisation) error: from replacing an infinite process by a finite one, e.g. truncating a Taylor series.
- Round-off error: from finite machine precision.
- Input (data) error: inexact measurements or constants.

Absolute error `= |true - approximate|`; relative error `= |true - approximate| / |true|`.

Tiny example: approximating `π` by `22/7` gives absolute error `≈ 0.00126` and relative error `≈ 0.04 %`.

**Exam tip:** Round-off grows with the number of operations; truncation shrinks as step size decreases. This conflict sets a practical limit on accuracy.

## Floating-point representation
A binary floating-point number has the form `(-1)^s * m * 2^e` with sign, mantissa and exponent (IEEE 754: single 32-bit, double 64-bit).

Consequences:
- Only finitely many real numbers are representable; the rest are rounded.
- Machine epsilon is the gap between 1 and the next representable number (about `2.2e-16` for double precision).
- Subtracting nearly equal numbers causes catastrophic cancellation.

**Exam tip:** Classic example of cancellation: compute `sqrt(1+x) - 1` as `x / (sqrt(1+x) + 1)` for small `x`.

## Taylor series and convergence
The Taylor expansion underpins most numerical schemes:

`f(x+h) = f(x) + h f'(x) + h^2/2 f''(x) + ...`

Dropping terms after the first derivative gives a first-order approximation with truncation error `O(h^2)` over an interval, or `O(h)` for the forward difference `(f(x+h) - f(x))/h`.

An iterative method converges with order `p` if `|e_{k+1}| ≈ C |e_k|^p`. Linear convergence (`p = 1`) gains roughly one digit per step; quadratic convergence (`p = 2`) doubles the correct digits.

**Exam tip:** Newton's method is the standard quadratic example - remember the order definition, not just the formula.

## Quick self-check
1. Distinguish truncation and round-off error. Truncation comes from finite approximations; round-off from finite precision arithmetic.
2. What is machine epsilon? The distance between 1 and the next representable floating-point number.
3. What does quadratic convergence mean? The error at the next iteration is proportional to the square of the current error.
