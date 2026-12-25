# Theory of Elasticity (RAT433) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module applies the theory to rotating discs and cylinders, torsion of circular, elliptical and triangular bars, the Prandtl membrane analogy, thin-walled single and multi-cell tubes, and thermal stresses in discs and long cylinders.

## Stresses in rotating discs of uniform thickness
For a thin disc spinning at angular speed ω, radial equilibrium of an element is
**d(σr r)/dr - σθ + ρω²r² = 0**
and compatibility is d(rεθ)/dr = εr written with εr = (σr - νσθ)/E and εθ = (σθ - νσr)/E.

For a **solid disc** of radius a:
- σr = (3+ν)ρω²(a² - r²)/8
- σθ = (3+ν)ρω²a²/8 - (1+3ν)ρω²r²/8

Both are equal and maximum at the centre, (3+ν)ρω²a²/8; at the rim σr = 0 and σθ = (1-ν)ρω²a²/4. A **disc with a central hole** has a much higher peak hoop stress at the bore, roughly double the solid-disc centre value, which is why holes are dangerous in rotors. Rotating cylinders carry a plane-strain axial stress as well and are treated with the same equations plus axial equilibrium.

**Exam tip:** Remember that a uniform disc has equal maximum radial and hoop stress at the centre, and zero radial stress at the rim.

## Torsion of circular bars
For a solid or hollow circular shaft:
- **τ = T r / J**
- Angle of twist: **φ = TL/(GJ)**, where J = πd⁴/32 for a solid shaft.

Shear stress increases linearly with radius and is maximum at the outer surface. Circular sections do not warp.

## Torsion of elliptical bars
For an ellipse with semi-axes a and b (Prandtl stress function):
- **τmax = 2T/(π a b²)** at the ends of the minor axis
- Angle of twist: **φ = T(a² + b²)/(π G a³ b³)**

## Torsion of triangular bars
For an equilateral triangle of side a, the stress function gives **τmax = 20T/a³** at the middle of each side. Shear stress is zero at the three corners and at the centroid, and warping is non-uniform across the section.

## Prandtl's membrane analogy
Prandtl showed that the torsion stress function Ψ satisfies **∇²Ψ = -2Gθ** with Ψ = 0 on the boundary, exactly the equation of a membrane stretched over the same outline, pressurised on one side and clamped at the edge (∇²z = -p/S, z = 0 at the edge).

Consequences:
- The shape of the deflected membrane is the stress function.
- The **torque is proportional to the volume under the membrane**: T = 2∫∫Ψ dA.
- The **shear stress is proportional to the slope** of the membrane.
- The maximum stress occurs where the slope is greatest - at a boundary point nearest the centroid.
- At sharp corners the membrane is flat, so the stress is zero.

The analogy makes stress concentrations in non-circular sections intuitive.

## Torsion of thin-walled tubes
For a single closed thin-walled tube with enclosed area A, wall thickness t and perimeter s, the shear flow q = τt is approximately constant:
- **τ = T/(2At)**
- **φ = TL/(4GA²) ∮ ds/t** (for constant t: φ = TLs/(4GA²t))

The wall must be thin and the corners fairly rounded for these formulas to hold.

## Torsion of thin-walled multiple-cell closed sections
For a section with n cells, equilibrium gives **T = Σ 2Ai qi**, where qi is the shear flow around cell i. A wall shared by two cells carries the difference qi - qj. The compatibility condition is that all cells twist by the same angle:
**θ = [1/(2G Ai)] ∮ qi ds/t = constant for every cell i**

These n + 1 equations solve the n shear flows and the twist. Multi-cell sections are stiffer and more efficient than an equivalent open section.

## Thermoelastic stress-strain relations
Total strain = mechanical strain + thermal strain:
**εij = [(1+ν)/E] σij - (ν/E) σkk δij + αΔT δij**
where α is the coefficient of thermal expansion and ΔT the temperature change. Inverting:
**σij = 2G εij + λ εkk δij - (3λ + 2G) αΔT δij**

A body that can expand freely develops no thermal stress. Constraint creates it: a fully restrained bar has **σ = -EαΔT** (compression on heating).

## Equations of equilibrium and compatibility
Equilibrium is the same as for mechanical loads. Compatibility introduces the temperature field; for plane stress:
**∇²(σx + σy) = -Eα∇²T**

## Thermal stresses in thin circular discs
For a thin disc with a radial temperature distribution T(r), stress-free edge and no axial stress:
- **σr = αE[ (1/b²)∫0^b T r dr - (1/r²)∫0^r T r dr ]**
- **σθ = αE[ (1/b²)∫0^b T r dr + (1/r²)∫0^r T r dr - T ]**

A hotter centre with a cooler rim gives compressive stress at the centre and tensile hoop stress near the rim; the radial stress is zero at both the centre and the free edge.

## Thermal stresses in long circular cylinders
For a long cylinder the axial strain is constrained (plane strain), so an axial stress exists:
**σz = ν(σr + σθ) - αE T** for fully fixed ends; for free ends a constant is added so that the net axial force vanishes. The radial and hoop stresses follow the disc integrals with αE/(1-ν) in place of αE. Rapid heating or cooling of the surface produces high transient stresses - the origin of thermal shock.

## Quick self-check
1. Where is the maximum shear stress in a twisted elliptical bar? - At the ends of the minor axis.
2. What does the volume under the Prandtl membrane represent? - The torque (T = 2∫∫Ψ dA).
3. Why can a fully constrained bar develop thermal stress? - Thermal expansion is prevented, producing σ = -EαΔT.
