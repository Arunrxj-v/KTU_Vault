# Mechanics of Solids (PCMET302) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces the mechanics of deformable bodies: stress and strain under different loads, Hooke's law and the elastic constants, deformation of axially loaded members, and thermal stresses. These are the foundation for torsion, beams and combined-stress analysis later.

## Stress, strain and types of loading
Normal stress is σ = P/A, acting perpendicular to the section; shear stress is τ = V/A, acting tangentially; bearing stress is σb = P/(dt) over a contact area; bending stress varies linearly with distance from the neutral axis, σ = My/I. Axial strain is ε = ΔL/L and shear strain γ = Δx/L. Stresses and strains are properly tensors, but in simple members they reduce to these scalar formulas.

**Exam tip:** Use the area perpendicular to the load for normal stress; a common error is to use the cross-section instead of the resisting area.

## Hooke's law and stress-strain diagrams
Within the proportional limit, stress is proportional to strain: σ = Eε (and τ = Gγ). The tensile-test diagram shows the proportional limit, elastic limit, yield point, ultimate strength and fracture; ductile materials have a long yield plateau, while brittle ones fracture near the ultimate without visible yield. Isotropy means properties are the same in all directions, orthotropy means three orthogonal axes of symmetry, and anisotropy means direction-dependent properties.

**Exam tip:** Label the diagram and distinguish resilience (area up to yield) from toughness (total area).

## Elastic constants and Poisson's ratio
Young's modulus E, bulk modulus K, shear modulus G and Poisson's ratio ν describe an isotropic material; only two are independent. Poisson's ratio is ν = −lateral strain/axial strain, typically 0.25–0.35 for metals. The relations are G = E/[2(1 + ν)], K = E/[3(1 − 2ν)] and E = 9KG/(3K + G). ν = 0.5 corresponds to an incompressible material (K → ∞), and ν = 0 means no lateral contraction.

**Exam tip:** Use these relations to find any modulus when two are given; watch the (1 − 2ν) denominator.

## Deformation in axially loaded bars
For a prismatic bar δ = PL/(AE). With varying cross-section δ = ∫P dx/(A(x)E); with dissimilar materials in series the load is common and the deformations add; in parallel the deformation is common and the load splits according to stiffness. Superposition adds the deformations caused by several loads in a linear elastic member.

- Series: same force, deformations add.
- Parallel: same deformation, forces add.

**Exam tip:** Decide first whether the elements are in series or parallel; that fixes which quantity is common.

## Thermal effects
A free bar expands by δT = αΔT L. If expansion is restrained, a thermal stress σ = −EαΔT develops (compressive on heating). In a composite bar, compatibility requires the total deformation (thermal plus mechanical) of each part to match, giving the internal forces and hence the stresses. The method is: write compatibility, then equilibrium, then solve.

**Exam tip:** Sign convention matters: heating with restrained ends is compressive, so keep the negative sign explicit.

## Quick self-check
1. What is the relation between G, E and ν? G = E/[2(1 + ν)].
2. What does orthotropy mean? Properties are symmetric about three orthogonal planes or axes.
3. How do you solve a composite thermal bar? Use compatibility of total deformation together with force equilibrium.
