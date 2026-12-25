# ELECTROMAGNETICS (EE302) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the two static branches of electromagnetics: electrostatics, dealing with charges at rest, and magnetostatics, dealing with steady currents. It develops the fundamental laws, the field quantities they define, and the potentials and equations used to solve practical field problems. The module ends by assembling Maxwell's equations from these fundamental laws.

## Coulomb's Law
Coulomb's law gives the force between two point charges: F = (1/4πε0)(q1q2/r²) ar (N).
- The force acts along the line joining the charges; like charges repel and unlike charges attract.
- ε0 = 8.854 × 10⁻¹² F/m is the permittivity of free space.
- In a medium, replace ε0 by ε = εrε0.

**Exam tip:** Remember the inverse-square dependence and the unit-vector direction.

## Electric Field Intensity
Electric field intensity E is the force per unit charge: E = F/q (V/m or N/C).
- For a point charge at the origin: E = (q/4πε0r²) ar.
- By superposition, the field of several charges is the vector sum of their individual fields.
- Field lines start on positive charges and end on negative charges.

## Electric Flux and Flux Density
Electric flux ψ through a surface is ∫ D·dS, where D is the electric flux density (C/m²).
- In free space D = ε0E; in a dielectric D = εE.
- π = Qenclosed for a closed surface (Gauss's law).
- Flux density is independent of the medium for a given free charge distribution, while E is not.

## Gauss's Law and Its Applications
Gauss's law states that the total flux out of a closed surface equals the enclosed charge: ∮S D·dS = Qenclosed.
- Infinite line charge ρL: D = (ρL/2πρ) aρ and E = (ρL/2περ) aρ.
- Infinite sheet charge ρs: D = (ρs/2) an, uniform on each side.
- Choosing a symmetric Gaussian surface (cylinder, pillbox, sphere) lets D be taken outside the integral.

**Exam tip:** Deriving the field of an infinite line and an infinite sheet is a standard long-answer question.

## Poisson's and Laplace's Equations
From ∇·D = ρv and D = εE = −ε∇V:
- Poisson's equation: ∇²V = −ρv/ε.
- Laplace's equation: ∇²V = 0 in charge-free regions.
Solutions with given boundary conditions give the potential and field in capacitors, cables and other structures; separation of variables and the method of images are standard solution techniques.

## Biot–Savart's Law
The magnetic field due to a current element is dH = (I dl × aR)/(4πR²).
- It gives the field at a point produced by a differential current element.
- Integrating over a conductor gives the total field; for an infinite straight wire, H = I/(2πρ) aφ.
- The direction follows the right-hand rule.

## Magnetic Field Intensity, Flux and Flux Density
- H (A/m) is the magnetic field intensity, a quantity independent of the medium.
- B (T or Wb/m²) is the magnetic flux density, related by B = μH with μ = μrμ0.
- Magnetic flux Φ = ∫ B·dS (weber).
- μ0 = 4π × 10⁻⁷ H/m is the permeability of free space.

## Magnetic Scalar and Vector Potential
- The magnetic scalar potential Vm satisfies H = −∇Vm in current-free regions.
- The magnetic vector potential A satisfies B = ∇×A.
- A is useful for radiation problems and for fields of distributed currents; it plays a role analogous to the electric potential.

## Ampere's Circuital Law
Ampere's law states ∮ H·dl = Ienclosed.
- For an infinite line current: H = I/(2πρ) aφ.
- For a coaxial cable it gives H inside the inner conductor, between the conductors, and outside.
- Use it only when symmetry allows the field magnitude to be taken outside the integral.

**Exam tip:** Without symmetry Ampere's law is not useful for finding the field; use Biot–Savart instead.

## Continuity Equation for Current
The continuity equation expresses charge conservation: ∇·J = −∂ρv/∂t.
- For steady currents ∇·J = 0, so current is conserved.
- J = σE is the point form of Ohm's law.
- It links conduction current to the rate of change of charge density.

## Maxwell's Equations from Fundamental Laws
Combining the static laws with the time-varying forms gives:
- ∇×H = J + ∂D/∂t (Ampere–Maxwell law).
- ∇×E = −∂B/∂t (Faraday's law).
- ∇·D = ρv (Gauss's law).
- ∇·B = 0 (no magnetic monopoles).

**Exam tip:** Be able to name the physical law behind each of the four equations.

## Quick self-check
1. State Gauss's law. → ∮ D·dS = Qenclosed.
2. Give E of an infinite line charge. → E = (ρL/2περ) aρ.
3. Which Maxwell equation follows from Ampere's law? → ∇×H = J + ∂D/∂t.
