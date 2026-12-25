# Mechanics of Solids (PCMRT303) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module moves to combined stresses: principal stresses and Mohr's circle, stresses in thin-walled vessels, and elastic strain energy for axial, shear, bending and torsional loads. These tools allow strength estimates for real components.

## Principal planes and principal stress; Mohr's circle
- **Principal planes** carry no shear stress; the normal stresses on them are the **principal stresses** σ₁ and σ₂.
- For plane stress:
σ₁,₂ = (σ_x + σ_y)/2 ± √[((σ_x - σ_y)/2)² + τ_xy²]
- Maximum shear stress τ_max = (σ₁ - σ₂)/2, at 45° to the principal planes.
- **Mohr's circle:** plot (σ, τ) for two perpendicular planes; the circle's diameter is σ₁ - σ₂, centred at (σ_x + σ_y)/2. Its intersections with the σ-axis are the principal stresses; the highest point gives τ_max.

**Exam tip:** Draw the circle to scale and label the pole - rotation on the circle is twice the physical angle.

## Thin cylindrical vessel
For a cylinder of diameter D and wall thickness t with t ≪ D:
- **Circumferential (hoop) stress:** σ_c = pD/(2t)
- **Longitudinal stress:** σ_l = pD/(4t)
- The hoop stress is twice the longitudinal stress, so a cylinder splits along a longitudinal seam.
- Maximum shear stress (3-D) = pD/(8t), and radial stress varies from -p at the inner surface to zero outside.

## Thin spherical vessel
- Uniform membrane stress: σ = pD/(4t) in every direction.
- Maximum shear stress in the wall = pD/(8t).
- A sphere is more efficient than a cylinder for the same pressure and volume, since stress is half the hoop value.

## Elastic strain energy: axial and shear
- Strain energy U = ½∫σ ε dV.
- Axial load: U = P²L/(2AE) = ½ P δ.
- Shear: U = τ²/(2G) × volume.
- **Strain energy density** u = σ²/(2E) for uniaxial stress.
- Castigliano's theorem: ∂U/∂P gives the displacement in the direction of P.

## Strain energy: bending and torsion
- **Bending:** U = ∫ M²/(2EI) dx; for a uniform beam with constant moment, U = M²L/(2EI).
- **Torsion:** U = T²L/(2GJ), where J is the polar moment of inertia.
- These expressions in terms of load, geometry (L, A, I, J) and material properties (E, G) are the basis of energy methods for deflection.
- The total strain energy is the sum of the contributions of each load type.

## Quick self-check
1. What is the maximum shear stress for a thin cylinder under pressure p? - pD/(8t).
2. Which stress is larger in a thin cylinder, hoop or longitudinal? - Hoop stress, twice the longitudinal.
3. Write the strain energy due to torsion. - U = T²L/(2GJ).
