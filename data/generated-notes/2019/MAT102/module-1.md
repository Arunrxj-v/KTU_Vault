# Vectorcalculus , Differential Equations And Transforms (MAT102) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces vector calculus: vector-valued functions and their derivatives, the geometry of motion along a curve, scalar and vector fields with gradient, divergence and curl, directional derivatives, line integrals and work, and the characterisation of conservative fields with path independence and potential functions.

## Vector-Valued Functions and Their Derivatives
A vector function **r(t) = x(t)i + y(t)j + z(t)k** maps a scalar to a vector. Its derivative is
**r′(t) = lim_{h→0} [r(t+h) − r(t)]/h = x′(t)i + y′(t)j + z′(t)k**,
computed componentwise. Geometrically r′(t) is tangent to the curve at r(t), and the curve is smooth where r′ is continuous and nonzero. Higher derivatives differentiate components repeatedly.

## Motion Along a Curve: Velocity, Speed and Acceleration
For a particle at r(t):
- **Velocity** v(t) = r′(t).
- **Speed** |v(t)| = √(x′² + y′² + z′²).
- **Acceleration** a(t) = v′(t) = r″(t).
Example: r(t) = t i + t² j + t³ k has v = i + 2t j + 3t² k and speed √(1 + 4t² + 9t⁴).

## Scalar and Vector Fields
- A **scalar field** f(x, y, z) assigns a number to each point - e.g. temperature, pressure, potential.
- A **vector field** F(x, y, z) = P i + Q j + R k assigns a vector - e.g. velocity of a fluid, force field.
Fields are assumed to have continuous partial derivatives as needed.

## Gradient and Its Properties
**∇f = (∂f/∂x) i + (∂f/∂y) j + (∂f/∂z) k.**
- ∇f is normal to the level surface f = c.
- It points in the direction of greatest increase of f, and |∇f| is the maximum rate of change.
- For a product: ∇(fg) = f∇g + g∇f.

## Directional Derivative
The rate of change of f at P in the direction of the unit vector u is
**D_u f = ∇f · u.**
For a non-unit direction a, use u = a/|a|. The directional derivative is largest along ∇f and zero along directions tangent to the level surface.

## Divergence and Curl
For F = P i + Q j + R k:
- **Divergence** div F = ∇·F = ∂P/∂x + ∂Q/∂y + ∂R/∂z - a scalar measuring source density (positive = source, negative = sink).
- **Curl** curl F = ∇×F = (∂R/∂y − ∂Q/∂z)i + (∂P/∂z − ∂R/∂x)j + (∂Q/∂x − ∂P/∂y)k - a vector measuring rotation.
- Identities: div(curl F) = 0 and curl(∇f) = 0.

Example: F = (c/(x² + y² + z²)^{3/2})(x i + y j + z k) has div F = 0 away from the origin - an inverse-square field.

## Line Integrals, Work and Conservative Fields
For a curve C parameterised by r(t), a ≤ t ≤ b:
**∫_C F · dr = ∫_a^b F(r(t)) · r′(t) dt**, and **work** = ∫_C F · dr.
- A field F is **conservative** if F = ∇f for some **potential function** f; then ∫_C F · dr = f(B) − f(A), independent of path.
- On a simply connected domain, F = P i + Q j is conservative iff ∂P/∂y = ∂Q/∂x (equivalently curl F = 0). In space, F is conservative if curl F = 0 and the domain is simply connected.
Example: F = eʸ i + x eʸ j is conservative since ∂P/∂y = eʸ = ∂Q/∂x; a potential is f = x eʸ.

**Exam tip:** Test curl F = 0 first; if it holds, find f by integrating componentwise and comparing.

## Quick self-check
1. *What is the geometric meaning of r′(t)?* - The tangent vector to the curve, i.e. the velocity.
2. *How is the directional derivative computed?* - As the dot product of the gradient with the unit direction vector.
3. *When is a line integral independent of path?* - When the field is conservative (F = ∇f) on the domain.
