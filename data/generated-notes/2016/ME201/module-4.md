# Mechanics of Solids (ME201) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Beams carry transverse loads, producing shear forces, bending moments and the normal and shear stresses that come with them. This module covers the relationships between load, shear force and bending moment, the construction of diagrams, and the calculation of bending and shear stresses in common sections.

## Load, shear force and bending moment
For a beam element of length dx carrying distributed load w:

- Shear force: dV/dx = −w (with the sign convention of upward load positive).
- Bending moment: dM/dx = V.
- Consequently d²M/dx² = −w.
- Points where V = 0 locate maximum or minimum bending moment.

**Past KTU question:** Derive an expression for the relation between load, shear force and bending moment.

**Exam tip:** Always define your sign convention before drawing the diagrams - it is half the marks.

## Shear force and bending moment diagrams
**Past KTU question:** Draw the shear force and bending moment diagrams for a cantilever beam 5 m long carrying a 10 kN point load at the free end and a 20 kN load at 4 m from the free end.

- Start from the free end with zero shear and moment.
- Shear jumps by each concentrated load; between loads it is constant.
- Bending moment is the area under the shear diagram, and is linear between point loads.
- Maximum moment occurs at the support and is 10×5 + 20×1 = 70 kN·m (with signs per convention).

## Bending stress
The flexure formula: σ/y = M/I = E/R.

- σ is the normal stress at distance y from the neutral axis; I is the second moment of area.
- For a rectangle, I = bd³/12; for a circle, I = πd⁴/64.
- Sections are often doubly symmetric (I-beam); unsymmetric sections need the centroid and parallel-axis theorem.

**Past KTU question:** A simply supported cast iron beam of total span 8 m carries a uniformly distributed load of 1.5 kN/m. The T-section has a top flange 100 mm × 20 mm and a web 80 mm × 20 mm. Determine the maximum tensile and compressive stresses.

- Locate the centroid from the base, compute I about the centroidal axis, then M_max = wL²/8 = 12 kN·m, and σ = My/I at the extreme fibres.
- Cast iron is stronger in compression, so check which fibre is in tension.

**Exam tip:** Keep y on the same side of the neutral axis as the stress sign you report.

## Shear stress distribution
The shear formula is τ = VQ/(Ib), where Q is the first moment of the area beyond the level considered and b is the width there.

- Rectangular section: parabolic distribution, τ_max = 1.5V/A at the neutral axis.
- Solid circular section: τ_max = 4V/(3A).
- I-section: the web carries most of the shear; at the neutral axis τ ≈ V/(A_web) approximately.

**Past KTU question:** Draw the shear stress distribution for a symmetrical I-section 350 mm × 150 mm with web thickness 10 mm and flange thickness 20 mm, subjected to a shear force of 40 kN.

- Compute I about the centroid, then evaluate τ in the flange and at several depths of the web.
- The shear stress jumps where the width changes.

**Exam tip:** In an I-beam, shear is nearly uniform over the web - a useful approximation for design.

## Quick self-check
1. Where is bending moment maximum? - Where shear force is zero or at a support/point load.
2. Formula for bending stress? - σ = My/I.
3. Where is shear stress maximum in a rectangular section? - At the neutral axis, τ = 1.5V/A.
