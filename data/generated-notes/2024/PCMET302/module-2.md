# Mechanics of Solids (PCMET302) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers torsion of circular shafts and the shear-force/bending-moment analysis of beams. It emphasises the torsion formula and shaft design, beam classification and conventions, and the differential relations used to draw SFD and BMD quickly and correctly.

## Torsion of circular shafts
The torsion theory assumes a circular cross-section, plane sections remaining plane, elastic isotropic material and small twist; it fails near stress concentrations and for non-circular sections. The governing relation is τ/r = T/J = Gθ/L, so τ = Tr/J and θ = TL/(GJ); torsional rigidity is GJ. The polar modulus is Zp = J/R, with J = πd⁴/32 for a solid shaft and π(D⁴ − d⁴)/32 for a hollow shaft. Shaft design checks both maximum shear stress and permissible angle of twist.

**Exam tip:** A hollow shaft is stronger per unit weight because material near the centre contributes little to J; compare at equal weight.

## Beams: classification and conventions
Beams are classified as cantilever, simply supported, overhanging, fixed (built-in) and continuous. Supports are rollers (one vertical reaction), pins or hinges (two reactions) and fixed supports (three reactions including a moment). Standard sign conventions: sagging bending moment positive, and upward shear positive on the left face (or state and consistently use another convention). Distributed loads are w(x) in force per length.

**Exam tip:** State the sign convention at the start of a solution; examiners credit consistency.

## Shear force and bending moment relations
Equilibrium of an element gives w = dV/dx and V = dM/dx, hence d²M/dx² = w. Shear is the area under the load curve and bending moment is the area under the shear diagram; a point load causes a jump in shear, and a concentrated moment causes a jump in bending moment. Maximum bending moment occurs where shear crosses zero.

**Exam tip:** Use the area relationships as a check on hand-drawn diagrams.

## SFD and BMD for standard cases
- Cantilever with end point load P: V = −P, M = −Px measured from the free end; maximum |M| = PL at the fixed end.
- Cantilever with UDL w: V = −wx, M = −wx²/2; maximum wL²/2 at the support.
- Simply supported with central point load P: reactions P/2, V = P/2 up to midspan then −P/2, Mmax = PL/4.
- Simply supported with point load at distance a from left (b from right): reactions Pb/L and Pa/L, Mmax = Pab/L under the load.
- Simply supported with UDL: V = wL/2 − wx, M = wLx/2 − wx²/2, Mmax = wL²/8 at midspan.

The point of inflection (contraflexure) is where the bending moment is zero and changes sign; it appears in overhanging and continuous beams.

**Exam tip:** Sketch first, compute reactions, then draw V and M using area relations; mark numerical maxima.

## Quick self-check
1. What is torsional rigidity? GJ, the product of shear modulus and polar moment of area.
2. Where does maximum bending moment occur? Where shear force is zero (or at a section of applied moment).
3. What is a point of inflection? A section where the bending moment is zero and changes sign.
