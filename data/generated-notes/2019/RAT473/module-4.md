# Fundamentals Of Momentum (RAT473) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module applies momentum principles to real flows: pipe friction and head loss, boundary layers and drag, and the meters used to measure flow. It closes the subject by connecting the conservation laws to engineering practice.

## Pipe flow and head loss
Real flow in pipes loses energy to friction and fittings.

- **Darcy-Weisbach equation:** h_f = f (L/D) (V^2/2g), where f is the friction factor.
- For laminar flow f = 64/Re; for turbulent flow f is read from the **Moody chart** or computed with Colebrook / Haaland equations.
- **Minor losses:** h_m = K V^2/2g for valves, bends, expansions and entrances.
- The **energy grade line (EGL)** and **hydraulic grade line (HGL)** visualise the energy budget along a pipeline.
- Pipes in series add head losses; pipes in parallel split the discharge while sharing the same head loss.

**Exam tip:** Always convert discharge to velocity with V = 4Q/(pi D^2) before computing h_f, and keep units consistent.

## Boundary layers and drag
When a fluid passes a solid, a thin layer forms where velocity rises from zero (no-slip) to the free-stream value.

- Boundary-layer thickness delta grows along the plate; flow can be laminar, transitional or turbulent.
- The **displacement thickness** delta* and **momentum thickness** theta quantify the lost mass and momentum fluxes.
- Skin friction drag is D_f = 0.5 rho V^2 A C_f; pressure drag arises from flow separation and the wake.
- Streamlining delays separation and reduces pressure drag; vortex shedding explains lift and vibration.

**Exam tip:** For a flat plate the classic result is C_f = 1.328/sqrt(Re_x) for laminar flow - quote the assumptions (zero pressure gradient, smooth plate).

## Flow measurement and momentum applications
- **Orifice meter and venturi meter** relate pressure drop to discharge: Q = C_d A2 sqrt(2 g h / (1 - (A2/A1)^2)).
- **Rotameters** measure by balancing weight and drag of a float.
- **Pumps and turbines** exchange shaft work with the flow; the Euler turbomachine equation comes straight from angular momentum: W = rho Q (U2 Vt2 - U1 Vt1).
- Momentum analysis sizes thrust blocks for pipe bends and computes jet forces on Pelton wheels.

## Quick self-check
1. What is the friction factor for laminar pipe flow at Re = 1600? - f = 64/Re = 0.04.
2. What causes a boundary layer to separate? - An adverse pressure gradient that reverses near-wall flow, forming a wake.
3. Why is a venturi meter usually preferred to an orifice meter? - Lower permanent pressure loss thanks to smooth contraction.
