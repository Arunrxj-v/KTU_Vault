# Structural Analysis - I (PCCET303) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers three-hinged arches - Eddy's theorem and the analysis of parabolic and circular arches for thrust, bending moment, normal thrust and radial shear - and moving loads with influence lines for beams and overhanging beams.

## Three-hinged arches: action of an arch
An arch carries load mainly by axial compression, developing horizontal thrust that reduces bending. The three-hinged arch is determinate: reactions from three equilibrium equations plus the hinge condition (BM at the crown hinge = 0).
- Supports at the same level: vertical reactions as for a simply supported beam, and horizontal thrust H = M_C/d, where M_C is the bending moment at the hinge section of the corresponding simple beam and d the rise.

## Eddy's theorem
Eddy's theorem states that the bending moment at any section of an arch is equal to the corresponding simple-beam bending moment minus H times the vertical ordinate (rise) at that section. It shows that the horizontal thrust reduces the bending moment, and that for a parabolic arch under UDL the arch is free of bending (BM zero everywhere) when H matches the beam moment.

## Three-hinged parabolic and circular arches
- Parabolic arch under UDL: H = wL²/(8d); BM at any section x: M = (wx/2)(L − x) − H y(x), with y = 4d x(L − x)/L².
- Circular arch: geometry y = √(R² − (x − L/2)²) − (R − d); analysis uses the same three-hinge approach.
- At any section: normal thrust N = H cos θ + V sin θ (components resolved along the tangent), and radial shear S = V cos θ − H sin θ, where θ is the slope of the arch axis at that section and V the vertical shear of the beam.
- Bending moment M = M_beam − H y.

**Exam tip:** Always compute H first, then use Eddy's theorem at the required section; check normal thrust and radial shear with a clear sketch of θ.

## Moving loads and influence lines
A moving load changes the response at a section as it travels. An influence line plots a response (reaction, shear, bending moment) at a fixed section as a unit load moves along the span.
- Influence line for reaction at A of a simple beam: ordinate (L − x)/L.
- Shear force at a section: influence line jumps from +1 to −1 across the section.
- Bending moment at a section: ordinate = a(L − a)/L at the section, zero at supports - triangular diagram.
- Overhanging beams: extend the lines beyond the supports, with negative ordinates in the overhangs.

## Analysis for different types of moving loads
The maximum response is found by positioning the load system where the influence ordinates are largest:
- Single concentrated load: maximum at the peak ordinate.
- Several concentrated loads: position so that the heaviest load is at the peak, and compare arrangements - the maximum ordinate sum ΣP y.
- UDL shorter than the span: place it over the region of same-sign ordinates.
- UDL longer than the span: cover the whole positive/negative region.
- Conditions for maximum bending moment and shear force: shear is maximum at the section when the load is just at the section; bending moment is maximum when the shear changes sign (or by the influence-line criterion).

## Quick self-check
1. State Eddy's theorem. - M_arch = M_beam − H·y.
2. Horizontal thrust of a three-hinged parabolic arch under UDL? - H = wL²/(8d).
3. What is an influence line? - A graph of a response at a fixed section as a unit load moves across the structure.
