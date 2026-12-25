# Mechanics of Solids (PCMET302) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module treats bending stresses and beam deflections. It derives the flexure formula for a rectangular section and then applies the moment-curvature relation using double integration and Macaulay's method.

## Pure bending and the flexure formula
For a beam in pure bending, the normal strain varies linearly from the neutral axis: ε = y/R. With σ = Eε, equilibrium of the normal force and the moment gives σ/y = M/I = E/R. The flexure formula is therefore σ = My/I, with maximum stress at the extreme fibre: σmax = M/Z, where the section modulus is Z = I/ymax. Flexural rigidity is EI. For a rectangular section I = bd³/12 and Z = bd²/6.

Assumptions and limitations: plane sections remain plane, the material is homogeneous, isotropic and elastic, the beam is initially straight, deflections are small, and the neutral axis passes through the centroid; the formula ignores shear and stress concentrations.

**Exam tip:** Derive the rectangular-section result explicitly, since the syllabus restricts derivation and problems to that section.

A quick numerical check: for a rectangular beam with b = 50 mm, d = 100 mm and M = 5 kN·m, I = bd³/12 = 4.17 × 10⁶ mm⁴, so σmax = M(d/2)/I = 5 × 10⁶ × 50/4.17 × 10⁶ ≈ 60 N/mm².

## Deflection of beams
The moment-curvature relation is EI d²y/dx² = M(x), assuming small slope and linear elasticity. Double integration gives slope and deflection with two constants determined from boundary conditions: for a simply supported beam y = 0 at both supports; for a cantilever y = 0 and dy/dx = 0 at the fixed end; symmetry conditions apply at midspan for symmetric loading.

Macaulay's method writes a single moment equation with bracket terms ⟨x − a⟩ that are ignored for x < a. Integrating twice through the brackets automatically applies each load's discontinuity, reducing the constants to two for the whole beam. Procedure: find reactions, write M(x) with brackets, integrate for EI y′ and EI y, apply boundary conditions, then solve for the constants.

As a check on an integration, the simply supported beam with a central point load P gives ymax = PL³/(48EI) at midspan, a standard result worth remembering.

**Exam tip:** Be meticulous with the sign of each bracket term; a dropped bracket is the usual source of wrong constants.

## Quick self-check
1. What is the section modulus of a rectangular section? Z = bd²/6.
2. What does EI represent? Flexural rigidity, the beam's resistance to bending curvature.
3. Why is Macaulay's method convenient? One equation with bracket terms covers the whole beam, leaving only two constants.
