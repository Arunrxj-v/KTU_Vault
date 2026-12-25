# Vectorcalculus , Differential Equations And Transforms (MAT102) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module presents the vector integral theorems - Green's, the divergence theorem and Stokes' - together with the surface and flux integrals they connect. Each theorem converts an integral over a region into an integral over its boundary, and each has standard applications to areas, flux and work.

## Green's Theorem
If C is a positively oriented (counterclockwise), piecewise-smooth, simple closed curve bounding a plane region R, and P, Q have continuous partial derivatives on R:
**∮_C (P dx + Q dy) = ∬_R (∂Q/∂x − ∂P/∂y) dA.**
Hypotheses: simply connected domain, C oriented positively, P and Q continuously differentiable.

Applications:
- **Area** = (1/2)∮_C (x dy − y dx) = ∮_C x dy = −∮_C y dx.
- Example: for the ellipse x²/a² + y²/b² = 1, parametrise x = a cos t, y = b sin t and get area = πab.
- It converts a difficult line integral into a double integral, or vice versa.

## Surface Integrals
For a surface S given by z = g(x, y) over a region R in the xy-plane, with upward normal,
**∬_S f(x, y, z) dS = ∬_R f(x, y, g(x, y)) √(1 + g_x² + g_y²) dA.**
Similarly for x = g(y, z) or y = g(x, z) with the corresponding factor. dS is the area element; the integral of f = 1 gives the surface area.

## Flux Integrals
The flux of F through an oriented surface S is
**∬_S F · n dS = ∬_R F(x, y, g) · (−g_x i − g_y j + k) dA**
for the upward orientation. n is the unit normal; flux counts how much of F crosses S, and is positive in the direction of n.

## Divergence Theorem (Gauss)
For a solid region V bounded by a closed piecewise-smooth surface S with outward normal:
**∬_S F · n dS = ∭_V div F dV.**
It converts a flux surface integral into a volume integral.
Example: F = 2x i + 3y j + z³ k over the unit cube: ∭ (2 + 3 + 3z²) dV = 5 + 1 = 6.
It also gives **volume** = (1/3)∬_S r · n dS for r = x i + y j + z k.

## Stokes' Theorem
For an oriented surface S bounded by a simple closed curve C, with consistent orientation:
**∮_C F · dr = ∬_S (curl F) · n dS.**
It generalises Green's theorem to space and converts circulation into the flux of the curl.
Example: F = x² i + 3x j − y³ k over the circle x² + y² = 1, z = 0 (counterclockwise viewed from +z): curl F = (−3y², 0, 3), so the integral = 3π.

**Exam tip:** Check orientation carefully - Stokes' theorem requires the right-hand-rule matching of C and n.

## Quick self-check
1. *State the hypotheses of Green's theorem.* - C is a positively oriented, piecewise-smooth, simple closed curve bounding R; P, Q have continuous partial derivatives on R.
2. *What does the divergence theorem compute?* - The outward flux through a closed surface, as the volume integral of the divergence.
3. *How are Green's and Stokes' theorems related?* - Stokes' theorem reduces to Green's theorem for a planar surface and field; Green's is the plane case of Stokes'.
