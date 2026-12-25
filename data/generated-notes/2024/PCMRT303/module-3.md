# Mechanics of Solids (PCMRT303) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers torsion of circular shafts and the shear force and bending moment diagrams of beams. These are the two classic internal-load problems that feed shaft design and beam analysis.

## Torsional deformation of circular shafts
- A shaft twisted by torque T shows a twist angle φ; plane sections remain plane and radii stay straight.
- Assumptions: circular section, elastic isotropic material, small twist, stress proportional to strain (Hooke's law), and no warping of the cross-section.
- Strain varies linearly with radius: γ = r φ/L, hence τ = G r φ/L.

## Torsion formula and torsional rigidity
- Derivation: τ/r = τ_max/R = T/J, giving the torsion formula:
τ_max = T R/J, or τ = T r/J
- Twist angle: φ = T L/(G J)
- **Polar moment of inertia:** J = πD⁴/32 for a solid shaft, J = π(D_o⁴ - D_i⁴)/32 for a hollow shaft.
- **Torsional rigidity** is G J: the torque needed for unit twist per unit length. It measures resistance to twisting.

## Shaft design and solid/hollow problems
- Design for a given power and speed: P = 2πN T/60, so T = 60P/(2πN); then τ_max = 16T/(πD³) for a solid shaft.
- Hollow shafts are more efficient per unit mass; the strength ratio for equal weight and length favours the hollow section.
- Combined bending and torsion uses equivalent torque T_e = √(M² + T²) and equivalent moment M_e = ½(M + √(M² + T²)).
- Transmission shafts must satisfy both strength and stiffness (limiting twist) criteria.

**Exam tip:** In numericals, keep torque in N·m and diameter in metres before substituting; unit slips dominate errors.

## Shear force and bending moment diagrams
- **Shear force (SF)** at a section is the algebraic sum of transverse forces to one side; **bending moment (BM)** is the sum of moments.
- Sign convention: upward forces positive for SF; sagging moment positive for BM.
- **Simply supported beam with point load:** SF steps at the load; BM is triangular with maximum at the load, M_max = WL/4.
- **Simply supported beam with UDL:** SF is linear; BM is parabolic with M_max = wL²/8.
- **Cantilever with point load at free end:** SF constant; BM linear with maximum at the fixed end, M = WL.
- The BM is maximum where the SF is zero.

## Differential relations and beam stresses
- dV/dx = -w, dM/dx = V, d²M/dx² = -w, where w is the distributed load.
- These relations let you check diagrams and locate maxima.
- The bending normal stress is σ = My/I; shear stress from τ = VQ/(Ib), where Q is the first moment of area.
- In a rectangular section, shear stress is parabolic, zero at the extreme fibres and τ_max = 1.5V/A at the neutral axis.

## Quick self-check
1. Write the torsion formula. - τ_max = TR/J.
2. For a simply supported beam with UDL, where is the maximum BM? - At mid-span, wL²/8.
3. What is the relation between SF and BM? - dM/dx = V.
