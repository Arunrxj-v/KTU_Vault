# Fluid Mechanics (PCCET302) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers fluid kinematics (describing motion, flow types, continuity, velocity and acceleration, streamlines and flow nets) and fluid dynamics (Bernoulli's equation and its applications, momentum equation and forces on pipe bends).

## Methods of describing fluid motion
- Lagrangian: follow an individual fluid particle and describe its history.
- Eulerian: fix attention on a point in space and describe the velocity field v(x, y, z, t) - the usual engineering approach.

## Types of fluid flow
Steady/unsteady (no/yes time variation at a point), uniform/non-uniform (velocity does not/does vary along the path), laminar/turbulent, compressible/incompressible, rotational/irrotational, one-, two- and three-dimensional.

## Continuity equation
Conservation of mass. For steady incompressible flow:
- One dimension: A1V1 = A2V2.
- Two dimensions: ∂u/∂x + ∂v/∂y = 0.
- Three dimensions: ∂u/∂x + ∂v/∂y + ∂w/∂z = 0.
- General compressible form: ∂ρ/∂t + ∇·(ρv) = 0.

## Velocity and acceleration
For a velocity field, acceleration has a local (∂v/∂t) and a convective term ((v·∇)v). In Cartesian components: ax = ∂u/∂t + u∂u/∂x + v∂u/∂y + w∂u/∂z, with similar expressions for ay and az.

## Streamline, pathline and streakline
- Streamline: tangent to the velocity at an instant.
- Pathline: trace of one particle over time.
- Streakline: locus of particles that passed a point.
They coincide for steady flow.

## Velocity potential, stream function and flow net
- Stream function ψ: u = ∂ψ/∂y, v = −∂ψ/∂x (2-D); lines of constant ψ are streamlines; it exists for incompressible flow.
- Velocity potential φ: v = ∇φ; exists for irrotational flow.
- Flow net: orthogonal network of streamlines and equipotential lines; flow per unit depth between adjacent streamlines Δq = Δψ, and the number of potential drops relates to the head.

## Fluid dynamics and Bernoulli's equation
Forces on a fluid element: gravity, pressure, shear (viscosity).
From Euler's equation (inviscid) along a streamline: dp/ρ + g dz + v dv = 0, which integrates to **p/ρg + z + v²/2g = constant**. Assumptions: steady, incompressible, inviscid, irrotational or along a streamline.

## Applications of Bernoulli's equation
- Venturimeter: Q = Cd A1A2 √(2gH)/√(A1² − A2²), with H the piezometric head difference.
- Orifice meter: similar, Q = Cd A0 √(2gH)/√(1 − (A0/A1)²).
- Pitot tube: stagnation pressure, v = √(2g Δh) or √(2Δp/ρ).
**Exam tip:** Derive the Venturimeter discharge equation by combining Bernoulli and continuity - a repeat favourite.

## Momentum equation and forces on pipe bends
For a control volume, ΣF = ρQ (v_out − v_in) (steady).
- Forces on a bend: apply the momentum equation to the control volume between the two sections. With Rx, Ry the forces of the bend on the fluid: p1A1 − p2A2 cos θ + Rx = ρQ(v2 cos θ − v1) and −p2A2 sin θ + Ry = ρQ(v2 sin θ). The force of the fluid on the bend is equal and opposite.
- Supports must carry the resultant; reducing elbow forces are used in pipe layout.

## Quick self-check
1. Streamline vs pathline? - A streamline is instantaneous and tangent to the velocity; a pathline is the trajectory of one particle over time.
2. What is Bernoulli's equation for? - Energy conservation along a streamline in steady, incompressible, inviscid flow.
3. Venturimeter discharge? - Q = Cd A1A2√(2gH)/√(A1² − A2²).
