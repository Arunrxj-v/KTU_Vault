# Comprehensive Course Work (MET308) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview

This module revises fluid mechanics for the comprehensive examination: fluid properties and viscosity, fluid statics, the kinematics of flow, the fundamental equations of fluid motion, and viscous flow in pipes.

## Fluids and continuum, physical properties

- A fluid is a substance that deforms continuously under shear stress; the continuum assumption treats it as a continuous medium.
- Key properties: density `ρ`, specific weight `γ = ρg`, specific gravity, viscosity `μ`, kinematic viscosity `ν = μ/ρ`, compressibility, surface tension and vapour pressure.
- Viscosity arises from cohesion and momentum exchange between fluid layers and decreases with temperature for liquids but increases for gases.
- Ideal fluids are inviscid and incompressible; real fluids have viscosity and compressibility.

**Exam tip:** Distinguish dynamic viscosity `μ` (Pa·s) from kinematic viscosity `ν` (m²/s).

## Newton's law of viscosity, Newtonian and non-Newtonian fluids

- `τ = μ (du/dy)`: shear stress is proportional to the velocity gradient for a Newtonian fluid.
- Newtonian fluids (water, air, oil) have constant `μ`; non-Newtonian fluids (paints, blood, polymer melts) do not.
- Common non-Newtonian behaviours: pseudoplastic (shear thinning), dilatant (shear thickening), Bingham plastic and viscoplastic.
- In a pipe, the velocity profile is parabolic for laminar flow of a Newtonian fluid.

## Fluid statics

- Hydrostatic law: `dp/dz = -ρg`, giving `p = p0 + ρgh` for a constant-density fluid.
- Manometers measure pressure from liquid columns; the U-tube and inclined manometer are standard.
- Force on a plane/curved surface is found by integrating pressure; the centre of pressure lies below the centroid for a horizontal plane.
- Buoyancy equals the weight of displaced fluid (Archimedes); stability depends on the relative positions of the centre of buoyancy and the metacentre.

**Exam tip:** A floating body is stable when the metacentre is above the centre of gravity.

## Kinematics of fluid flow

- Eulerian describes the field at fixed points (`v(x,y,z,t)`); Lagrangian follows individual particles.
- Flow classification: steady/unsteady, uniform/non-uniform, laminar/turbulent (Reynolds number), compressible/incompressible, rotational/irrotational.
- Streamlines are tangent to velocity, pathlines trace a particle and streaklines mark particles passing a point; in steady flow all coincide.
- A stream tube is bounded by streamlines; the stream function `ψ` satisfies continuity, and the velocity potential `φ` exists for irrotational flow.

## Equations of fluid dynamics

- Continuity (mass): `∂ρ/∂t + ∇·(ρv) = 0`; for incompressible flow, `∇·v = 0`.
- Momentum (Euler): `ρ Dv/Dt = -∇p + ρg`; Navier-Stokes adds viscosity.
- Energy equation accounts for pressure, kinetic and potential energy and losses.
- Bernoulli's equation along a streamline for steady ideal flow: `p/ρg + v²/2g + z = constant`.

**Exam tip:** Bernoulli is energy conservation per unit weight; it fails across a pump or with significant losses.

## Pipe flow - viscous flow, Hagen-Poiseuille and Darcy-Weisbach

- In laminar pipe flow the shear stress varies linearly with radius, `τ = (-dp/dx) r/2`, and the velocity profile is parabolic.
- Hagen-Poiseuille: `Q = πΔp d⁴ / (128 μ L)`; head loss `h_f = 32 μ v L / (ρ g d²)`.
- Darcy-Weisbach: `h_f = f (L/d)(v²/2g)`, with `f = 64/Re` for laminar flow; turbulent `f` depends on `Re` and roughness.
- Minor losses occur in fittings, valves and bends; Reynolds number `Re = ρvd/μ` determines the flow regime.

## Quick self-check

1. **What is the velocity profile in fully developed laminar pipe flow?** Parabolic.
2. **When is a floating body stable?** When its metacentre is above its centre of gravity.
3. **What does the Darcy-Weisbach equation calculate?** Major head loss due to friction in a pipe.
