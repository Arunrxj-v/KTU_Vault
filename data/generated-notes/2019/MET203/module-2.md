# Mechanics Of Fluids (MET203) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers fluid kinematics: the description of flow by streamlines, streaklines and pathlines, acceleration components, and the stream function and velocity potential that describe two-dimensional flows. It also introduces circulation as a measure of rotation in a flow field.

## Streamlines, Streaklines and Pathlines
- **Streamline:** a curve everywhere tangent to the instantaneous velocity field; no flow crosses it.
- **Streakline:** the locus of particles that have passed through a fixed point (what a dye injection shows).
- **Pathline:** the trajectory traced by a single particle over time.
In steady flow all three coincide; in unsteady flow they differ. Streamline equation: dx/u = dy/v = dz/w.

## Acceleration in a Fluid Flow
The material (total) acceleration is
**a = ∂V/∂t + (V·∇)V**,
- **Local acceleration** ∂V/∂t: change with time at a fixed point.
- **Convective acceleration** (V·∇)V: change due to movement to a new position, e.g. u ∂u/∂x + v ∂u/∂y for the x-component.
In steady flow the local term vanishes; in uniform flow the convective term vanishes.

## Stream Function
For a 2-D incompressible flow, ψ(x, y) is defined so that
**u = ∂ψ/∂y, v = −∂ψ/∂x**,
and it automatically satisfies the continuity equation ∂u/∂x + ∂v/∂y = 0.
- Curves ψ = constant are streamlines.
- The discharge per unit width between two streamlines is Δψ = ψ₂ − ψ₁.
- For irrotational flow, ∇²ψ = 0.
Example: ψ = 4xy gives u = 4x, v = −4y (in m/s if ψ is in m²/s and x, y in m); the volume flow per unit width between two points is their ψ difference.

## Velocity Potential
For irrotational flow, a velocity potential φ exists with
**V = ∇φ**, i.e. u = ∂φ/∂x, v = ∂φ/∂y, w = ∂φ/∂z.
- A flow is irrotational exactly when curl V = 0, which is automatic if V = ∇φ.
- Incompressible flow gives Laplace's equation ∇²φ = 0.
- Valid potential functions: φ = 2x + 5y (uniform flow, ∇²φ = 0); but φ = 4x² − 5y² has ∇²φ = 8 − 10 = −2 ≠ 0, so it is not valid for incompressible flow.
- Equipotential lines are orthogonal to streamlines.

## Circulation
**Γ = ∮_C V · dr = ∬_S (curl V) · n dS** (by Stokes' theorem).
It measures the rotation of the fluid along a closed curve C; for irrotational flow Γ = 0 around any reducible loop. For a rectangular path in a given velocity field, evaluate the line integral along the four sides.
Example: for u = x², v = −2xy around the rectangle (1,1)-(2,1)-(2,2)-(1,2), Γ = ∮ (u dx + v dy), computed side by side.

**Exam tip:** Stream function exists for any 2-D incompressible flow; the potential exists only if the flow is irrotational.

## Quick self-check
1. *Distinguish streamline and pathline.* - A streamline is tangent to the instantaneous velocity field; a pathline is the actual trajectory of one particle.
2. *What does ψ = constant represent?* - A streamline.
3. *What is the condition for a potential function to exist?* - The flow must be irrotational (curl V = 0).
