# Mathematics for Electrical Science and Physical Science – 2 (GYMAT201) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module presents the three big integral theorems that link line, surface and volume integrals: Green's theorem in the plane, the divergence theorem and Stokes' theorem, together with surface and flux integrals over surfaces z = g(x, y) and applications to area and flux.
## Surface integrals over z = g(x, y)
For a surface S given by z = g(x, y) over a region R in the xy-plane, the area element is dS = √(1 + g_x² + g_y²) dA.
- ∬_S f(x, y, z) dS = ∬_R f(x, y, g(x, y)) √(1 + g_x² + g_y²) dA.
- Example: for the plane z = 1 over the unit square, dS = dA and the area is 1.
## Flux integrals over z = g(x, y)
The flux of F through S with upward normal is ∬_S F · n dS.
- With n dS = ⟨−g_x, −g_y, 1⟩ dA, flux = ∬_R (P(−g_x) + Q(−g_y) + R) dA.
- Choose the opposite sign for a downward orientation.
**Exam tip:** compute the normal vector once and reuse it.
## Green's theorem
For a positively oriented simple closed curve C bounding R and nice P, Q:
∮_C (P dx + Q dy) = ∬_R (Q_x − P_y) dA.
- It converts a line integral to a double integral, often simplifying work.
- Area formula: A = ½ ∮_C (x dy − y dx).
- Example: with P = −y, Q = x, the left side is 2 × area, matching Q_x − P_y = 2.
## Divergence theorem
∬_S F · n dS = ∭_V (∇·F) dV for a closed surface S bounding V, n outward.
- It turns a flux integral over a closed surface into a triple integral of divergence.
- Useful when the surface has several pieces but the solid is simple.
- Example: F = ⟨x, y, z⟩ over the unit sphere gives flux 3 × (4π/3) = 4π.
## Stokes' theorem
∮_C F · dr = ∬_S (curl F) · n dS for a surface S bounded by C with consistent orientation.
- It is Green's theorem lifted to three dimensions (Green's theorem is Stokes for a planar surface).
- Orientation: the normal follows the right-hand rule relative to the traversal of C.
## Quick self-check
1. State Green's theorem. ∮(P dx + Q dy) = ∬(Q_x − P_y) dA.
2. What is dS for z = x + y? √3 dA.
3. Flux of F = ⟨x, y, z⟩ through the unit sphere? 4π.
