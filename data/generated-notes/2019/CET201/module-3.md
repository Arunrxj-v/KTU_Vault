# Mechanics of Solids (CET201) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module develops bending theory: the assumptions behind simple bending, normal and shear stress distribution in beam sections, beams of uniform strength, bending strain energy, and beam deflection using the differential equation and Macaulay's method.

## Simple bending theory
- Basis: plane sections remain plane, so strain varies linearly with distance from the neutral axis; for an elastic homogeneous material stress varies linearly too.
- Assumptions: isotropic homogeneous material obeying Hooke's law, small deflections, constant section, loads in the plane of symmetry, elastic limit not exceeded.
- Bending equation: M/I = σ/y = E/R.
- Section modulus: Z = I/y_max, so M = σZ.
**Exam tip:** The derivation of the bending equation is a standard long-answer question.

## Normal stress and shear stress in beams
- Normal stress σ = My/I, maximum at the extreme fibre.
- Shear stress τ = VQ/(Ib): Q is the first moment of the area above the level, I the second moment, b the width.
- Rectangular section: τmax = 3V/(2A) at the neutral axis; circular: 4V/(3A).
- I-section: the web carries most of the shear.
**Exam tip:** Sketch the shear stress distribution for rectangular, circular and I-sections.

## Beams of uniform strength
A beam in which the section is adjusted so that σ_max is the same at every section; examples are a cantilever of triangular profile or of varying width. It saves material compared with a uniform section.

## Strain energy in bending
- U = ∫ M² dx/(2EI).
- For a simply supported beam with a central load: U = P²L³/(96EI).
**Exam tip:** Strain energy also gives the deflection under a point load: y = ∂U/∂P.

## Deflection of beams: Macaulay's method
- Start from EI d²y/dx² = M(x).
- Write one moment equation for the whole beam using Macaulay brackets (x − a); a term is zero when x < a.
- Integrate twice, use y = 0 and dy/dx = 0 at the supports or fixed end to find the constants.
- Standard result: cantilever with end load y_max = PL³/(3EI); simply supported with central load y = PL³/(48EI).
**Exam tip:** Keep the Macaulay bracket together while integrating - never expand it early.

## Quick self-check
1. Write the bending equation. - M/I = σ/y = E/R.
2. What is the shear stress at the extreme fibre of a beam? - Zero.
3. Why are Macaulay brackets useful? - They let one equation represent the bending moment across the whole beam with discontinuities.
