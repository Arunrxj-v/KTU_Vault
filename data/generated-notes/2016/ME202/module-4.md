# Advanced Mechanics of Solids (ME202) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module treats torsion of non-circular sections, where plane sections warp and elementary torsion theory fails. It develops the Saint-Venant and Prandtl stress-function approaches, the membrane analogy, and results for elliptical, thin-walled and multiply connected sections.

## Saint-Venant's torsion theory
- Displacements: u = -θ′ y z, v = θ′ x z, w = θ′ ψ(x, y); θ′ is the angle of twist per unit length and w is warping.
- Stress function: τxz = ∂ψ/∂y, τyz = -∂ψ/∂x.
- Governing equation: ∇²ψ = -2Gθ′ inside the section, with ψ = 0 on the boundary.
- Torque: T = 2∬ψ dA, and θ′ = T/(GJ) with J = 2∬ψ̃ dA where ψ = Gθ′ ψ̃.
**Exam tip:** ψ = 0 on the boundary is exactly the condition that the lateral surface is stress-free.

## Prandtl's method and the membrane analogy
- Prandtl's stress function is the same ψ; the equilibrium and compatibility conditions reduce to the Poisson equation above.
- Membrane analogy: a uniformly stretched membrane over a hole of the section shape, deflected by pressure, obeys ∇²z = -p/S with z = 0 at the edge.
- Membrane slope corresponds to shear stress, the enclosed volume to torque, and the steepest edge slope to the maximum shear stress.
**Exam tip:** Use the analogy to reason qualitatively: shear stress vanishes at convex corners and peaks along long straight boundaries.

## Elliptical cross-section
For semi-axes a > b:
- Maximum shear stress: τmax = 2T/(π a b²), at the ends of the minor axis.
- Angle of twist: θ = T(a² + b²)/(π G a³ b³).
- Warping is proportional to xy, so fixed ends restrain it and add extra stresses.
**Exam tip:** Setting b = a recovers the circular shaft: τ = 2T/(πa³) and θ = 2T/(πGa⁴).

## Torsion of thin-walled closed tubes
- The shear flow is constant around the loop: q = τt = T/(2A_m), so τ = T/(2A_m t), where A_m is the area enclosed by the mean line.
- Angle of twist: θ = ∮ [T/(4G A_m²)](ds/t).
- Maximum shear stress occurs where the wall is thinnest.
**Exam tip:** A closed tube is orders of magnitude stiffer in torsion than an open section of the same material.

## Thin rectangular sections
- For a strip b ≫ t: τmax ≈ 3T/(b t²) at the middle of the long sides, and J ≈ b t³/3.
- Shear stress varies almost linearly across the thickness, vanishing at the middle of the short sides.
- Warping is pronounced; restrained warping produces axial stresses.
**Exam tip:** Compare the open strip with a closed tube of the same thickness to appreciate why closed sections are preferred in torsion.

## Rolled sections and multiply connected sections
- Rolled I, T and L sections are treated as assemblies of thin rectangles: J ≈ Σ (1/3) b_i t_i³, with stress concentration at the fillets.
- Multiply connected (multi-cell) tubes require single-valued warping, adding one compatibility equation per cell.
- The cell shear flows superpose, and the torsional stiffness is dominated by the enclosed areas rather than the material near the centroid.
**Exam tip:** A multi-cell problem reduces to n linear equations for n cell shear flows, all cells sharing the same rate of twist.

## Quick self-check
1. What boundary condition does the Prandtl stress function satisfy? → ψ = 0 (constant) on the section boundary.
2. Where does maximum shear stress occur in an elliptical section? → At the ends of the minor axis, τmax = 2T/(πab²).
3. What is the shear stress in a thin-walled closed tube? → τ = T/(2A_m t).
