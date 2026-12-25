# Mechanics of Solids (PCMRT303) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module goes deeper into beam theory - flexure, shear stress distribution and deflection - and closes with the theories of failure that connect a computed stress state to a design decision.

## Flexural formula and section modulus
- Assumption: plane sections remain plane, the material is elastic and homogeneous, and the beam is long compared with its depth.
- Derivation from strain compatibility (ε = y/ρ), Hooke's law (σ = Ey/ρ) and equilibrium (M = ∫σy dA) gives:
M/I = σ/y = E/ρ
- **Section modulus** Z = I/y_max, so σ_max = M/Z.
- **Flexural rigidity** is E I, the beam's resistance to bending.
- **Economic sections** place material far from the neutral axis (I-sections) to maximise Z for a given area; the neutral axis should be where bending demand is greatest.

**Exam tip:** For a composite or asymmetric section, locate the centroid first - the neutral axis passes through it.

## Shear stress formula
- Derivation: equating the difference in normal forces between two sections to the shear force on the slice gives:
τ = VQ/(I b)
where V = shear force, Q = first moment of the area beyond the layer about the neutral axis, I = second moment of the whole section and b = width at the layer.
- **Rectangular section:** τ distribution is parabolic, τ = 0 at top and bottom, τ_max = 3V/(2A) = 1.5 V/A at the neutral axis.
- For an I-section, the web carries most of the shear; τ_max ≈ V/(web thickness × depth).

## Deflection of beams: double integration method
- Start from EI d²y/dx² = M(x) (with sign convention), integrate twice, and apply boundary and continuity conditions to find slopes and deflections.
- Cantilever with end load W: δ_max = WL³/(3EI) at the free end.
- Simply supported beam with central load W: δ_max = WL³/(48EI) at mid-span.
- Simply supported beam with UDL: δ_max = 5wL⁴/(384EI).
- Deflection limits often govern design more than stress.

## Theories of failure
A failure theory converts a complex stress state into an equivalent uniaxial stress to compare with the yield strength.

- **Rankine's maximum normal stress theory:** failure when σ₁ ≥ σ_y. Suitable for brittle materials (cast iron).
- **Guest's maximum shear stress (Tresca):** failure when τ_max = (σ₁ - σ₃)/2 ≥ σ_y/2. Conservative and good for ductile materials.
- **Saint-Venant's maximum normal strain theory:** failure when ε₁ ≥ ε_y, i.e., σ₁ - ν(σ₂ + σ₃) ≥ σ_y. Rarely used for metals.
- **Hencky-von Mises maximum distortion energy theory:** failure when the distortion energy equals that at yield:
σ_eq = √[½((σ₁ - σ₂)² + (σ₂ - σ₃)² + (σ₃ - σ₁)²)] ≥ σ_y
This is the standard for ductile metals, agreeing well with experiment.
- **Haigh's maximum strain energy theory:** failure when total strain energy equals that at yield; it is less accurate for ductile materials because it includes volume change energy.

## Quick self-check
1. Write the flexural formula. - M/I = σ/y = E/ρ.
2. What is the maximum shear stress in a rectangular section? - τ_max = 1.5 V/A at the neutral axis.
3. Which failure theory is preferred for ductile materials? - Maximum distortion energy (von Mises).
