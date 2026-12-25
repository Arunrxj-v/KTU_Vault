# Mechanics of Solids (PCCET205) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module treats bending of beams: the simple bending theory and its assumptions, normal and shear stresses, beams of uniform strength, strain energy in bending, and deflection by Macaulay's method.
## Theory of simple bending
Assumptions: plane sections remain plane, material is homogeneous and elastic with the same E in tension and compression, the beam bends in a circular arc, and stresses stay within the elastic limit.
- Limitation: not valid for deep beams or non-linear/plastic behaviour, and shear deformation is ignored.
- The bending equation: M/I = σ/y = E/R, where I is the second moment of area, y the distance from the neutral axis and R the radius of curvature.
- Normal stress σ = My/I, maximum at the outermost fibres.
- Moment of resistance M = σ_max I / y_max.
## Shear stress in beams
- Shear stress at a section: τ = VQ/(Ib), where Q is the first moment of the area above the level about the neutral axis, b the width, I the second moment.
- It is zero at the extreme fibres and maximum at the neutral axis for a rectangular section (τ_max = 3V/(2A)).
## Beams of uniform strength
A beam whose section is varied along the length so that the maximum bending stress is the same everywhere (e.g. a cantilever of constant depth and varying width, or uniform width and varying depth).
- It saves material compared with a uniform-section beam.
## Strain energy in bending
- U = ∫ M²/(2EI) dx.
- For a cantilever with end load P: U = P²L³/(6EI).
- For a simply supported beam with central load: U = P²L³/(96EI).
## Deflection of beams
From the Euler-Bernoulli relation d²y/dx² = M/(EI), integrating gives slope and deflection with two boundary conditions per span.
Macaulay's method handles multiple loadings in one equation using singularity brackets:
- Write M(x) = ... − P⟨x − a⟩¹ ... for a point load at a.
- Integrate twice; terms in ⟨x − a⟩ are ignored for x < a.
**Exam tip:** keep EI constant, use ⟨x − a⟩ⁿ = 0 for x < a, and get C₁, C₂ from the support conditions.
## Quick self-check
1. What does M/I = σ/y represent? The bending equation of simple bending theory.
2. Maximum shear stress for a rectangular section? 3V/(2A) at the neutral axis.
3. Why use Macaulay's method? It handles many loads with one equation and two constants.
