# HEAT TRANSFER OPERATIONS (CHT204) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces the three modes of heat transfer and the properties that govern them, then develops steady conduction through plane, cylindrical and spherical walls, including the electrical analogy, overall heat transfer coefficient and critical insulation radius. It closes with lumped-capacitance transient analysis.

## Basic concepts and modes of heat transfer
Heat transfer is thermal energy in transit because of a temperature difference.
- Conduction: by molecular vibration and free electrons - **q = -k A dT/dx** (Fourier).
- Convection: between a surface and a moving fluid - **q = h A (Ts - Tf)** (Newton).
- Radiation: by electromagnetic waves, no medium needed - **q = epsilon sigma A (T1^4 - T2^4)**.
- Applications: heat exchangers, evaporators, boilers.
**Exam tip:** Know the law and the constant of each mode.

## Material properties
- Thermal conductivity k [W/(m K)]: ability to conduct heat; solids > liquids > gases.
- Thermal diffusivity alpha = k/(rho cp): how quickly temperature changes propagate; low alpha suits insulation.
- Specific heat capacity cp: energy per unit mass per kelvin; important in transients.
- Isotropic materials have direction-independent k; anisotropic ones (wood, composites, crystals) have a tensor k.
- For most metals k falls with temperature; for gases it rises.
**Exam tip:** Define thermal diffusivity and explain its role in insulation selection.

## General heat conduction equation
From an energy balance on a differential element:
**d/dx(k dT/dx) + d/dy(k dT/dy) + d/dz(k dT/dz) + q_gen = rho cp dT/dt**
- Steady, constant k, no generation: Laplace equation (the second derivatives sum to zero).
- One-dimensional steady with generation: d2T/dx2 + q_gen/k = 0.
- Cylindrical: (1/r) d/dr(r dT/dr) + ... + q_gen/k = (1/alpha) dT/dt.
- Assumptions: homogeneous, isotropic, uniform generation.
**Exam tip:** Practise the Cartesian derivation with the control-volume sketch.

## Plane, cylindrical and spherical walls
- Plane: q = k A (T1 - T2)/L, R = L/(k A).
- Cylinder: q = 2 pi k L (T1 - T2)/ln(r2/r1), R = ln(r2/r1)/(2 pi k L).
- Sphere: q = 4 pi k r1 r2 (T1 - T2)/(r2 - r1), R = (r2 - r1)/(4 pi k r1 r2).
- Example: a 0.2 m brick wall (k = 0.7) of 1 m2 with a 20 K difference passes q = 70 W.
**Exam tip:** Memorise the three resistances; q = dT/R does the rest.

## Composite walls, electrical analogy and overall heat transfer coefficient
- Series resistances add: R_total = R_conv1 + R_walls + R_conv2, and q = (T_hot - T_cold)/R_total.
- For a plane wall: **1/U = 1/h1 + L1/k1 + L2/k2 + ... + 1/h2**, with q = U A dT.
- Analogy: thermal resistance <-> electrical resistance, temperature difference <-> voltage.
- The largest resistance controls - insulation helps little when convection dominates.
**Exam tip:** Draw the resistance network; method marks survive arithmetic slips.

## Critical radius of insulation
Adding insulation adds conduction resistance but removes convection resistance.
- Cylinder: **r_cr = k/h**; sphere: **r_cr = 2k/h**.
- Below r_cr, heat loss rises with insulation until r = r_cr, then falls; above r_cr, insulation always reduces loss.
- Hence very thin wires can lose more heat when insulated.
**Exam tip:** Derive r_cr by minimising R_total and name the two competing resistances.

## Unsteady conduction: lumped capacitance
When internal resistance is negligible compared with surface resistance:
**dT/dt = -(h A/(rho V cp))(T - T_inf)**, so **(T - T_inf)/(T0 - T_inf) = exp(-t/tau)**, with **tau = rho V cp/(h A)**.
- Validity: **Biot number Bi = h Lc/k < 0.1**, with Lc = V/A.
- **Fourier number Fo = alpha t/Lc^2** is dimensionless time.
- Example: a small thermocouple bead (Bi << 0.1) cools exponentially with time constant tau.
**Exam tip:** Check Bi < 0.1 before using lumped analysis; otherwise use Heisler charts.

## Quick self-check
1. State Fourier's law for one-dimensional conduction. - q = -k A dT/dx.
2. What is the critical radius for a cylinder? - r_cr = k/h.
3. When is lumped analysis valid? - When Bi = h Lc/k < 0.1.
