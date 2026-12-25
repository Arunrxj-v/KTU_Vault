# HEAT AND MASS TRANSFER (MET302) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module develops conduction heat transfer: the modes and laws of heat transfer, the general conduction equation, one-dimensional steady conduction, extended surfaces (fins), transient lumped analysis and an introduction to finite differences. These ideas underpin the convection and radiation modules that follow.

## Modes of heat transfer and the governing laws
Heat transfer is energy in transit because of a temperature difference. There are three modes:
- **Conduction** - molecular diffusion of energy inside a medium: `q = -kA dT/dx` (Fourier's law).
- **Convection** - energy transport between a surface and a moving fluid: `q = hA(Ts - Tinf)` (Newton's law of cooling).
- **Radiation** - electromagnetic emission from surfaces: `q = eps*sigma*A(Ts^4 - Tsurr^4)` (Stefan-Boltzmann law).

Thermal conductivity `k` is a material property (metals roughly 10-400 W/mK, liquids 0.1-1, gases 0.01-0.1). The convection coefficient `h` depends on the flow, while the overall heat transfer coefficient `U` combines all resistances: `1/UA = sum(R)`.
**Exam tip:** Be able to compare the three modes and quote typical conductivities; radiation needs no medium.

## General heat conduction equation
An energy balance on a differential element gives the three-dimensional Cartesian form:
`d/dx(k dT/dx) + d/dy(k dT/dy) + d/dz(k dT/dz) + qgen = rho*c*dT/dt`.

For constant `k`: `d2T/dx2 + d2T/dy2 + d2T/dz2 + qgen/k = (1/alpha) dT/dt`, where `alpha = k/(rho*c)` is the thermal diffusivity. Cylindrical and spherical forms replace the space derivatives by `(1/r)d/dr(r dT/dr)` and `(1/r2)d/dr(r2 dT/dr)` respectively. The problem also needs an initial condition `T(x,0)` and boundary conditions of Dirichlet (fixed temperature), Neumann (fixed heat flux/insulated) or Robin (convection).
**Exam tip:** The plane-wall derivation is explicitly required in the syllabus - practise drawing the element with all energy terms.

## One-dimensional steady conduction
Using the thermal resistance concept:
- Plane wall: `R = L/(kA)`
- Cylinder: `R = ln(r2/r1)/(2*pi*k*L)`
- Sphere: `R = (1/r1 - 1/r2)/(4*pi*k)`

Composite walls add resistances in series and `U = 1/(R_total*A)`.

The **critical radius of insulation** is `rc = k/h` for a cylinder (`2k/h` for a sphere). Adding insulation increases heat loss until the outer radius reaches `rc`, and reduces it beyond that. Conduction with uniform heat generation (electrical wire, nuclear fuel) gives, for a plane wall, `T(x) = Ts + (qgen/2k)(L2 - x2)`, with the maximum at the centre.
**Exam tip:** When asked whether to add insulation, compare the current radius with `rc` before answering.

## Transient conduction and lumped system analysis
Lumped capacitance assumes a uniform temperature inside the body and is valid when `Bi = h*Lc/k < 0.1` (`Lc = V/As`). The energy balance `-h*As(T - Tinf) = rho*V*c*dT/dt` integrates to:
`(T - Tinf)/(Ti - Tinf) = exp(-t/tau)`, with time constant `tau = rho*V*c/(h*As)`.

When `Bi` is larger, internal gradients cannot be ignored and solutions use the Fourier number `Fo = alpha*t/L2` with Heisler/Gurney-Lurie charts or one-term approximations.
**Exam tip:** Always compute the Biot number first; it decides which method is allowed.

## Extended surfaces (fins)
Fins increase area for a given base. Common classifications are rectangular straight, pin, annular, tapered and triangular fins. For a rectangular fin of thickness `t` with an insulated tip, `m = sqrt(2h/(k*t))` and:
`(T - Tinf)/(Tb - Tinf) = cosh[m(L-x)]/cosh(mL)`
`qfin = sqrt(h*P*k*Ac)*(Tb - Tinf)*tanh(mL)`

Fin efficiency is `eta = tanh(mL)/(mL)` and fin effectiveness is `epsilon = qfin/(h*Ab*thetab)`; a fin is normally justified when `epsilon > 2`.
**Exam tip:** For a very long fin `tanh(mL) -> 1`; know both the insulated-tip and infinite-fin results.

## Finite difference method
The derivatives are replaced by differences on a grid. For an interior node with no generation:
`Tm,n = (Tm+1,n + Tm-1,n + Tm,n+1 + Tm,n-1)/4`.
Boundary nodes use one-sided differences or half-sized control volumes, and the resulting linear equations are solved by elimination or iteration.
**Exam tip:** Practise the convection corner node - it combines conduction from two neighbours with `h` on both exposed faces.

## Quick self-check
1. Define thermal diffusivity and give its units. Answer: `alpha = k/(rho*c)`, m2/s - how quickly temperature changes propagate.
2. When is lumped capacitance valid? Answer: When `Bi = h*Lc/k < 0.1`, so internal resistance is negligible.
3. What is the critical radius of insulation? Answer: `rc = k/h` for a cylinder; up to it, adding insulation increases heat loss.
