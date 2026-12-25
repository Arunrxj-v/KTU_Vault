# HEAT AND MASS TRANSFER (MET302) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers thermal radiation: the basic laws, black, gray, diffuse and real surfaces, solid angle and intensity, shape factors, radiation exchange between surfaces, the electrical network analogy, radiation shields and conduction shape factors.

## Basic laws of radiation
Thermal radiation is electromagnetic energy emitted by all matter above absolute zero.
- **Stefan-Boltzmann law:** `Eb = sigma*T^4`, `sigma = 5.67e-8 W/m2K4` for a black body.
- **Planck's law** gives the spectral distribution `Eb_lambda(lambda,T)`.
- **Wien's displacement law:** `lambda_max*T = 2898 um*K` - hotter bodies peak at shorter wavelengths.
- **Kirchhoff's law:** at a given temperature and wavelength, `epsilon_lambda = alpha_lambda`; for a gray surface `epsilon = alpha`.

**Exam tip:** Remember that the sun (~5800 K) peaks in the visible range while room-temperature surfaces radiate in the infrared.

## Black, gray, diffuse and real surfaces
A **black body** absorbs all incident radiation (`alpha = 1`) and is the best emitter (`epsilon = 1`). A **gray surface** has constant spectral properties (`epsilon = alpha < 1`). A **diffuse surface** emits and reflects uniformly in all directions, independent of angle. **Real surfaces** have directional and spectral variation, described by emissivity, absorptivity, reflectivity and transmissivity, with `rho + alpha + tau = 1` (and `epsilon = alpha` at the same temperature).

**Exam tip:** Distinguish `Eb` (black-body emissive power) from `E = epsilon*sigma*T^4` (real surface) and from irradiation `G`.

## Solid angle and radiation intensity
The solid angle subtended by area `dAn` at distance `r` is `domega = dAn/r2`, measured in steradians (a hemisphere is `2*pi` sr). Radiation intensity is the power per unit projected area per unit solid angle: `I = dq/(dA*cos(theta)*domega)`. For a diffuse emitter `E = pi*I` - the factor `pi` comes from integrating `cos(theta)` over the hemisphere.
**Exam tip:** Do not confuse intensity with emissive power; the `pi` factor is a classic exam trap.

## Shape factors (view factors)
`F12` is the fraction of radiation leaving surface 1 that strikes surface 2:
`F12 = (1/A1) * integral integral (cos(theta1)*cos(theta2)/(pi*r2)) dA1 dA2`.

Useful properties:
- **Reciprocity:** `A1*F12 = A2*F21`
- **Summation:** `sum(Fij) = 1` for an enclosure
- **Convex/plane surface:** `Fii = 0` (for a flat or convex surface)

Standard results: infinite parallel plates `F12 = 1`; small surface in a large enclosure `F12 = 1`; two concentric cylinders `F12 = 1` and `F21 = A1/A2`.
**Exam tip:** Draw an enclosure and apply summation before attempting any integral.

## Radiation exchange between surfaces
For two gray, diffuse surfaces forming an enclosure:
`Q12 = sigma(T14 - T24) / [ (1-eps1)/(eps1*A1) + 1/(A1*F12) + (1-eps2)/(eps2*A2) ]`.

For two infinite parallel gray surfaces:
`q'' = sigma(T14 - T24)/(1/eps1 + 1/eps2 - 1)`.

**Electrical network analogy:** temperature difference is the potential, and the resistances are `(1-eps)/(eps*A)` (surface) and `1/(A*F)` (space). Networks can be extended to three or more surfaces.
**Exam tip:** Always sketch the resistance network; it makes multi-surface problems systematic.

## Radiation shields

A thin, highly reflective shield placed between two surfaces adds two surface resistances and one space resistance. For one shield of emissivity `eps_s` between two surfaces of emissivities `eps1`, `eps2`:
`q''_shielded = sigma(T14 - T24) / [1/eps1 + 1/eps2 + 2/eps_s - 2]`.
With `N` shields of the same emissivity as the walls, the heat flux falls to `q''/(N+1)`. This is why multilayer insulation works.

**Exam tip:** For equal emissivities, one shield halves the heat transfer - a quick check on your algebra.

## Conduction shape factor
For steady conduction in complex geometries, `Q = S*k*dT`, where `S` is the conduction shape factor in metres. Examples:
- Plane wall of area `A` and thickness `L`: `S = A/L`
- Buried pipe (length `L`, depth `z > D`): `S = 2*pi*L/ln(4z/D)`
- Buried sphere of radius `r` at depth `z`: `S = 4*pi*r/(1 - r/(2z))`

**Exam tip:** Shape factors are tabulated for standard configurations; match the geometry and boundary conditions carefully before using a table value.

## Quick self-check
1. State Wien's displacement law. Answer: `lambda_max*T = 2898 um*K`, so hotter surfaces peak at shorter wavelengths.
2. What is the shape factor from a small object to a large enclosure? Answer: `F12 = 1`, because essentially all radiation leaving the object strikes the enclosure.
3. How does one radiation shield affect heat transfer between two equal-emissivity walls? Answer: It halves the heat flux.
