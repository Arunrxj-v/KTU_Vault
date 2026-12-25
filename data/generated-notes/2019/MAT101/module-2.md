# Linear Algebra And Calculus (MAT101) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module develops multivariable differential calculus: limits and continuity in two variables, partial derivatives and differentials, local linear approximation, the chain rule and total derivative, and the optimisation of functions of several variables, including absolute extrema on closed bounded regions.

## Limits and Continuity of Functions of Two Variables
For f(x, y) defined near (a, b), lim_{(x,y)→(a,b)} f(x, y) = L means values approach L along every path. If two paths give different limits, the limit does not exist (common paths: x-axis, y-axis, y = mx, y = x²).
- f is continuous at (a, b) when the limit equals f(a, b).
- Polynomials are continuous everywhere; rational functions are continuous where the denominator is nonzero.

## Partial Derivatives and Differentials
The partial derivative f_x treats y as a constant: f_x = lim_{h→0} [f(x+h, y) − f(x, y)]/h; similarly f_y. Higher-order mixed partials satisfy **Clairaut's theorem** f_xy = f_yx when they are continuous. The differential of z = f(x, y) is
**dz = f_x dx + f_y dy**.

## Local Linear Approximation
The tangent-plane approximation near (a, b) is
**f(x, y) ≈ f(a, b) + f_x(a, b)(x − a) + f_y(a, b)(y − b).**
Example: f(x, y) = √(x² + y²) at (3, 4) gives 5 + (3/5)(x − 3) + (4/5)(y − 4), so f(3.04, 3.98) ≈ 5 + 0.024 − 0.016 = 5.008.

## Chain Rule and Total Derivative
If z = f(x, y) with x = x(t), y = y(t), then dz/dt = f_x dx/dt + f_y dy/dt.
For x = r cosθ, y = r sinθ:
∂z/∂r = f_x cosθ + f_y sinθ, ∂z/∂θ = −f_x r sinθ + f_y r cosθ,
which yields (∂z/∂x)² + (∂z/∂y)² = (∂z/∂r)² + (1/r²)(∂z/∂θ)².
The **total differential** df = f_x dx + f_y dy measures the total change due to small changes in all inputs; if f is differentiable, a small change Δf is approximated by df.

**Exam tip:** For implicit F(x, y, z) = 0, ∂z/∂x = −F_x/F_z and ∂z/∂y = −F_y/F_z.

## Relative Maxima and Minima
Critical points satisfy f_x = 0 and f_y = 0 (or the derivatives do not exist). For the discriminant
**D = f_xx f_yy − (f_xy)²**:
- D > 0 and f_xx < 0: relative maximum.
- D > 0 and f_xx > 0: relative minimum.
- D < 0: saddle point.
- D = 0: test inconclusive.

Example: f(x, y) = xy + a³/x + b³/y has a critical point at (a, b), where the test decides its nature.

## Absolute Maxima and Minima on Closed Bounded Sets
On a closed and bounded region:
1. Find all interior critical points and evaluate f.
2. Find extrema on each boundary curve (substitute the boundary equation and reduce to one variable).
3. Check the corner points.
The largest and smallest values are the absolute maximum and minimum.

## Quick self-check
1. *What condition rules out a limit in two variables?* - Two paths giving different limits.
2. *When is (a, b) a saddle point?* - When f_x = f_y = 0 and D = f_xx f_yy − f_xy² < 0.
3. *State the chain rule for z = f(x, y), x = x(t), y = y(t).* - dz/dt = f_x x′(t) + f_y y′(t).
