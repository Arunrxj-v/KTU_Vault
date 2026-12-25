# Calculus (MA101) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module covers multiple integrals: double integrals over rectangles and general regions, reversing the order of integration, area as a double integral, and triple integrals in Cartesian coordinates with volume as their application.

## Double integrals
For f(x, y) over a rectangle R = [a, b] × [c, d], Fubini's theorem allows the integral to be evaluated as iterated integrals:

**∬_R f dA = ∫[c,d] ∫[a,b] f(x, y) dx dy = ∫[a,b] ∫[c,d] f(x, y) dy dx**

when f is continuous. Geometrically, if f ≥ 0, the double integral is the volume under the surface z = f(x, y) over R.

## Double integrals over non-rectangular regions
- **Type I (vertical slices):** D = {(x, y): a ≤ x ≤ b, g₁(x) ≤ y ≤ g₂(x)}:

**∬_D f dA = ∫[a,b] ∫[g₁(x), g₂(x)] f(x, y) dy dx**

- **Type II (horizontal slices):** x between functions of y.
Split the region if a single description fails.

## Reversing the order of integration
Sometimes the integral is impossible in one order. Sketch the region, rewrite its description in the other order, and change the limits accordingly.

Example: ∫[0,1] ∫[x,1] e^(y²) dy dx cannot be integrated in y. The region is 0 ≤ x ≤ y ≤ 1, so reversing gives ∫[0,1] ∫[0,y] e^(y²) dx dy = ∫[0,1] y e^(y²) dy = (e − 1)/2.

## Area as a double integral
Area(D) = ∬_D 1 dA. For a region between y = g₁(x) and y = g₂(x) on [a, b], this reduces to ∫(g₂ − g₁) dx, recovering the single-variable area formula.

## Triple integrals (Cartesian coordinates)
Over a box B = [a, b] × [c, d] × [e, f]:

**∭_B f dV = ∫[e,f] ∫[c,d] ∫[a,b] f(x, y, z) dx dy dz**

More general regions are handled by nesting limits: for a solid with z between surfaces z₁(x, y) and z₂(x, y) over D in the xy-plane:

∭ f dV = ∬_D [∫[z₁, z₂] f dz] dA

## Volume as a triple integral
Volume(V) = ∭_V 1 dV. Example: the volume of the tetrahedron x + y + z ≤ 1, x, y, z ≥ 0 is

∫[0,1]∫[0,1−x]∫[0,1−x−y] dz dy dx = 1/6.

**Exam tip:** Always sketch the region before reversing limits or setting triple integrals - most errors come from wrong limits, not wrong integration.

## Quick self-check
1. State Fubini's theorem for a rectangle. The double integral equals either iterated integral when f is continuous.
2. How is area expressed as a double integral? ∬_D 1 dA.
3. How is volume expressed as a triple integral? ∭_V 1 dV.
