# Calculus (MA101) - Module 6
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module completes vector calculus with the three big integral theorems: Green's theorem for plane regions, surface integrals, the divergence theorem, and Stokes' theorem - all treated without proof and applied in rectangular coordinate regions.

## Green's theorem
If C is a positively oriented, piecewise-smooth, simple closed curve bounding a region D in the plane, and P, Q have continuous partial derivatives:

**∮_C (P dx + Q dy) = ∬_D (∂Q/∂x − ∂P/∂y) dA**

It converts a line integral around a closed curve into a double integral over the enclosed area (and vice versa). It holds only for simply connected regions in the plane, as in this course.

Example: for C the unit circle and F = (−y, x): ∮ (−y dx + x dy) = ∬_D 2 dA = 2π, which matches the direct computation.

## Surface integrals
For a surface S parametrised by r(u, v), the surface element is dS = |r_u × r_v| du dv.
- **Scalar surface integral:** ∬_S f dS - e.g., surface area when f = 1, or mass of a shell with density f.
- **Vector surface integral (flux):** ∬_S F · n dS, where n is the unit normal - it measures how much F flows through S. With an oriented parametrisation, n dS = (r_u × r_v) du dv.

For a graph z = g(x, y): dS = √(1 + g_x² + g_y²) dx dy, and the upward flux of F = (P, Q, R) is ∬ (−P g_x − Q g_y + R) dx dy.

## Divergence theorem
If V is a solid bounded by a closed surface S with outward unit normal n, and F is smooth:

**∬_S F · n dS = ∭_V (∇ · F) dV**

It converts flux through a closed surface into a triple integral of divergence. Example: F = x i + y j + z k over the unit sphere gives ∬ F·n dS = ∭ 3 dV = 3 × (4π/3) = 4π.

## Stokes' theorem
If S is an oriented surface with boundary curve C (oriented consistently) and F is smooth:

**∮_C F · dr = ∬_S (∇ × F) · n dS**

It converts a line integral around C into the flux of curl F through any surface spanning C. For a closed surface, the boundary is empty and the flux of curl is zero.

## Relationships between the theorems
Green's theorem is the planar case of Stokes' theorem (with F = P i + Q j and a flat surface). The divergence theorem and Stokes' theorem are higher-dimensional analogues of the fundamental theorem of calculus: one side uses a boundary, the other a derivative.

**Exam tip:** Before integrating, check whether the theorem simplifies the problem - a closed surface suggests the divergence theorem, and a closed curve suggests Stokes' or Green's theorem.

## Quick self-check
1. State Green's theorem. ∮_C P dx + Q dy = ∬_D (Q_x − P_y) dA for a positively oriented closed curve.
2. What does the divergence theorem convert? Flux through a closed surface into a triple integral of divergence.
3. What does Stokes' theorem convert? A line integral around a curve into a surface integral of curl.
