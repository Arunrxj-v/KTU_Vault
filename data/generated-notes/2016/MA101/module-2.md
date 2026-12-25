# Calculus (MA101) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module covers partial derivatives and their applications: partial derivatives of functions of more than two variables, higher-order derivatives, differentiability, differentials and local linearity, the chain rule, and maxima-minima of functions of two variables using the extreme value theorem and the second-derivative test.

## Partial derivatives
For z = f(x, y), the partial derivative with respect to x treats y as a constant:

**f_x = ∂f/∂x = lim (f(x + h, y) − f(x, y))/h**

and similarly f_y. Geometrically f_x is the slope of the curve cut by y = constant, and f_y the slope along x = constant. For f(x, y, z) the same idea applies to each variable.

## Higher-order partial derivatives
Differentiate repeatedly: f_xx, f_yy, f_xy and f_yx. By **Clairaut's theorem**, if these are continuous then f_xy = f_yx - the order of differentiation does not matter.

## Differentiability, differentials and local linearity
A function is differentiable at a point if it is well approximated by a linear function there. The **total differential** is

**dz = f_x dx + f_y dy**

and it approximates the change Δz for small Δx, Δy. This is **local linearity**: near the point the surface is close to its tangent plane.

Example: z = x²y; dz = 2xy dx + x² dy; at (1, 3), Δz ≈ 6Δx + Δy.

## Chain rule
If z = f(x, y) and x = x(t), y = y(t), then

**dz/dt = (∂z/∂x)(dx/dt) + (∂z/∂y)(dy/dt)**

For x = x(s, t), y = y(s, t) there is one equation for each independent variable. Implicit differentiation: if F(x, y) = 0, then dy/dx = −F_x/F_y.

Example: z = x² + y², x = cos t, y = sin t gives dz/dt = 2x(−sin t) + 2y(cos t) = 0, consistent with z = 1.

## Maxima and minima of two variables
A point (a, b) is a **critical point** if f_x = f_y = 0 or a derivative fails to exist. The **extreme value theorem** (without proof) guarantees that a continuous function on a closed, bounded region attains absolute maximum and minimum - possibly on the boundary.

For relative extrema use the second-derivative test with

**D = f_xx f_yy − (f_xy)²**

at the critical point:
- D > 0 and f_xx > 0 → relative minimum.
- D > 0 and f_xx < 0 → relative maximum.
- D < 0 → saddle point.
- D = 0 → test is inconclusive.

Example: f(x, y) = x² + y² − 2x. Critical point from 2x − 2 = 0, 2y = 0 → (1, 0). f_xx = 2, f_yy = 2, f_xy = 0, D = 4 > 0 and f_xx > 0 → minimum f(1, 0) = −1.

**Exam tip:** In exam problems, always list the critical points first, then classify each with D and f_xx - marks are awarded for the classification table.

## Quick self-check
1. When do f_xy and f_yx coincide? When both are continuous (Clairaut's theorem).
2. What is the total differential of z = f(x, y)? dz = f_x dx + f_y dy.
3. Give the saddle-point condition. D < 0 at a critical point.
