# Mechanics of Solids (MR306) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module deals with combined stresses: principal stresses and planes, Mohr's circle, and stresses in thin-walled pressure vessels. It closes with elastic strain energy stored under axial, shear, bending and torsional loading.

## Principal planes and principal stresses
For a point under plane stress, the normal stress varies with the orientation of the plane. Principal planes are the orientations on which shear stress vanishes and normal stress is extremal.
- `σ1,2 = (σx + σy)/2 ± sqrt(((σx - σy)/2)² + τxy²)`
- `tan 2θp = 2τxy/(σx - σy)` gives the principal directions.
- Maximum shear stress: `τmax = sqrt(((σx - σy)/2)² + τxy²) = (σ1 - σ2)/2`.
- The two principal stresses are perpendicular; one is algebraically the largest, the other the smallest normal stress.
**Exam tip:** Keep the sign of shear stress consistent; drawing a small element with arrows prevents sign mistakes.

## Mohr's circle (2D)
Mohr's circle is a graphical representation of the stress transformation, plotted with normal stress on the horizontal axis and shear stress on the vertical axis.
- Centre at `C = ((σx + σy)/2, 0)`; radius `R = sqrt(((σx - σy)/2)² + τxy²)`.
- The circle intersects the normal-stress axis at the principal stresses `σ1` and `σ2`.
- Its topmost/bottommost points give maximum shear stress.
- A plane rotated by `θ` corresponds to a point rotated by `2θ` on the circle.
**Exam tip:** Use the circle to check answers from the formula; examiners often award marks for the construction.

## Thin cylindrical vessel
For a thin cylinder of diameter `d` and wall thickness `t` (`t << d`) under internal pressure `p`:
- Circumferential (hoop) stress: `σh = pd/(2t)`.
- Longitudinal stress: `σl = pd/(4t)`.
- The hoop stress is twice the longitudinal stress; both are tensile.
- If the ends are closed, longitudinal stress arises from the pressure on end caps; in-plane shear is zero, so these are principal stresses.
**Exam tip:** Hoop stress governs design; a common trap is forgetting the factor 2 difference.

## Thin spherical vessel
For a thin sphere of diameter `d`, thickness `t` and internal pressure `p`:
- Membrane stress in every direction: `σ = pd/(4t)`.
- The stress is uniform on all planes tangent to the surface, so there is no shear stress.
- A sphere is about twice as efficient as a cylinder for the same pressure and thickness.
**Exam tip:** Compare with the cylinder: the sphere stress equals the longitudinal cylinder stress.

## Elastic strain energy
Strain energy is the work done by external forces stored elastically in the body.
- Axial load: `U = P²L/(2AE) = ½∫σ²/(E) dV`.
- Transverse shear: `U = ∫V²/(2GA) ds` (with a form factor for non-uniform shear).
- Bending: `U = ∫M²/(2EI) ds`.
- Torsion: `U = T²L/(2GJ)` for a uniform shaft.
- Castigliano's theorem (`δ = ∂U/∂P`) uses these expressions to find deflections.
**Exam tip:** Memorize each expression with the squared load/resultant in the numerator and stiffness in the denominator.

## Quick self-check
1. What is the maximum shear stress in plane stress? Answer: `τmax = (σ1 - σ2)/2`.
2. What is hoop stress in a thin cylinder? Answer: `σh = pd/(2t)`.
3. What is strain energy for a uniform shaft in torsion? Answer: `U = T²L/(2GJ)`.
