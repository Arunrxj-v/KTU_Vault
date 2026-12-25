# Structural Analysis-I (CET301) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Arches carry load mainly by compression, and moving loads demand influence lines rather than single-load analysis. This module covers three-hinged arches, influence lines for reactions, shear and moment, arch thrust and shear, moving load patterns and Eddy's theorem.

## Three-hinged arches
A three-hinged arch (hinges at both supports and the crown) is statically determinate.
- Vertical reactions from ΣM about each support.
- Horizontal thrust H from ΣM about the crown hinge: `H = Mc/d`, where Mc is the free bending moment at the crown due to the loads and d is the rise.
- For a parabolic arch under uniform load along the span, H is constant and the bending moment is zero - the ideal arch shape.

**Exam tip:** the crown hinge condition (zero bending moment at the crown) gives H directly.

## Influence lines for reaction, shear and bending moment
An influence line shows how a response (reaction, SF, BM) varies as a unit load moves across the structure.
- Reaction at A: ordinate equals the influence line for RA, which for a simply supported beam is 1 at A falling linearly to 0 at B.
- Shear at a section C (distance a from A): ordinate +1 at A falling to (L−a)/L just left of C, jumping to −a/L just right of C, and 0 at B.
- BM at C: a triangle with peak `a(L−a)/L` under C and zero at both supports.

They are used with moving loads by placing loads over the worst ordinates (largest area of one sign).

## Normal thrust and radial shear in arches
At a section where the arch axis is inclined at θ:
- `Normal thrust N = H cos θ + V sin θ`.
- `Radial shear Q = V cos θ − H sin θ`.
- Bending moment `M = M_free − H y`, where M_free is the moment as if the arch were a beam and y the rise at the section.

For a three-hinged arch of parabolic shape under uniform load, M is zero along the arch.

## Moving loads: UDL shorter and longer than span
To find the maximum BM or shear at a section:
- **UDL longer than the span:** load the whole span and use the total area of the influence line.
- **UDL shorter than the span:** place the UDL over the region where the influence-line ordinates are maximum and of the same sign; the critical position often has equal ordinates at the two ends of the load.
- For maximum shear at a section, load one side of the section according to the sign of the influence line.

**Exam tip:** the maximum value equals the load intensity times the largest area under the influence line covered by the load.

## Multiple concentrated moving loads
Try each wheel or load at the section (and other critical positions) and compute the response from the influence line: `R = Σ Pi yi`. For BM the critical position is where the average load to the left of the section balances the average load to the right. A table of positions is the practical way to be sure.

## Eddy's theorem
Eddy's theorem: in a parabolic arch carrying a uniformly distributed load over the span, the bending moment at every section is zero - the arch is funicular for that loading, the horizontal thrust is `H = wL²/(8d)`, and the arch is in pure compression. More generally, `M = M0 − H y`; if y is proportional to M0/H, the arch has no bending.

## Quick self-check
1. How is H found for a three-hinged arch? - From zero moment at the crown: H = Mc/d.
2. What is an influence line? - A graph of a response as a unit load moves across the structure.
3. State Eddy's theorem. - A parabolic arch under uniform load has zero bending moment and is in pure compression.
