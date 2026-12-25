# Mathematics for Electrical Science and Physical Science – 2 (GYMAT201) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module moves from scalar to vector calculus: derivatives of vector-valued functions, scalar and vector fields, the gradient and directional derivative, divergence and curl, and line integrals with the conservative-field ideas that connect them to potential functions.
## Vector-valued functions and their derivatives
A vector-valued function r(t) = ⟨x(t), y(t), z(t)⟩ traces a curve; its derivative r'(t) = ⟨x'(t), y'(t), z'(t)⟩ is tangent to the curve and represents velocity.
- The unit tangent is T = r'/|r'|.
- Differentiation is componentwise and obeys the product rules of the familiar calculus.
## Scalar and vector fields
A scalar field assigns a number to each point (temperature, potential); a vector field assigns a vector (velocity, electric field).
- Examples: φ(x, y, z) = x² + yz is a scalar field; F = ⟨−y, x⟩ is a vector field.
- Field lines sketch a vector field by following its direction.
## Gradient and directional derivative
For φ(x, y, z), grad φ = ∇φ = ⟨φ_x, φ_y, φ_z⟩ points in the direction of greatest increase.
- The directional derivative in unit direction u is D_u φ = ∇φ · u.
- ∇φ is perpendicular to level surfaces φ = constant.
- The maximum rate of increase is |∇φ|, in the direction ∇φ/|∇φ|.
**Exam tip:** normalize u before computing D_u φ.
## Divergence and curl
For F = ⟨P, Q, R⟩: div F = ∇·F = P_x + Q_y + R_z (a scalar); curl F = ∇×F (a vector).
- div F measures source strength; a field with div F = 0 is solenoidal.
- curl F measures rotation; a field with curl F = 0 is irrotational.
- Identities: curl(∇φ) = 0 and div(curl F) = 0.
## Line integrals and work
∫_C F · dr = ∫_C (P dx + Q dy + R dz) sums the component of F along C; it equals the work done by F along the path.
- Parametrize C by r(t), a ≤ t ≤ b, and evaluate ∫_a^b F(r(t)) · r'(t) dt.
- For a scalar field, ∫_C f ds uses ds = |r'(t)| dt.
## Conservative fields and potential functions
F is conservative if F = ∇φ for some potential φ.
- Equivalent conditions (simply connected domain): path-independent line integrals, ∮ F·dr = 0, and curl F = 0.
- If φ exists, ∫_A^B F·dr = φ(B) − φ(A), the fundamental theorem for line integrals.
- Example: F = ⟨2x, 2y⟩ = ∇(x² + y²), so the integral from (0,0) to (1,1) is 2.
## Quick self-check
1. What is ∇φ for φ = x²y? ⟨2xy, x²⟩.
2. Compute curl of F = ⟨−y, x, 0⟩. ⟨0, 0, 2⟩.
3. When is a line integral of F independent of path? When F = ∇φ on a simply connected domain.
