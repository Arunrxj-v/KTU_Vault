# Transport Phenomena in Processes (CH401) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module treats momentum transport: how velocity fields are obtained from shell balances and the equations of motion, how fluids are classified by their rheology, and how laminar and turbulent flow differ. It ends with boundary-layer concepts that later connect momentum transport to heat and mass transfer.

## Fluid behaviour and rheology
A fluid is a substance that deforms continuously under shear. Viscosity measures its resistance to that deformation.

- **Newtonian fluids** have constant μ, so τ = μ (du/dy); water and air are examples.
- **Shear-thinning (pseudoplastic)** fluids have apparent viscosity that falls with shear rate - polymer solutions, paints.
- **Shear-thickening (dilatant)** fluids have apparent viscosity that rises with shear rate - corn starch suspensions.
- **Bingham plastics** require a yield stress before flow starts - toothpaste, drilling mud.

The power-law model τ = K (du/dy)^n fits many non-Newtonian fluids: n < 1 shear-thinning, n > 1 shear-thickening, n = 1 Newtonian with μ = K.

**Exam tip:** be able to sketch the shear stress vs shear rate curve for Newtonian, pseudoplastic, dilatant and Bingham fluids.

## Shell momentum balance
The shell balance is the backbone of transport derivations.

1. Choose a thin shell of thickness Δx perpendicular to the direction of transport.
2. Apply the momentum balance: rate in - rate out + forces = accumulation; at steady state accumulation is zero.
3. Insert the flux law and divide by the shell volume, letting Δx → 0 to get a differential equation.
4. Integrate with boundary conditions (no-slip at a wall, symmetry at a centreline, known stress at a free surface).

For flow in a circular tube of radius R this gives the parabolic velocity profile u(r) = (Δp / 4μL)(R² - r²), with the Hagen-Poiseuille result Q = πR⁴Δp / (8μL) and maximum velocity on the axis.

**Exam tip:** the same recipe gives the velocity profile for falling films, flow between parallel plates, and annular flow - only the geometry changes.

## Equations of motion and the Navier-Stokes equations
The general momentum balance for a Newtonian fluid with constant density is the Navier-Stokes equation:

ρ (∂v/∂t + v·∇v) = -∇p + μ∇²v + ρg

The left side is inertial (local plus convective acceleration); the right side is pressure force, viscous force and gravity. With ρ constant and a divergence-free velocity field, the continuity equation is ∇·v = 0.

- Euler's equation is the inviscid limit (μ = 0).
- The Reynolds number Re = ρvD/μ measures inertia against viscosity.
- Laminar flow in a pipe persists up to Re ≈ 2100; turbulent flow is usual above Re ≈ 4000, with a transitional range between.

## Laminar and turbulent flow
In laminar flow, fluid moves in smooth layers and the velocity profile is analytically known. In turbulent flow, chaotic eddies mix the fluid and the instantaneous velocity fluctuates about a mean value.

- Turbulent velocity can be split as v = v̄ + v′, with the Reynolds stress from the fluctuating component.
- The friction factor f for a pipe is defined by Δp = 4f (L/D)(ρv²/2); for laminar flow f = 16/Re, and for turbulent flow the Moody chart or Blasius-type correlations are used.
- Turbulence greatly enhances heat and mass transfer, which is exploited in process equipment.

## Boundary layers
Near a solid surface, the velocity changes from zero (no-slip) to the free-stream value across a thin boundary layer of thickness δ(x).

- Blasius solution for a flat plate: δ/x ≈ 5/√Re_x.
- Within the layer, the dominant balance is inertia against viscous diffusion.
- Separation occurs when an adverse pressure gradient makes the near-wall flow reverse, producing wakes and increased drag.

**Exam tip:** the boundary-layer idea - a thin region where gradients are steep - reappears as the thermal boundary layer and the concentration boundary layer in Modules 3 and 4.

## Quick self-check
1. **State the Hagen-Poiseuille formula and its assumptions.** Answer: Q = πR⁴Δp/(8μL) for steady, laminar, incompressible flow of a Newtonian fluid in a horizontal circular tube.
2. **What does the Reynolds number physically represent?** Answer: the ratio of inertial to viscous forces; it controls the laminar-turbulent transition.
3. **Write the Navier-Stokes equation for constant density.** Answer: ρ(∂v/∂t + v·∇v) = -∇p + μ∇²v + ρg.
