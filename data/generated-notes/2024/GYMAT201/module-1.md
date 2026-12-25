# Mathematics for Electrical Science and Physical Science – 2 (GYMAT201) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module extends single-variable calculus to functions of several variables. It covers limits and continuity, partial differentiation, the chain rule, local linear approximation and implicit differentiation, and closes with relative maxima and minima of functions of two variables.
## Limits and continuity
A function f(x, y) has limit L at (a, b) if f approaches L along every path to (a, b); it is continuous there when the limit equals f(a, b).
- Different paths must give the same limit; a path-dependent limit means the limit does not exist.
- Polynomials and rational functions are continuous wherever their denominators do not vanish.
- Polar substitution is handy for checking path independence near the origin.
**Exam tip:** to disprove a limit, exhibit two paths with different limits.
## Partial derivatives
The partial derivative f_x = ∂f/∂x differentiates with respect to x while holding y constant; f_y is defined similarly.
- Geometrically, f_x(a, b) is the slope of the surface in the x-direction.
- Treat the other variable as a constant, then apply ordinary differentiation rules.
- Example: for f = x²y + sin y, f_x = 2xy and f_y = x² + cos y.
## Higher-order derivatives and local linear approximation
Second and mixed partials are written f_xx, f_yy, f_xy; for nice functions f_xy = f_yx (Clairaut's theorem).
- The tangent-plane (linear) approximation at (a, b) is L(x, y) = f(a, b) + f_x(a, b)(x − a) + f_y(a, b)(y − b).
- The total differential df = f_x dx + f_y dy estimates small changes.
## Chain rule and implicit differentiation
For z = f(x, y) with x = x(t), y = y(t): dz/dt = f_x dx/dt + f_y dy/dt.
- For F(x, y) = 0, dy/dx = −F_x / F_y.
- Keep track of every intermediate variable in a dependency tree.
**Exam tip:** implicit differentiation questions are often solved faster by the F_x / F_y formula.
## Maxima and minima of two variables
Find critical points by solving f_x = 0 and f_y = 0, then test with D = f_xx f_yy − (f_xy)².
- If D > 0 and f_xx > 0, it is a relative minimum; D > 0 and f_xx < 0 gives a relative maximum.
- If D < 0, the point is a saddle; D = 0 is inconclusive.
- Example: f = x² + y² has a minimum at (0, 0) since D = 4 > 0 and f_xx = 2 > 0.
## Quick self-check
1. Does lim_(x,y)→(0,0) xy/(x² + y²) exist? No: along y = x it is 1/2, along y = 0 it is 0.
2. What is f_xy for f = x²y³? 6xy².
3. Classify the critical point of f = x² − y² at the origin. It is a saddle since D = −4 < 0.
