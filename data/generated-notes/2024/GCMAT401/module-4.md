# Mathematics for Physical Science (GCMAT401) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces numerical methods for solving equations and systems, integrating ordinary differential equations, solving Laplace's equation, and fitting data by least squares.

## Newton-Raphson method
Solve f(x) = 0 by the iteration x(n+1) = x(n) - f(x(n))/f'(x(n)).
- Quadratic convergence near a simple root, but needs a good starting value and f' not zero.
- Geometrically, each step replaces the curve by its tangent.
Example: for x^2 - 2 = 0 from x0 = 1: x1 = 1.5, x2 = 1.4167.

## Gauss elimination method
Reduce the augmented matrix to upper-triangular form by row operations, then back-substitute. Partial pivoting (swap rows so the largest pivot is used) improves stability. Cost is O(n^3) for n equations.
**Exam tip:** Show the augmented matrix at each stage - method marks come from the elimination steps.

## Gauss-Jordan method
Continue elimination above the diagonal to reduce to reduced row-echelon form, so the solution is read directly with no back-substitution. It is a variation of Gauss elimination with more arithmetic but simpler final steps.

## Euler's and modified Euler's methods for ODEs
For y' = f(x, y), y(x0) = y0, with step h:
- Euler: y(n+1) = y(n) + h f(x(n), y(n)) - first order, simple, accumulates error.
- Modified Euler (predictor-corrector): predictor yp = y(n) + h f(x(n), y(n)); then y(n+1) = y(n) + (h/2)[f(x(n), y(n)) + f(x(n+1), yp)] - second order.

## Runge-Kutta method of second order
k1 = h f(x(n), y(n)); k2 = h f(x(n) + h, y(n) + k1); y(n+1) = y(n) + (k2 + k1)/2 (Heun form). Higher-order RK (RK4) uses a weighted average of four slope estimates and needs no derivatives, which makes it the workhorse for ODE initial-value problems.

## Numerical solution of Laplace's equation - Jacobi's method
For the 2-D Laplace equation with central differences on a square grid: u(i, j) = [u(i+1, j) + u(i-1, j) + u(i, j+1) + u(i, j-1)]/4 - each interior value is the average of its four neighbours. Jacobi iteration updates all points from the previous sweep until convergence (boundary values fixed). Gauss-Seidel uses updated values immediately and usually converges faster.

## Curve fitting by least squares
Minimise the sum of squared errors.
- Straight line y = a + bx: normal equations sum y = na + b sum x and sum xy = a sum x + b sum x^2.
- Parabola y = a + bx + cx^2: three normal equations from the same minimisation (include sum x^2, sum x^3, sum x^4 and sum x^2 y).
The coefficient of determination or trend of residuals indicates fit quality.

## Quick self-check
1. Write the Newton-Raphson iteration. - x(n+1) = x(n) - f(x(n))/f'(x(n)).
2. What is the order of Euler's method? - First order.
3. What does the Jacobi update for Laplace's equation use? - The average of the four neighbouring values.
