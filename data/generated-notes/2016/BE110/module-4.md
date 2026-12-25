# Engineering Graphics (BE110) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces computer-aided drafting: coordinate systems, drawing and editing commands, transformations, dimensioning and text, 2D drawing production, conversion between orthographic and isometric views, and solid modelling with sectioning. It is assessed through internal CAD practice only.

## Computer Aided Drafting Environment
- **Coordinate systems:** absolute (measured from the origin), relative (measured from the last point, e.g. `@50,20`), and polar (distance and angle, e.g. `@50<30`). Drawing limits, grid and snap help precise placement.
- **Drawing commands:** line, circle (centre-radius, diameter, three-point), arc, polygon (inscribed/circumscribed), ellipse, rectangle, polyline, spline.
- **Precision aids:** object snaps (endpoint, midpoint, centre, intersection, perpendicular), ortho mode, polar tracking, and object snap tracking.

## Editing, Transformations and Annotation
- **Transformations:** move, copy, rotate, scale, mirror, offset, array (rectangular and polar) - these reposition or duplicate existing geometry without redrawing it.
- **Other edit commands:** trim, extend, fillet, chamfer, explode, join, stretch.
- **Dimensioning:** linear, aligned, angular, radius, diameter and baseline/chain dimensioning; set dimension style (arrow size, text height, precision) before dimensioning. Dimensions must be readable and must not cross object lines.
- **Text editing:** single-line text and multiline text, with a style (font, height, alignment); notes, titles and labels complete a drawing.

## Creating 2D Drawings
- Set up the sheet: limits, units, layers (object lines, hidden lines, centre lines, dimensions in separate colours/line types), title block.
- Draw construction lines first, then the final geometry; keep line weights according to BIS practice.
- **Orthographic views from pictorial views:** choose the front view direction, block the object into a box in both views, transfer features between views using projectors, distinguish visible and hidden edges.
- **Isometric views from orthographic views:** construct the isometric axes and enclosing box, transfer each feature by its coordinates along the axes, draw elliptical circles for circular features.
- **Solid modelling and sectioning:** create a 3D solid by extrude/revolve, cut it with a section plane to obtain sections, and extract the 2D drawing with views and sections automatically generated.
- **Extraction of 2D drawings from solid models:** lay out views, choose scale, and add dimensions to the generated views.

**Exam tip:** In the CAD practical, manage layers and dimension styles first; a clean layered drawing with correct dimensions scores far better than a hurried accurate shape with no annotation.

## Quick self-check
1. What does `@30,0` mean in a CAD command prompt? - A relative displacement of 30 units in the positive X direction from the last point.
2. Which command creates a mirror image of selected geometry? - The mirror command.
3. Why use separate layers in a drawing? - To control line type, colour and visibility of object, hidden, centre and dimension lines independently.
