# Calculus (MA101) - Module 5
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module introduces vector and scalar fields, gradient fields, conservative fields and potential functions, divergence and curl, the del operator and Laplacian, line integrals, work as a line integral, path independence and conservative vector fields.

## Vector and scalar fields
A **scalar field** assigns a number to each point: f(x, y, z) (e.g., temperature). A **vector field** assigns a vector: F(x, y, z) = P i + Q j + R k (e.g., velocity of a fluid, gravitational force).

## Gradient fields
The gradient of a scalar field, ∇f = f_x i + f_y j + f_z k, is a vector field called a **gradient field**. It points uphill, normal to level surfaces.

## Conservative fields and potential functions
F is **conservative** if F = ∇f for some scalar function f, called the **potential function**. Then f is a potential of F. In a simply connected region, F = P i + Q j + R k is conservative if and only if curl F = 0, i.e. R_y = Q_z, P_z = R_x, Q_x = P_y. To find f, integrate P with respect to x, compare with Q and R, and determine the arbitrary function of the remaining variables.

Example: F = 2xy i + (x² + 2yz) j + y² k. Since curl F = 0, integrate: f_x = 2xy → f = x²y + g(y, z); f_y = x² + g_y = x² + 2yz → g = y²z + h(z); f_z = y² + h′ = y² → h constant. So f = x²y + y²z + C.

## Divergence, curl, del and Laplacian
The **del operator** is ∇ = i ∂/∂x + j ∂/∂y + k ∂/∂z.

- **Divergence (scalar):** div F = ∇ · F = P_x + Q_y + R_z - measures source/sink strength.
- **Curl (vector):** curl F = ∇ × F = determinant with i, j, k in the first row, ∂/∂x, ∂/∂y, ∂/∂z in the second and P, Q, R in the third - measures rotation.
- **Laplacian:** ∇²f = ∇ · ∇f = f_xx + f_yy + f_zz.

Identities: curl(∇f) = 0; div(curl F) = 0.

## Line integrals
For a curve C parametrised by r(t), a ≤ t ≤ b:
- **Scalar line integral:** ∫_C f ds = ∫[a,b] f(r(t)) |r′(t)| dt (mass of a wire with density f).
- **Vector line integral:** ∫_C F · dr = ∫[a,b] F(r(t)) · r′(t) dt.

## Work as a line integral
The work done by a force F along C is W = ∫_C F · dr. For F = x i + y j along r = t i + t² j, 0 ≤ t ≤ 1: dr = (i + 2t j) dt, W = ∫(t + 2t³) dt = 1/2 + 1/2 = 1.

## Independence of path
∫_C F · dr is path independent if its value depends only on the endpoints. Equivalent conditions (simply connected region):
1. F is conservative (F = ∇f).
2. curl F = 0.
3. Line integrals are path independent.
4. ∮_C F · dr = 0 around every closed curve.

Then the fundamental theorem for line integrals holds: ∫_C F · dr = f(end) − f(start).

**Exam tip:** If asked to evaluate a line integral of a complex field, first check curl F = 0 - finding a potential often saves much work.

## Quick self-check
1. State the condition for a field to be conservative in a simply connected region. curl F = 0 (equivalently F = ∇f).
2. Express work as a line integral. W = ∫_C F · dr.
3. What is the Laplacian of f? ∇²f = f_xx + f_yy + f_zz.
