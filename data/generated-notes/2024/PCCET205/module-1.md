# Mechanics of Solids (PCCET205) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module covers the basic concepts of stress and strain, elastic constants and their relationships, thermal stresses, and strain energy in axially loaded members.
## Stress and strain
Stress is internal resistance per unit area; strain is deformation per unit length.
- Normal stress σ = F/A; normal strain ε = δ/L.
- Types: tensile, compressive, shear; corresponding strains are longitudinal and shear.
- Hooke's law: within the elastic limit σ = E ε, with E = Young's modulus.
- Stress-strain diagram for mild steel: proportional limit, elastic limit, yield point, ultimate strength, breaking point.
## Factor of safety and working stress
- Factor of safety n = ultimate (or yield) stress / allowable working stress.
- Working stress σ_w = σ_yield / n.
## Axially loaded bars
- Uniform bar: δ = FL/(AE).
- Varying section: sum over segments, δ = Σ F L_i / (A_i E).
- Uniformly varying (tapered) section: δ = FL / (E A₁ A₂) for a bar with end areas A₁, A₂.
- Example: a bar with F = 10 kN, L = 2 m, A = 200 mm², E = 200 GPa stretches 0.5 mm.
## Thermal stresses
- Free expansion: δ_T = α L ΔT.
- If expansion is restrained, σ_T = α E ΔT (fully fixed bar).
- Composite bars share a common deformation, giving compatibility equations with different α and E.
**Exam tip:** write equilibrium + compatibility before substituting numbers in temperature problems.
## Shear, Poisson's ratio, volumetric strain
- Shear stress τ = V/A, shear strain γ, and τ = G γ with modulus of rigidity G.
- Punching shear: τ = P/(π d t) for punching a hole of diameter d in a plate of thickness t.
- Poisson's ratio μ = −lateral strain / longitudinal strain.
- Volumetric strain ε_v = ΔV/V ≈ ε_x + ε_y + ε_z; for uniaxial load ε_v = ε(1 − 2μ).
## Bulk modulus and elastic constants
- Bulk modulus K = hydrostatic stress / volumetric strain.
- Relationships: E = 2G(1 + μ), E = 3K(1 − 2μ), and E = 9KG/(3K + G).
## Strain energy
- Strain energy U = ½ F δ = ½ σ ε × volume.
- For a bar under axial load: U = F²L/(2AE) = σ²/(2E) × volume.
- Shear strain energy: U = τ²/(2G) × volume.
## Quick self-check
1. Relation between E, G and μ? E = 2G(1 + μ).
2. Thermal stress in a fully restrained bar? σ = αEΔT.
3. Strain energy in a bar of length L, area A, load F? U = F²L/(2AE).
