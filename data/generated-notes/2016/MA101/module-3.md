# Calculus (MA101) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module treats vector-valued functions: parametric curves in 3-space, limits and continuity, derivatives and tangent lines, derivatives of dot and cross products, definite integrals, unit tangent and normal, velocity, acceleration and speed, normal and tangential components of acceleration, directional derivatives and gradients, and tangent planes and normal vectors.

## Vector-valued functions and parametric curves
A vector-valued function r(t) = f(t)i + g(t)j + h(t)k traces a parametric curve in 3-space; its component functions f, g, h give the coordinates of each point. Limits and continuity are defined componentwise: r(t) → L if each component tends to the corresponding component of L.

## Derivatives and tangent lines
**r′(t) = f′(t)i + g′(t)j + h′(t)k**, and r′ is tangent to the curve at r(t). The tangent line at t₀ is r(t₀) + s r′(t₀). Differentiation rules:
- (u · v)′ = u′ · v + u · v′
- (u × v)′ = u′ × v + u × v′

## Definite integrals
Integrate componentwise: ∫[a,b] r(t) dt = (∫f)i + (∫g)j + (∫h)k, by the fundamental theorem.

## Kinematics: velocity, acceleration and speed
For position r(t): **v = r′**, **a = r″ = v′**, speed |v|. Unit tangent:

**T = r′/|r′| = v/|v|**

The principal normal N is the unit vector in the direction of dT/ds (equivalently, the normal component of acceleration divided by its magnitude).

## Tangential and normal components of acceleration
Acceleration resolves as **a = a_T T + a_N N**, where
- **a_T = d|v|/dt = (v · a)/|v|** - rate of change of speed,
- **a_N = |v × a|/|v| = √(|a|² − a_T²)** - due to change of direction (related to curvature: a_N = κ|v|²).

Example: for r = t i + t² j, v = i + 2t j, a = 2 j. At t = 1: |v| = √5, a_T = (v·a)/|v| = 4/√5, a_N = |v×a|/|v| = 2/√5.

## Directional derivatives and gradients
The **gradient** ∇f = f_x i + f_y j + f_z k points in the direction of greatest increase of f. The **directional derivative** in the unit direction u is

**D_u f = ∇f · u**

so it is largest along ∇f, zero along directions tangent to level curves/surfaces. ∇f is normal to the level surface f = constant.

## Tangent planes and normal vectors
For a surface F(x, y, z) = c, the tangent plane at P(x₀, y₀, z₀) has normal ∇F(P):

**F_x(x₀)(x − x₀) + F_y(y₀)(y − y₀) + F_z(z₀)(z − z₀) = 0**

For z = f(x, y), the tangent plane is

**z − z₀ = f_x(x₀, y₀)(x − x₀) + f_y(x₀, y₀)(y − y₀)**

and a normal vector is (f_x, f_y, −1) or (−f_x, −f_y, 1).

**Exam tip:** For acceleration, compute a_T = (v·a)/|v| first; a_N then follows from √(|a|² − a_T²), avoiding a cross product.

## Quick self-check
1. What is the unit tangent vector? T = r′/|r′|.
2. State the formula for the directional derivative. D_u f = ∇f · u.
3. How do you find a normal vector to z = f(x, y)? Use (f_x, f_y, −1).
