# Mechanics of Solids (MR306) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module treats torsion of circular shafts and the analysis of beams in bending. It covers the torsion formula and shaft design, then shear force and bending moment diagrams and the stresses they produce in beam cross-sections.

## Torsional deformation of circular shafts
When a circular shaft is twisted by end couples, cross-sections rotate about the axis and plane sections remain plane.
- Assumptions: material is homogeneous and elastic, stress stays within the elastic limit, plane sections remain plane, and the twist is uniform along the length.
- The angle of twist is `θ = TL/(GJ)` radians for a uniform shaft.
- Shear strain varies linearly from zero at the centre to maximum at the outer surface: `γ = rθ/L`.
- Circular cross-sections are essential: non-circular sections warp and need different theory.
**Exam tip:** State the assumptions explicitly in derivations; they carry marks independent of the algebra.

## Torsion formula and torsional rigidity
Equilibrium of the internal torque with the shear stress distribution gives the torsion formula.
- `τ/r = T/J = Gθ/L`, so `τmax = T r/J`.
- `J` is the polar moment of area: `J = πd⁴/32` for a solid shaft, `J = π(D⁴ - d⁴)/32` for a hollow shaft.
- Torsional rigidity is `GJ`; it measures resistance to twist.
- Power transmitted: `P = 2πNT/60`, with `T` in N·m and `N` in rpm.
**Exam tip:** For a given area, a hollow shaft has a larger `J` and carries more torque at lower weight.

## Design of transmission shafts
Shaft design ensures the shear stress and twist remain within allowable limits.
- Strength criterion: `τmax = 16T/(πd³)` for a solid shaft, so `d = (16T/(πτallow))^(1/3)`.
- Stiffness criterion: limit the angle of twist, `θ = 32TL/(πGd⁴)`.
- Shafts often carry combined bending and torsion; equivalent torque `Te = sqrt(M² + T²)` (maximum shear theory) is used.
- Keys, couplings and pulleys introduce stress concentrations that reduce the allowable load.
**Exam tip:** Compare the diameter required by strength and by stiffness, then choose the larger.

## Shear force and bending moment diagrams
SFD and BMD show how internal shear `V` and moment `M` vary along a beam.
- Cantilever with end load `P`: `V = -P` constant; `M = -Px` from the free end, maximum at the fixed end.
- Simply supported beam with central load `W`: reactions `W/2`; `V = ±W/2`; `M` is maximum at midspan, `Mmax = WL/4`.
- A concentrated load causes a jump in shear but a kink in the moment diagram; a couple causes a jump in moment.
- Maximum bending moment occurs where shear is zero or changes sign.
**Exam tip:** Always compute reactions first and mark values at every load and support; diagrams are marked on shape and key ordinates.

## Differential relations between load, shear and moment
For a beam with distributed load `w` (positive upward):
- `dV/dx = w`, `dM/dx = V`, and `d²M/dx² = w`.
- Consequently, `V` is the area under the load diagram and `M` is the area under the shear diagram.
- A parabolic load produces a cubic moment variation; a uniformly distributed load produces a parabolic moment.
- These relations allow rapid drawing and checking of diagrams without writing many section equations.
**Exam tip:** Use the area method to check your diagram: the change in moment between two points equals the shear area between them.

## Normal and shear stress in beams
Bending produces normal stress along the beam axis; vertical shear produces shear stress across the section.
- Normal stress varies linearly with distance from the neutral axis: `σ = My/I`.
- Shear stress is maximum at the neutral axis and zero at the extreme fibres for a rectangular section: `τ = VQ/(Ib)`.
- `Q` is the first moment of the area beyond the level considered; `b` is the width there.
- In a rectangular section `τmax = 3V/(2A)`.
**Exam tip:** Remember that the bending stress is greatest where the moment is maximum, while the shear stress is greatest where the shear force is maximum.

## Quick self-check
1. What is the polar moment of inertia of a solid circular shaft? Answer: `J = πd⁴/32`.
2. Where does maximum bending moment occur on a simply supported beam with a central load? Answer: At midspan, `M = WL/4`.
3. What is the maximum shear stress in a rectangular beam section? Answer: `τmax = 3V/(2A)`.
