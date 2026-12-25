# Mechanics of Solids (CE201) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module deals with stresses on inclined planes, principal stresses and Mohr's circle, short and slender columns (Euler and Rankine), and torsion of circular shafts including power transmission and strain energy.

## Stresses on inclined planes
For a uniaxial stress σ_x, on a plane inclined at θ: σ_n = σ_x cos²θ and τ = (σ_x/2) sin 2θ.
- For biaxial stresses σ_x and σ_y, use the plane-stress transformation equations.
- The maximum shear stress occurs on planes at 45°.

## Principal stresses and Mohr's circle
- Principal stresses: σ1,2 = (σx + σy)/2 ± √[((σx − σy)/2)² + τxy²].
- Principal planes carry zero shear stress: tan 2θp = 2τxy/(σx − σy).
- Maximum shear stress τmax = √[((σx − σy)/2)² + τxy²] = (σ1 − σ2)/2.
- Mohr's circle: centre at the average normal stress, radius τmax.
**Exam tip:** Draw the circle and read σ1, σ2 and τmax directly.

## Short columns
A short column fails by compression rather than buckling.
- Direct stress σ = P/A, plus bending stress σ_b = My/I when the load is eccentric.
- Kern of a section: the region within which an eccentric load causes no tensile stress (the middle third for a rectangle).
**Exam tip:** Find the kern for rectangular and circular sections.

## Slender columns
- Euler buckling load: P_cr = π²EI/L_e², where L_e is the effective length.
- Slenderness ratio = L_e/r, where r is the radius of gyration.
- Euler's formula holds only while the stress is below the proportional limit (long columns).
- Rankine's formula: P_R = σ_c A/[1 + a(L_e/r)²], with a = σ_c/(π²E).
**Exam tip:** Compare the validity ranges of Euler and Rankine formulas.

## Torsion of circular shafts
- τ/r = T/J = Gθ/L.
- Solid shaft J = πd⁴/32; hollow shaft J = π(D⁴ − d⁴)/32.
- Power transmitted: P = 2πNT/60 = Tω.
- Strain energy in torsion: U = T²L/(2GJ).
**Exam tip:** For the same area, a hollow shaft carries more torque than a solid one - explain why.

## Quick self-check
1. Give the formula for maximum shear stress in 2D. - τmax = √[((σx − σy)/2)² + τxy²].
2. What is the kern of a rectangular section? - The middle third.
3. Write Euler's buckling load formula. - P_cr = π²EI/L_e².
