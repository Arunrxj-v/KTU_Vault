# Mechanics of Solids (MR306) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module develops the fundamental concepts of stress and strain in deformable bodies, starting from mechanical properties of materials and their stress–strain behaviour. It then presents generalized Hooke's law, the relations among elastic constants, and the analysis of axially loaded members including composite bars and thermal effects.

## Stress and strain
Stress is the internal resistance developed per unit area, while strain is the deformation per unit original length.
- Normal stress: `σ = P/A` (tensile or compressive); shear stress: `τ = V/A`, acting parallel to the section.
- Normal strain: `ε = δ/L`; shear strain `γ` measures angular distortion.
- Engineering strain uses original dimensions; true strain uses instantaneous length, `ε_true = ln(L/L0)`.
- Stress has units of Pa (N/m²); strain is dimensionless.
**Exam tip:** Draw the free-body diagram and fix a sign convention before substituting numbers; most lost marks come from inconsistent signs.

## Stress–strain curves of ductile and brittle materials
A tensile test plots stress against strain and reveals the mechanical character of a material.
- Ductile materials (e.g., mild steel) show a linear elastic region, yield plateau, strain hardening and large elongation before fracture.
- Brittle materials (e.g., cast iron) are nearly linear to failure with very little elongation.
- Key points: proportional limit, elastic limit, yield point, ultimate strength, fracture point.
- Ductility is quantified by percentage elongation or reduction in area.
**Exam tip:** Be ready to sketch and label the mild-steel curve; the yield point and ultimate point are frequent short-answer targets.

## Poisson's ratio and elastic constants
Poisson's ratio is the negative ratio of lateral to longitudinal strain, `ν = -ε_lateral/ε_longitudinal`.
- For an isotropic material: `G = E/[2(1+ν)]`, `K = E/[3(1-2ν)]`, and `E = 9KG/(3K+G)`.
- `ν` is about 0.25–0.35 for metals and approaches 0.5 for rubber (nearly incompressible).
- `E` (Young's modulus) relates axial stress to axial strain; `G` (shear modulus) relates shear stress to shear strain; `K` (bulk modulus) relates mean stress to volumetric strain.
**Exam tip:** Memorize the three relations; numericals commonly give two constants and ask for the remaining ones.

## Hooke's law and plane stress/plane strain
Hooke's law states that, within the elastic limit, stress is proportional to strain.
- One dimension: `σ = Eε`; shear: `τ = Gγ`.
- Three-dimensional isotropic form: `εx = [σx - ν(σy + σz)]/E`, with cyclic permutations.
- Plane stress (`σz = 0`): `εx = (σx - νσy)/E`, `εy = (σy - νσx)/E`, `γxy = τxy/G`.
- Plane strain (`εz = 0`): `σz = ν(σx + σy)` and in-plane relations use `E/(1-ν²)`.
**Exam tip:** Identify a problem as plane stress or plane strain by which quantity is zero: the out-of-plane stress or the out-of-plane strain.

## Axially loaded members
For a uniform bar of length `L`, area `A` and modulus `E` under axial load `P`, `σ = P/A` and `δ = PL/(AE)`.
- Stepped bars: `δ = Σ PiLi/(AiEi)`.
- Composite bars sharing load: compatibility requires equal extension, equilibrium requires `Σ Pi = P`; then `σi = Pi/Ai`.
- The stiffness of a bar is `k = AE/L`, useful for spring-like assemblies.
**Exam tip:** In composite-bar problems always write the compatibility equation (same deformation) and the equilibrium equation before solving for stresses.

## Thermal stress and thermal strain
A free bar expands by `ε_T = αΔT` without developing stress.
- If expansion is fully restrained between rigid supports, `σ = -EαΔT` (compressive on heating).
- Partial restraint produces an intermediate stress obtained from compatibility of total strain.
- Composite bars with different `α` develop internal thermal stresses even with no external load.
**Exam tip:** For a uniform bar fully fixed at both ends, thermal stress is independent of length and area.

## Quick self-check
1. What is the relation between `E`, `G` and `ν`? Answer: `G = E/[2(1+ν)]`.
2. Why is plane strain used for long thick bodies? Answer: Out-of-plane strain is approximately zero, so `σz = ν(σx + σy)`.
3. How is load shared in a composite bar? Answer: Through equal-extension compatibility and load equilibrium, giving `Pi = σi Ai`.
