# Structural Analysis-I (CET301) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Deflections matter for serviceability and for indeterminate analysis. This module covers the moment-area and conjugate-beam methods, their use for beams with varying sections, and the standard results for UDL and point loads.

## Moment-area method (Mohr's theorems)
- **Theorem 1:** the change of slope between two points equals the area of the M/EI diagram between them: `θB − θA = ∫(M/EI) dx`.
- **Theorem 2:** the vertical deviation of point B from the tangent at A equals the moment of the M/EI area between A and B about B: `tB/A = ∫ x (M/EI) dx`.

Deflections are found by drawing tangents and using geometry. Choose a point of known slope (a support) as the tangent origin.

**Exam tip:** split the M/EI diagram into simple shapes (triangle, rectangle, parabola) and take moments about the point where the deflection is wanted.

## Conjugate beam method
The real beam is replaced by a conjugate beam loaded with the M/EI diagram. Then:
- Conjugate shear = real slope.
- Conjugate bending moment = real deflection.

The support conditions are mapped so that the conjugate beam's reactions give the real beam's known slope and deflection.

## Conjugate beam principles (support mapping)
Real beam → conjugate beam:
- Fixed end → free end (and free end → fixed end).
- Simply supported end → simply supported end.
- Internal hinge → internal support (and internal support → internal hinge).

The conjugate beam must be stable and statically determinate. Example: a cantilever fixed at A and free at B becomes a conjugate beam free at A and fixed at B; the M/EI load then gives the real deflection as the conjugate bending moment.

## Deflection of beams with varying cross-section
If I varies along the beam, the M/EI diagram is no longer proportional to M; analyse in segments and integrate numerically. Methods:
- Moment-area using each segment's own M/EI.
- Conjugate beam with a stepped load.
- Unit-load method `∫ Mm/(EI) dx` with the correct EI in each segment.

Always use the true I for each section; a taper or notch changes the deflection locally.

## Deflection under UDL and point loads (standard results)
Simply supported beam, span L:
- Point load W at the centre: `δ = WL³/(48EI)`.
- Point load W at distances a and b from the supports (a+b = L): `δ at the load = Wa²b²/(3EIL)`.
- UDL w over the whole span: `δmax = 5wL⁴/(384EI)` at the centre.

Cantilever, length L:
- Point load W at the free end: `δ = WL³/(3EI)`.
- UDL w: `δ = wL⁴/(8EI)`.

Use superposition for combinations of loads.

## Prismatic beam deformation response
For a prismatic beam (constant EI), curvature = M/EI, so slope and deflection follow from integrating twice and applying boundary conditions. A stiffer (larger EI) beam deflects less; a longer beam deflects as L³ (point load) or L⁴ (UDL). The response is linear for linear-elastic material and small deflections.

## Quick self-check
1. State Mohr's second theorem. - The deviation of B from the tangent at A equals the moment of the M/EI area between A and B about B.
2. What are the conjugate-beam equivalents of slope and deflection? - Shear and bending moment.
3. Deflection at the centre of a simply supported beam with UDL? - 5wL⁴/(384EI).
