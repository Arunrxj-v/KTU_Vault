# Design of Concrete Structures (CET303) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module extends flexural design beyond the singly reinforced section: doubly reinforced beams for compression steel, flanged T- and L-beams, and the design of one-way and two-way slabs. Numerical design of slabs is the most exam-relevant part.

## Doubly reinforced beams - theory
Compression steel is added when `Mu > Mu,lim` or when the section depth is restricted.
- The section is treated as two parts: a **balanced section** carrying `Mu,lim` and a **couple** formed by compression steel `Asc` and an equal extra tensile steel.
- Extra moment: `Mu2 = Asc (fsc − 0.446 fck)(d − d')`, where `fsc` is the compressive stress in steel (from Table F of SP 16 for `d'/d` and `xu`).
- Total steel: `Ast = Ast1 + Ast2`, with `Ast2 = Asc fsc / (0.87 fy)`.
- **Exam tip:** assume `xu = xu,max` when designing a doubly reinforced section for the full limiting moment.

## Flanged beams - IS code provisions
T-beams (flange on one side of a web) and L-beams occur when slabs are cast monolithically with beams.
- Effective flange width `bf` is limited by IS 456 Cl 23.1: for a T-beam, `bf = b + 0.2 l0` (or span/3), whichever is smaller, where `l0` is the distance between points of zero moment. For an L-beam, `bf = bw + 0.1 l0` (or span/12 + bw).
- The flange thickness `Df` matters: if `Df > 0.2d`, the full flange can be assumed to carry compression (Cl 23.1.2).
- Neutral axis may fall in the flange (treated like a rectangular beam of width `bf`) or in the web.
- **Exam tip:** the effective width clauses are often asked as a short 2-3 mark question - memorize the T-beam and L-beam formulas.

## One-way slabs
A slab supported on two opposite sides only bends in one direction.
- **Basic rules:** span/depth about 25-30 for one-way slabs (IS 456 Cl 23.2.1 has exact `l/d` values - e.g. 20 for simply supported, 26 for continuous); minimum steel `0.15%` for Fe250 and `0.12%` for higher grades; maximum spacing `3d` or 300 mm for main steel.
- **Design load** = dead load (self weight `25 D`) + live load + finishes, factored by 1.5.
- **Steps:** choose depth, compute `Mu = w l²/8`, find `Ast` from `Mu = 0.87 fy Ast d(1 − fy Ast/(fck b d))`, check shear and deflection, choose bars and spacing, provide distribution steel.
- Main steel runs along the short span; distribution steel is perpendicular.

## Two-way slabs
A slab supported on all four edges carries load in both directions.
- Load sharing depends on `ly/lx`; when `ly/lx ≥ 2`, it behaves as a one-way slab.
- IS 456 Cl 24.4 gives the rules for slabs without beams; Annex/Table 26 gives moment coefficients for rectangular panels for nine boundary conditions (`αx wx lx²` type).
- **Design steps:** span ratio, choose depth from `l/d` times a modification factor, compute `Mx = αx w lx²` and `My = αy w lx²`, design steel in both directions, check shear at the margin and deflection.
- **Exam tip:** state the corner reinforcement requirement (torsion reinforcement at corners) - it is a favourite theory question.

## Quick self-check
1. When do you need compression steel? - When the applied moment exceeds `Mu,lim` or the depth is limited.
2. What is the effective flange width of a T-beam? - `b + 0.2 l0`, limited to span/3.
3. When does a two-way slab behave as one-way? - When `ly/lx ≥ 2`.
