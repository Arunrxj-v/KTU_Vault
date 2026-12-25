# HEAT TRANSFER OPERATIONS (CHT204) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module develops convective heat transfer - mechanism, boundary layers, dimensional analysis and correlations for forced and natural convection - and introduces thermal radiation: properties, black-body laws, view factors and exchange between gray surfaces.

## Convection mechanism and boundary layers
Convection moves heat between a surface and a fluid by combined conduction and bulk motion.
- Forced convection: an external agent drives the flow; natural convection: buoyancy drives it.
- Velocity boundary layer: from zero at the no-slip wall to the free-stream value; thickness delta grows with x.
- Thermal boundary layer: region of temperature variation, thickness delta_t; for a flat plate delta/delta_t ~ Pr^(1/3), equal when Pr ~ 1 (gases).
**Exam tip:** Sketch both layers on a flat plate.

## Dimensionless numbers and Buckingham's pi theorem
- Re = rho u L/mu (inertia/viscous), Pr = mu cp/k (momentum/thermal diffusivity), Nu = h L/k, Gr = g beta dT L^3/nu^2, Ra = Gr Pr, St = Nu/(Re Pr).
- Buckingham: n variables with m fundamental dimensions give n - m pi groups.
- Forced convection in a tube: h = f(D, rho, mu, cp, k, u) - 7 variables, 4 dimensions - 3 groups: Nu = f(Re, Pr).
**Exam tip:** Choose repeating variables that contain all dimensions.

## Forced convection correlations
- Tube, laminar fully developed: Nu = 3.66 (constant Ts) or 4.36 (constant flux); entry length ~0.05 Re Pr D.
- Turbulent tube (Dittus-Boelter): **Nu = 0.023 Re^0.8 Pr^n** (n = 0.4 heating, 0.3 cooling) for Re > 10^4, 0.7 < Pr < 160, L/D > 10.
- Flat plate: laminar Nu = 0.664 Re^0.5 Pr^(1/3); turbulent Nu = 0.037 Re^0.8 Pr^(1/3).
**Exam tip:** Check the validity range before substituting.

## Natural convection
- Vertical plate: laminar (Ra < 10^9) Nu = 0.59 Ra^0.25; turbulent Nu = 0.1 Ra^(1/3); L is the height.
- Horizontal plate: heated up Nu = 0.54 Ra^0.25; heated down Nu = 0.27 Ra^0.25; horizontal cylinder Nu = 0.53 Ra^0.25.
- Grashof compares buoyancy with viscous forces; Rayleigh compares buoyancy-driven convection with conduction.
**Exam tip:** Match the correlation to the surface orientation and characteristic length.

## Momentum-heat transfer analogies
- Reynolds (Pr = 1): Nu = Re f/2.
- Prandtl: Nu = (f/2) Re Pr/(1 + 5(f/2)^0.5 (Pr - 1)).
- Colburn: **j_H = St Pr^(2/3) = f/2**.
- Value: friction data predict heat transfer and vice versa.

## Radiation fundamentals and properties
- Spectral emissive power E_lambda; total emissive power E; emissivity epsilon = E/E_black.
- Irradiation G: incident radiation; radiosity J: leaving radiation (emitted + reflected).
- Absorptivity alpha, reflectivity rho, transmissivity tau with alpha + rho + tau = 1; gray surfaces have alpha = epsilon (Kirchhoff).
- Black body: alpha = epsilon = 1; gray body: epsilon < 1, independent of wavelength.
**Exam tip:** For an opaque gray surface, J = epsilon Eb + (1 - epsilon) G.

## Black-body laws and view factor
- Planck's law: E_b,lambda = C1 lambda^-5/(exp(C2/(lambda T)) - 1).
- Wien: lambda_max T = 2898 micrometer K.
- Stefan-Boltzmann: **E_b = sigma T^4**, sigma = 5.67 x 10^-8 W/(m2 K4).
- View factor F_ij: fraction of radiation from i intercepted by j; reciprocity A_i F_ij = A_j F_ji; summation: sum_j F_ij = 1.
**Exam tip:** Reciprocity plus summation solves most enclosure problems.

## Radiation between two large gray parallel planes
For infinite parallel plates:
**q/A = sigma (T1^4 - T2^4)/(1/epsilon1 + 1/epsilon2 - 1)**
- Derivation: radiosity balances J1 = epsilon1 sigma T1^4 + (1 - epsilon1) J2 and likewise J2; eliminate J1 and J2.
- A radiation shield reduces the exchange - the basis of reflective insulation.
**Exam tip:** Show the two radiosity equations before eliminating.

## Quick self-check
1. Define Nu, Re, Pr and Ra. - Dimensionless h; inertia/viscous force; momentum/thermal diffusivity; buoyancy-driven convection strength.
2. State Dittus-Boelter and its limits. - Nu = 0.023 Re^0.8 Pr^n, Re > 10^4, L/D > 10, 0.7 < Pr < 160.
3. Write the Stefan-Boltzmann law. - E_b = sigma T^4.
