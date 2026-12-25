# ENVIRONMENTAL ENGINEERING I (CE405) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the physical and chemical processes that remove suspended and colloidal impurities before filtration: plain sedimentation, coagulation and flocculation, and the design of sedimentation tanks and clariflocculators. It links the theory of particle settling to practical unit sizing.

## Plain sedimentation and settling theory
Sedimentation removes settleable solids by gravity in basins where the velocity is low enough for particles to reach the floor.
- Detention time: `t = V/Q = L B H / Q`
- Surface overflow rate: `v_s = Q/A = Q/(L B)`
- Horizontal velocity: `v_h = Q/(B H)`
- A particle is removed if its settling velocity `v_s >= v_h·H/L`, i.e. `v_s >= Q/A`.

Stokes' law for discrete particles:

`v_s = g (ρ_s − ρ_w) d² / (18 μ)`

where d is particle diameter, ρ_s and ρ_w the densities of particle and water, and μ the dynamic viscosity. It assumes laminar flow, spherical discrete particles and a dilute suspension.

Types of settling:
- **Type I (discrete/free settling):** particles do not change size or shape and settle independently - typical of grit removal; settling velocity is constant.
- **Type II (flocculent settling):** particles aggregate, so size and velocity increase with depth; efficiency is obtained from settling-column analysis, not Stokes alone.

(Type III, zonal settling, and Type IV, compression settling, occur mainly in sludge thickening.)

**Exam tip:** For Type I, the removed fraction is `v_s/SOR` for particles with `v_s < SOR`; all particles with `v_s >= SOR` are fully removed.

## Design of sedimentation tanks
- Rectangular: length = velocity x detention time, L/B about 3-5, depth about 2.5-4 m; check the surface overflow rate and weir loading.
- Circular: diameter fixed by the SOR, with a centre inlet and peripheral weir; check weir loading.
- Sludge-zone depth and freeboard are added to the settling depth.
- Design checks: detention time, SOR, horizontal velocity, and outlet weir loading.

## Coagulation and flocculation
Coagulation destabilises colloidal particles (clay, colour, algae) that carry a negative charge and never settle alone.
- Coagulants: alum `Al2(SO4)3·18H2O`, ferric chloride/sulphate, ferrous sulphate with lime, polyaluminium chloride, and polyelectrolytes.
- Mechanisms: charge neutralisation, adsorption and "sweep floc" with the metal-hydroxide precipitate.
- Rapid mix disperses coagulant: 1-2 minutes with velocity gradient G of about 250-1000 s⁻¹.
- Flocculation gently stirs to build flocs: 20-40 minutes, G about 10-75 s⁻¹, tapered towards the outlet.
- Velocity gradient: `G = sqrt(P/(μ V))`; the product `G·t` is the standard mixing criterion.
- The optimum dose is found by jar test.
**Exam tip:** Alum consumes alkalinity and lowers pH, so sufficient alkalinity must be present; lime is added when it is not.

## Clariflocculators
A clariflocculator combines flocculation and sedimentation in one unit: an inner circular flocculation zone with paddles surrounded by an outer settling zone with sludge scrapers. It saves space and handles flocs gently. Design checks are `G·t` in the flocculator, the SOR in the clarifier, and sludge withdrawal capacity.

## Quick self-check
1. State Stokes' law and one assumption. - v_s = g(ρ_s−ρ_w)d²/(18μ); it assumes spherical discrete particles in laminar flow.
2. How do Type I and Type II settling differ? - Type I is discrete free settling; Type II is flocculent settling where particles aggregate and velocity changes with depth.
3. What does G·t represent in flocculation design? - Mixing energy per unit volume applied over time, which governs floc formation.
