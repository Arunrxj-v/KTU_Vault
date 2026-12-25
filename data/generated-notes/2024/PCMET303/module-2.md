# Fluid Mechanics and Machinery (PCMET303) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module treats fluids in motion. It covers the description of flow, the kinematic tools used to visualise it, the governing equations of fluid dynamics, and the instruments that measure flow rate and velocity.

## Types of flow and description of fluid motion
- **Steady flow:** properties at a point do not change with time; **unsteady flow:** they do.
- **Uniform flow:** velocity is the same over every cross-section; **non-uniform:** it varies.
- **Laminar flow** is orderly and viscous; **turbulent flow** is chaotic with eddies.
- A flow is **incompressible** when density changes are negligible, and **ideal** when viscosity is ignored.
- In the **Lagrangian** approach one follows a particle; in the **Eulerian** approach one watches fixed points in space.

## Material derivative, velocity and acceleration
The acceleration of a fluid particle is the material derivative of velocity:
a = ∂V/∂t + (V · ∇)V
- ∂V/∂t is the local acceleration; the (V · ∇)V term is the convective acceleration.
- In Cartesian form: a_x = ∂u/∂t + u ∂u/∂x + v ∂u/∂y + w ∂u/∂z.

## Streamlines, path lines and streak lines
- **Streamline:** curve everywhere tangent to the instantaneous velocity field.
- **Path line:** actual trajectory traced by a particle over time.
- **Streak line:** locus of particles that passed a given point earlier (visible dye line).
- For steady flow all three coincide; a **stream tube** is bounded by streamlines and has no flow across its walls.

## Stream function and velocity potential
- For incompressible 2-D flow, the **stream function** ψ satisfies u = ∂ψ/∂y, v = -∂ψ/∂x; constant ψ lines are streamlines, and the flow rate between two streamlines equals Δψ.
- For irrotational flow, the **velocity potential** φ satisfies V = ∇φ; lines of constant φ are equipotential lines, orthogonal to streamlines.
- A **flow net** is the orthogonal grid of streamlines and equipotentials; each square carries equal discharge.
- ψ exists for any 2-D incompressible flow; φ exists only for irrotational flow.

## Continuity equation
Conservation of mass for a control volume:
∂ρ/∂t + ∇ · (ρV) = 0
- Steady incompressible flow through a pipe: A₁V₁ = A₂V₂.
- Example: a 0.1 m² pipe at 2 m/s feeding a 0.05 m² section gives V₂ = 4 m/s.

## Euler's and Bernoulli's equations
For steady, inviscid flow along a streamline:
dp/ρ + VdV + g dz = 0 (Euler)
p/(ρg) + V²/(2g) + z = constant (Bernoulli)
- The three terms are pressure head, velocity head and datum head; their sum is the total head.
- Bernoulli assumes steady, incompressible, frictionless flow along a streamline; real flows add a loss term h_L.

**Exam tip:** Before applying Bernoulli, carefully choose two points and a datum; include losses and pump/work terms where the flow is real.

## Flow measuring instruments
- **Pitot tube:** stagnation pressure vs static pressure gives V = √(2gh).
- **Venturimeter:** Q = C_d A₁A₂√(2gh)/√(A₂² - A₁²), with h the manometer reading converted to liquid head.
- **Orificemeter:** same discharge equation with the orifice area and its coefficient of discharge.
- **Notches:** rectangular Q = (2/3) C_d b √(2g) H^{3/2}; triangular Q = (8/15) C_d tan(θ/2) √(2g) H^{5/2}.

## Quick self-check
1. What is the difference between a streamline and a path line? - A streamline is instantaneous and tangent to velocity; a path line is a particle's trajectory over time.
2. State the continuity equation for steady incompressible pipe flow. - A₁V₁ = A₂V₂.
3. Which assumption makes velocity potential exist? - Irrotational flow.
