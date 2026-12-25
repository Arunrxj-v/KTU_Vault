# Cadcam (221TME008) - Module 1
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
CAD/CAM begins with computer-aided design: representing a product digitally so it can be analysed, modified and later manufactured. This module covers the design process, geometric modelling approaches, coordinate transformations and the feature-based parametric style of modern CAD.

## The design process and computer-aided design
Design proceeds from need identification through conceptual design, embodiment and detail design to documentation. CAD supports each stage with drafting, 3D modelling, analysis and data management.

- CAD = creating, analysing and modifying a design with a computer.
- CAE adds engineering analysis (FEA, kinematics, thermal).
- CAM converts the design model into manufacturing instructions.

**Exam tip:** Keep the trio CAD-CAE-CAM distinct in definitions: design, analysis, manufacturing.

## Geometric modelling: wireframe, surface and solid
- Wireframe: edges and vertices only; ambiguous and unsuitable for volume calculations.
- Surface: faces and patches; adequate for aesthetic parts and sheet-like objects.
- Solid: closed, watertight volumes with topology; supports mass properties, sections and boolean operations.

Solids can be built by primitives and boolean operations (union, difference, intersection), by sweep (extrude, revolve), or by boundary representation.

**Exam tip:** A solid model is "complete and unambiguous" - wireframe is not - because it carries topology and volume information.

## Coordinate transformations
Points are transformed with homogeneous coordinates so that translation becomes matrix multiplication:

`[x'] = [T] [x]`

with `T` a 4x4 matrix combining rotation, translation and scaling. Composite transforms multiply in order: `T = T_translate * T_rotate * T_scale`.

Tiny example: rotating a point 90 degrees about z maps `(1, 0)` to `(0, 1)`.

**Exam tip:** Matrix order matters - transformations are applied right to left when written as a product.

## Parametric and feature-based modelling
Modern CAD is history-based: features such as extrude, hole, fillet and pattern are stored with their parameters, and the model rebuilds when a dimension changes.

- Parameters and constraints drive geometry.
- Associativity propagates a change from model to drawing and downstream CAM.
- Design tables and configurations create part families.

**Exam tip:** Distinguish *parametric* (dimensions drive shape) from *variational* (solver satisfies geometric constraints) modelling.

## Quick self-check
1. Why is a solid model preferred over wireframe for engineering? It is complete, unambiguous and supports volume and mass properties.
2. What does a 4x4 homogeneous matrix allow that a 3x3 rotation matrix cannot? Translation combined with rotation in one multiplication.
3. What is feature-based modelling? Building geometry from parametric manufacturing-like features stored in a rebuildable history.
