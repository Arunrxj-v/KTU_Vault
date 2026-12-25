# Structural Analysis - I (PCCET303) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers statically determinate trusses, cables and suspension bridges with three-hinged stiffening girders, and the moment-area method for beam deformations.

## Statically determinate trusses
A truss is an assembly of slender members connected at joints, assumed pinned, with loads applied only at joints.
- Determinacy: m + r = 2j for a determinate plane truss (m members, r reactions, j joints); m + r > 2j is indeterminate.
- Method of joints: isolate each joint, draw the free-body diagram, apply ΣFx = 0 and ΣFy = 0; start at a joint with at most two unknowns.
- Method of sections: cut the truss through at most three unknown members, apply equilibrium to one part - efficient for a few specific member forces.
- Zero-force members are identified by inspection at joints with two non-collinear members and no load, or three members with two collinear.
**Exam tip:** State tension/compression clearly and check a member by a second method.

## Cables and suspension bridges
- Loaded cables: for concentrated loads, the cable shape is a polygon with horizontal tension H constant; for uniformly distributed load along the horizontal, the cable takes a parabolic shape.
- Supports at the same level: for a UDL w over span L with sag d, H = wL²/(8d), and maximum tension T = √(H² + V²) at the supports.
- Supports at different levels: the horizontal tension is found from the moment relation and the geometry (the low point may lie outside the span).
- Suspension cable and backstays: the cable tension is shared; pressure on the tower is the resultant of the cable and backstay pulls.
- Length of a parabolic cable: L_c ≈ L + 8d²/(3L) for shallow sag.

## Three-hinged stiffening girder
A three-hinged suspension bridge has stiffening girders plus a cable and a central hinge.
- The structure is statically determinate: four reactions, three equilibrium equations plus the hinge condition (bending moment at the hinge is zero).
- Bending moments in the girder are found by superposition: the girder carries the load as a beam, and the cable's horizontal tension produces an upward component that "balances" the load.
- Shear force and bending moment diagrams follow from the net loading; the cable tension follows from the hinge equilibrium.

## Moment-area method
For a beam, the M/EI diagram is the curvature diagram; two theorems follow:
- Theorem 1: the change of slope between two sections equals the area of the M/EI diagram between them.
- Theorem 2: the tangential deviation of a point on the elastic curve from the tangent at another point equals the moment of the M/EI area between them, taken about the first point.
Applications:
- Cantilever with a point load W at the free end: slope at free end = WL²/(2EI), deflection = WL³/(3EI).
- Simply supported beam with UDL: maximum deflection = 5wL⁴/(384EI).
- Prismatic and varying cross-section beams: split M/EI into simple shapes (triangles, rectangles, parabolas) and sum areas and moments.

**Exam tip:** Draw the M/EI diagram first, then apply the two theorems - the method is particularly powerful for varying sections.

## Quick self-check
1. Condition for a determinate plane truss? - m + r = 2j.
2. Horizontal tension in a parabolic cable of span L and sag d carrying UDL w? - H = wL²/(8d).
3. What does the second moment-area theorem give? - The tangential deviation, equal to the moment of the M/EI area about the point.
