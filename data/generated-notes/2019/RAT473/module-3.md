# Fundamentals Of Momentum (RAT473) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module develops the momentum equation - the core of the subject. It moves from Euler's equation for ideal flow to the Reynolds transport theorem for control volumes, Bernoulli's equation, and the Navier-Stokes equations for viscous flow.

## Forces and the momentum equation
Newton's second law applied to a fluid control volume:

- Sum F = d/dt(integral rho V dV) + integral rho V (V . n) dA.
- For steady flow through a control volume with one inlet and one outlet: Sum F = rho Q (V_out - V_in), a vector equation.
- Forces include pressure on faces, gravity (weight), and shear/friction on walls.
- Applications: force on pipe bends, nozzles, vanes, jets striking plates, and thrust of rockets.

**Exam tip:** Choose the control volume first, draw all forces with arrows, then apply the x- and y-components separately. Many marks are lost by forgetting pressure forces on the inlet/outlet.

## Euler and Bernoulli equations
For inviscid, steady, incompressible flow along a streamline, Euler's equation is:

dp/rho + V dV + g dz = 0

Integrating gives **Bernoulli's equation**:

p/rho + V^2/2 + g z = constant

- Each term is energy per unit mass: pressure, kinetic and potential.
- It expresses conservation of energy along a streamline for frictionless flow.
- A **pitot tube** uses stagnation pressure p0 = p + rho V^2/2 to measure speed.
- Real flows need a head-loss term h_f: p1/(rho g) + V1^2/(2g) + z1 = p2/(rho g) + V2^2/(2g) + z2 + h_f.

**Exam tip:** Bernoulli is often valid along a streamline but not across streamlines when vorticity is present - state the assumptions explicitly.

## Navier-Stokes equations
Adding viscous (Newtonian) stresses to the momentum balance gives the Navier-Stokes equations:

rho (dV/dt + V . grad V) = -grad p + mu grad^2 V + rho g

- They are non-linear partial differential equations - exact solutions exist only for special cases (Couette flow, Poiseuille flow, flow around a sphere at low Re).
- For turbulent flow, Reynolds averaging introduces the Reynolds stresses, which must be modelled (k-epsilon, k-omega, LES).
- Computational fluid dynamics (CFD) discretises these equations on a mesh and solves them numerically.

## Quick self-check
1. State the steady-flow momentum equation for a pipe bend in words. - The net force on the fluid equals mass flow rate times the vector change in velocity.
2. What are Bernoulli's key assumptions? - Steady, incompressible, inviscid flow along a streamline.
3. What does the viscous term in Navier-Stokes represent? - Momentum diffusion due to viscosity (internal friction).
