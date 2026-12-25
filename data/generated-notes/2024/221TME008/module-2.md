# Cadcam (221TME008) - Module 2
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
How a computer stores shape determines what can be done with it. This module compares the main solid and surface representation schemes, introduces free-form curves and surfaces, and explains the exchange formats that move models between CAD and CAM systems.

## Solid representation schemes
- Boundary representation (B-rep): stores faces bounded by edges and vertices, plus topology (face-adjacency). Compact and good for display, but closure checks are needed.
- Constructive solid geometry (CSG): stores a tree of primitives combined by booleans. Simple and robust, but extracting a mesh requires evaluation.
- Sweep representation: a profile moved along a path (extrusion, revolution).
- Cell decomposition and octrees: space subdivision, useful for voxel-style tasks.
- Primitive instancing: parametric instances of generic objects.

**Exam tip:** B-rep stores the *boundary*, CSG stores the *recipe*. Be ready to compare memory, evaluation and editing differences.

## Curves and surfaces
Free-form geometry uses parametric curves with blending functions.

- Bezier curve: control points, Bernstein basis; the curve lies within the convex hull.
- B-spline: local control - moving one control point affects only a local segment.
- NURBS: rational B-spline with weights, able to represent conics exactly; the standard for CAD exchange.

For a Bezier curve of degree `n`: `P(t) = Σ B_i,n(t) P_i`, `0 <= t <= 1`.

Surfaces extend these forms as tensor products (Bezier patches, NURBS surfaces).

**Exam tip:** NURBS can represent both free-form curves and exact circles - that is why it dominates CAD interchange.

## Data exchange formats
- IGES: older neutral format for curves, surfaces and drawings.
- STEP (ISO 10303): modern neutral standard carrying geometry, topology, features and product structure.
- STL: triangle mesh for rapid prototyping; loses topology and units are implicit.
- DXF: mostly 2D drawing exchange.
- Vendor-native formats: richest data but least portable.

**Exam tip:** STL is a mesh, not a solid - repairing it is a common preprocessing step in additive manufacturing.

## Data management and PLM
CAD data must be versioned, released and shared. Product data management (PDM) handles files, revisions and approvals; product lifecycle management (PLM) extends this across design, manufacturing, service and retirement.

Associativity between model, drawing, analysis and CAM reduces rework when a design changes.

**Exam tip:** Revision control and access rights are the core functions to mention for PDM questions.

## Quick self-check
1. Which scheme stores a boolean tree of primitives? CSG.
2. Why is NURBS widely used in CAD? It represents free-form and exact conic geometry with local control.
3. What does STL lose compared with STEP? Topology, units and exact surfaces - it keeps only triangles.
