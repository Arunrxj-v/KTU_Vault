# Mechanics of Solids (CET201) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers combined stress states: stresses on inclined planes, principal stresses and Mohr's circle; the analysis of short columns (direct plus bending) and slender columns (Euler and Rankine); and torsion of solid and hollow circular shafts with power transmission and strain energy.

## Plane stress transformation
For a plane stress state (σx, σy, τxy), the stresses on a plane inclined at θ are:
- σ_n = (σx + σy)/2 + ((σx − σy)/2)cos 2θ + τxy sin 2θ.
- τ_nt = −((σx − σy)/2)sin 2θ + τxy cos 2θ.
- For uniaxial tension σx: σ_n = σx cos²θ and τ = (σx/2)sin 2θ.
**Exam tip:** Check the uniaxial case as a special case of the general formula.

## Principal stresses and Mohr's circle
- σ1,2 = (σx + σy)/2 ± √[((σx − σy)/2)² + τxy²].
- Principal planes: tan 2θp = 2τxy/(σx − σy); shear is zero there.
- τmax = (σ1 − σ2)/2 at 45° to the principal planes.
- Mohr's circle: centre C = ((σx + σy)/2, 0) and radius R = τmax; rotation on the circle is 2θ.
**Exam tip:** Draw the circle to scale and read off σ1, σ2, τmax and the principal angle.

## Short columns
- Combined stress: σ = P/A ± My/I (eccentric load).
- Kern of a section: the load must act within it to avoid tension; for a rectangle it is the middle third.
**Exam tip:** For a circular section the kern is a circle of diameter d/4.

## Slender columns (buckling)
- Euler load: P_cr = π²EI/L_e²; effective lengths: both ends pinned L, fixed-fixed L/2, fixed-free 2L, fixed-pinned 0.7L.
- Slenderness ratio λ = L_e/r; r = √(I/A).
- Euler is valid only for λ large enough that σ_cr < proportional limit.
- Rankine-Gordon: P_R = σ_c A/[1 + a(L_e/r)²] with a = σ_c/(π²E); it fits both short and long columns.
**Exam tip:** Compare Euler and Rankine for a given column and explain the valid range.

## Torsion of circular shafts
- τ/r = T/J = Gθ/L.
- J = πd⁴/32 (solid), π(D⁴ − d⁴)/32 (hollow).
- Power: P = Tω = 2πNT/60.
- Strain energy: U = T²L/(2GJ).
**Exam tip:** Explain why a hollow shaft is more efficient in torsion (material farther from the axis).

## Quick self-check
1. Give the principal stress formula. - σ1,2 = (σx + σy)/2 ± √[((σx − σy)/2)² + τxy²].
2. What is the kern of a rectangular section? - The middle third.
3. Write the torsion equation. - τ/r = T/J = Gθ/L.
