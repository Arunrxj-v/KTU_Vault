# Advanced Computational Techniques and Optimization (CE473) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Many engineering problems are differential equations with no closed-form solution. This module covers step-by-step numerical solution of ordinary differential equations (Taylor series, Runge-Kutta), boundary value problems, and the finite-difference solution of partial differential equations (explicit and implicit schemes).

## Taylor series method
Expand y(x + h) = y + h y' + (h²/2!) y'' + (h³/3!) y''' + ...
with derivatives obtained by differentiating the ODE.

Example: y' = y² + x with y(0) = 1. Then y'' = 2y y' + 1, y''' = 2(y')² + 2y y''. Take h = 0.1 and compute y(0.1), then repeat from the new point for y(0.2).

**Past KTU question:** Solve y' = y² + x, y(0) = 1 using Taylor series method and compute y(0.1) and y(0.2).

Key point: accuracy improves with more terms, but differentiation gets messy for complicated ODEs - hence the popularity of Runge-Kutta.

## Runge-Kutta methods
The classical fourth-order RK method:
**k1 = h f(x, y)**
**k2 = h f(x + h/2, y + k1/2)**
**k3 = h f(x + h/2, y + k2/2)**
**k4 = h f(x + h, y + k3)**
**y(n+1) = y + (k1 + 2k2 + 2k3 + k4)/6**

It needs no derivative evaluation and has good stability and accuracy (local error O(h⁵)).

For a system y' = f(x, y, z), z' = g(x, y, z), apply the same stages to both functions.

**Past KTU question:** Find y(0.1) and y(0.2) correct to four decimal places by Runge-Kutta fourth order.
**Past KTU question:** Find y(0.1), z(0.1) from the system y' = x + z, z' = x - y² given y(0) = 2, z(0) = 1 using RK fourth order.

**Exam tip:** show a table with x, k1..k4, and the new y per step; keep 4-6 decimals to avoid drift.

## Boundary value problems
The finite-difference method replaces y'' with (yi+1 - 2yi + yi-1)/h², giving a system of equations for interior nodes.

Example: y'' = x + y, y(0) = y(1) = 0, with h = 0.25 gives three interior unknowns solved as a linear system.

**Past KTU question:** Solve the equation y'' = x + y with boundary conditions y(0) = y(1) = 0.

The shooting method is an alternative: guess the initial slope and iterate until the far boundary condition is met.

## Parabolic PDEs: heat equation
For ut = α uxx on 0 < x < 1 with u(0,t) = u(1,t) = 0 and u(x,0) given:

**Bender-Schmidt (explicit):**
**ui,j+1 = r(ui-1,j + ui+1,j) + (1 - 2r) ui,j**, with r = α Δt/(Δx)² ≤ 0.5 for stability.

Example: u(x,0) = sin πx, h = 0.2, k = 0.02, r = 0.5.

**Crank-Nicolson (implicit):**
**-r ui-1,j+1 + 2(1 + r) ui,j+1 - r ui+1,j+1 = r ui-1,j + 2(1 - r) ui,j + r ui+1,j**
It is unconditionally stable and second-order accurate, but requires solving a tridiagonal system at each step.

**Past KTU question:** Use Bender-Schmidt explicit method to solve ut = uxx under the given conditions.
**Past KTU question:** Solve by Crank-Nicolson's implicit method ut = uxx, 0 < x < 1, t > 0 with u(x,0) = 10(x - x²), u(0,t) = 0 and u(1,t) = 0. Compute u for one time step.

## Quick self-check
1. Write the fourth-order RK formula.
   - y(n+1) = y + (k1 + 2k2 + 2k3 + k4)/6 with the standard stages.
2. What is the stability condition for the Bender-Schmidt scheme?
   - r = α Δt/(Δx)² ≤ 0.5.
3. Why is Crank-Nicolson preferred over the explicit scheme?
   - It is unconditionally stable and second-order accurate, at the cost of solving a tridiagonal system per step.
