# Mechanics of Solids (CE201) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the theory of simple bending and its assumptions, normal and shear stresses in beams, beams of uniform strength, strain energy due to bending, and the differential equation of the deflection curve solved by Macaulay's method.

## Theory of simple bending
When a beam bends, plane sections remain plane and stress is proportional to the distance from the neutral axis.
- Assumptions: homogeneous and isotropic material obeying Hooke's law; plane sections remain plane; straight beam of constant section; loads in the plane of symmetry; stresses within the elastic limit.
- Bending equation: M/I = σ/y = E/R.
- Section modulus Z = I/y_max, so M = σZ.
**Exam tip:** State the assumptions and derive M/I = σ/y = E/R.

## Normal stress and moment of resistance
- σ = My/I, maximum at the outermost fibre.
- Moment of resistance M = σ_max I/y_max.
- For a rectangle I = bd³/12 and Z = bd²/6.

## Shear stress in beams
- τ = VQ/(Ib), where Q is the first moment of the area above the layer and b the width there.
- For a rectangle τ is parabolic, with maximum 3V/(2A) at the neutral axis.
- For a circle the maximum is 4V/(3A); in an I-section the web carries most of the shear.

## Beams of uniform strength
A beam whose section is varied so that the maximum bending stress stays constant along the length, saving material - for example a cantilever with a triangular section or varying width.

## Strain energy due to bending
- U = ∫ M² dx/(2EI).
- For a simply supported beam with a central load, U = P²L³/(96EI).

## Deflection: Macaulay's method
- Differential equation: EI d²y/dx² = M(x).
- Macaulay brackets (x − a) allow one equation across the whole beam; integrate twice and apply boundary conditions.
- Example: cantilever with an end load gives y_max = PL³/(3EI).
**Exam tip:** Terms in (x − a) are ignored for x < a - that is the essence of Macaulay's method.

## Quick self-check
1. State the bending equation. - M/I = σ/y = E/R.
2. Where is the shear stress maximum in a rectangular beam? - At the neutral axis, 3V/(2A).
3. What is the advantage of Macaulay's method? - A single equation covers all loads and sections of the beam.
