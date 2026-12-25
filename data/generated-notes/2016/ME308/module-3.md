# COMPUTER AIDED DESIGN AND ANALYSIS (ME308) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module treats three-dimensional computer graphics and solid modelling: algebraic and geometric forms of curves, tangents and normals, blending functions, the standard curve families (lines, conics, cubic splines, Bezier and B-spline), solid representation schemes and coordinate systems.

## Algebraic and geometric forms
A curve can be described in three equivalent algebraic forms:
- **Explicit:** `y = f(x)` - simple, but cannot represent closed or vertical curves.
- **Implicit:** `f(x, y) = 0` - handles closed curves and easy inside/outside tests.
- **Parametric:** `x = x(t)`, `y = y(t)` - each coordinate is a function of an independent parameter `t`.

Parametric form is preferred in CAD because it is axis-independent, extends naturally to 3D, gives well-behaved tangents, and supports animation and clipping.
**Exam tip:** Be ready to convert a circle among all three forms: `x2 + y2 = r2` (implicit), `x = r cos(t)`, `y = r sin(t)` (parametric).

## Geometric forms, tangents and normals
Geometric forms are the shapes themselves - points, lines, circles and conics. For a parametric curve `P(t) = [x(t), y(t)]`, the tangent vector is `P'(t) = [x'(t), y'(t)]` and the unit tangent is `P'(t)/|P'(t)|`. The normal is perpendicular to the tangent: `N = [-y'(t), x'(t)]` (normalised). Tangents and normals are needed for offset curves, surface rendering, tool-path generation and mesh normal shading.

## Blending functions
A curve can be written as a weighted sum of control points:
`P(t) = sum(Bi(t) * Pi)`, where `Bi(t)` are blending (basis) functions.
The choice of blending functions defines the curve family. For Bezier curves they are Bernstein polynomials; for B-splines they are piecewise polynomial basis functions. Properties of the blending functions (partition of unity, positivity, local support) determine properties of the curve (convex hull, variation diminishing, local control).

## Straight lines and conics
- **Line segment:** `P(t) = P0 + t(P1 - P0)`, `0 <= t <= 1`.
- **Conics:** circle, ellipse, parabola and hyperbola, all expressible parametrically or as quadratic equations.

Conics are usually evaluated directly or drawn with Bresenham-style algorithms.

## Cubic splines, Bezier curves and B-splines
**Cubic splines** are piecewise cubic polynomials joined with continuity conditions (C0 position, C1 tangent, C2 curvature). They interpolate the given data points and are ideal for smooth curves through points.

**Bezier curves** of degree `n` use `n+1` control points:
`P(t) = sum(i=0..n) [C(n,i) * (1-t)^(n-i) * t^i * Pi]`.
They interpolate the end points, lie inside the convex hull of the control polygon, and have tangent directions `P0P1` and `Pn-1Pn` at the ends. Increasing one control point affects the entire curve (global control).

**B-spline curves** use basis functions defined over a knot vector:
`P(t) = sum(Ni,k(t) * Pi)`.
They offer local control (moving one point affects only a few spans), degree independent of the number of control points, and controllable continuity (`C^(k-2)` for degree `k-1`). Clamped (open) and closed forms exist.
**Exam tip:** Compare Bezier (global control, convex hull) with B-spline (local control, knot vector) - a standard 5-mark question.

## Solid models and representation schemes
- **Boundary representation (B-rep):** stores faces, edges and vertices with topology plus surface geometry. Precise and good for display, but complex.
- **Constructive solid geometry (CSG):** a tree of primitives combined by Boolean operations. Compact and robust, but surface extraction is needed for display.
- **Sweep representation:** extrude or revolve a 2D profile along a path.
- **Cell decomposition:** the solid is divided into simple cells (e.g. cubes).
- **Spatial occupancy enumeration:** a voxel grid marks occupied cells; simple Boolean operations but enormous memory and approximate boundaries.

**Exam tip:** Match each scheme to its strength: B-rep (accuracy), CSG (compactness), voxels (simplicity).

## Coordinate systems for solid modelling
A CAD system uses several frames: model (object/local) coordinates where geometry is defined, world coordinates for the scene, viewing coordinates attached to the camera, and device/screen coordinates for display. Transformations map between them, typically with right-handed systems in 3D (x cross y = z).

## Quick self-check
1. Why is parametric form preferred for curves in CAD? Answer: It is axis-independent, extends to 3D and gives well-defined tangents.
2. What is the main difference between Bezier and B-spline curves? Answer: Bezier has global control and interpolates the ends; B-spline has local control with a knot vector.
3. Which solid representation uses Boolean trees of primitives? Answer: Constructive solid geometry (CSG).
