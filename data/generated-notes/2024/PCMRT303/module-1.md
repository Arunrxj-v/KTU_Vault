# Mechanics of Solids (PCMRT303) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module establishes the language of strength of materials: stress, strain and mechanical properties, the generalized Hooke's law for isotropic solids, axial deformation of single and composite members, and thermal stresses.

## Mechanical properties and stress-strain curves
- **Stress** σ = F/A (N/m²); **strain** ε = ΔL/L (dimensionless).
- **Ductile materials** (mild steel) show a proportional limit, yield plateau, strain hardening and fracture with large elongation; the curve has an upper and lower yield point.
- **Brittle materials** (cast iron) fail at small strain with little necking; their compressive strength usually exceeds tensile strength.
- Key points: proportional limit, elastic limit, yield strength, ultimate strength, breaking point.
- **Poisson's ratio** ν = -lateral strain/longitudinal strain, typically 0.25-0.35 for metals.

**Exam tip:** Sketch the stress-strain curve and label the points; examiners often award marks for the labelled diagram alone.

## Constitutive equations: Hooke's law
For a linear elastic isotropic material in three dimensions:
ε_x = (1/E)[σ_x - ν(σ_y + σ_z)], and cyclic permutations.
- **Plane stress** (σ_z = 0): ε_z = -(ν/E)(σ_x + σ_y), and ε_x = (σ_x - νσ_y)/E.
- **Plane strain** (ε_z = 0): σ_z = ν(σ_x + σ_y), with modified effective relations.
- Shear: γ = τ/G, where G is the shear modulus.
- Hooke's law is valid only in the linear elastic range.

## Relations between elastic constants
For an isotropic material, only two constants are independent:
G = E/[2(1 + ν)]
K = E/[3(1 - 2ν)]
E = 9KG/(3K + G)
- E = Young's modulus, G = shear modulus, K = bulk modulus, ν = Poisson's ratio.
- As ν → 0.5 (rubber-like), K → ∞ (incompressible).

## Axially loaded members: single and composite
- Axial deformation of a uniform bar: δ = PL/(AE).
- For a bar of varying section or multiple loads, δ = Σ P_i L_i/(A_i E_i).
- **Composite members** share the same deformation: δ is common, while the stresses differ according to stiffness. Equilibrium gives P = P₁ + P₂, compatibility gives P₁/(A₁E₁) = P₂/(A₂E₂).
- A member with a uniform distributed axial load has δ = wL²/(2AE).

## Thermal stress and strain
- Free thermal strain: ε_th = α ΔT, extension δ_th = α ΔT L, where α is the coefficient of thermal expansion.
- If the member is restrained, the thermal strain is partly or fully prevented and stress develops:
σ_th = E(α ΔT - ε_mech)
- **Prismatic bar held between fixed supports:** total deformation is zero, so σ = -E α ΔT (compressive on heating, tensile on cooling).
- In a composite bar, the thermal forces are found from compatibility: the total deformation of each material equals the common displacement.

## Quick self-check
1. Define Poisson's ratio. - The negative ratio of lateral to longitudinal strain.
2. How many independent elastic constants describe an isotropic material? - Two.
3. What is the thermal stress in a fully restrained bar with a temperature rise ΔT? - σ = -EαΔT (compression).
