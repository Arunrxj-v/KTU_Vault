# Concepts In Computer Graphics And Image Processing (AIT322) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers 2D viewing and clipping, 3D projections, and the basics of visible-surface determination.

## The 2D viewing pipeline
Steps: model coordinates → world coordinates (model transform) → viewing coordinates (camera/window setup) → normalised device coordinates (window-to-viewport mapping) → device coordinates (rasterisation), with clipping applied in the viewing stage. The window defines what is seen; the viewport defines where it is drawn on screen.
**Past KTU question:** Discuss the steps in 2D Viewing Pipeline with the help of a diagram.

## Window-to-viewport transformation
Given window (xwmin, ywmin) to (xwmax, ywmax) and viewport (xvmin, yvmin) to (xvmax, yvmax):
x_v = xvmin + (x − xwmin) · (xvmax − xvmin)/(xwmax − xwmin)
y_v = yvmin + (y − ywmin) · (yvmax − yvmin)/(ywmax − ywmin)
This is a scaling plus translation, i.e. a composite affine transform.
**Past KTU question:** Derive the equation for Window to Viewport transformation.
**Past KTU question:** Write the steps in window to viewport coordinate transformation.

## Cohen-Sutherland line clipping
Each endpoint gets a 4-bit region code (TBRL: top, bottom, right, left) relative to the window. If both codes are 0000, accept; if a bitwise AND is non-zero, reject; otherwise clip against one boundary - e.g. for the left boundary x = xmin, the intersection is y = y1 + (y2−y1)(xmin−x1)/(x2−x1) - and repeat.
Example: A(−5, 2), B(3, 9) with window (−3, 1) to (3, 6): A is left, B is top. Clip against the left edge: t = (−3+5)/(3+5) = 0.25, y = 2 + 0.25·7 = 3.75 → A'(−3, 3.75). Clip B against the top edge y = 6: t = (6−2)/(9−2) = 4/7, x = −5 + (4/7)·8 = −0.43 → B'(−0.43, 6). Both points are now inside.
**Past KTU question:** Explain the Cohen Sutherland line clipping algorithm with a suitable example.
**Past KTU question:** Show how intersection points are calculated with clipping window boundary in Cohen Sutherland line clipping algorithm.

## Sutherland-Hodgman polygon clipping
Clip the polygon successively against each window boundary. For each edge with endpoints S (inside/outside) and P: if both inside, output P; if S inside and P outside, output the intersection; if S outside and P inside, output the intersection then P; if both outside, output nothing. The resulting vertex list forms the clipped polygon.
**Past KTU question:** Explain the Sutherland-Hodgeman Polygon clipping algorithm with an example.

## Parallel vs perspective projection
Parallel projection projects along parallel lines: it preserves relative sizes and parallel lines, with no foreshortening, and is good for engineering drawings (orthographic, oblique). Perspective projection uses lines converging at a centre of projection: distant objects look smaller, giving realism, but lengths and angles are distorted.

**Past KTU question:** Distinguish between Parallel and Perspective Projections.
**Past KTU question:** Differentiate between parallel projection and perspective projection.

## Orthographic projection of a cube
A unit cube with one corner at the origin and edges along the axes projects onto the plane x = 0 as a unit square (the y-z face); onto y = 0 as another unit square (the x-z face). Each projection loses one coordinate: (x,y,z) → (0,y,z) and (x,y,z) → (x,0,z).
**Past KTU question:** Find the orthographic projection of a unit cube onto the planes x=0 and y=0.

## Visible-surface determination
The scan-line algorithm determines visibility per scan line: for each polygon it keeps edge intersections in a table, and as it sweeps across a scan line it decides which surface is visible by depth (z) comparison at each span, using coherence between adjacent spans. It needs polygon tables, an edge table and an active edge list.
**Past KTU question:** Explain scan line algorithm for detecting visible surfaces in an object.

## Quick self-check
1. What do the four bits in Cohen-Sutherland encode? - Which window boundary the point lies outside of (top, bottom, right, left).
2. In parallel projection, do parallel lines stay parallel? - Yes.
3. What is the active edge list used for in scan-line visibility? - Tracking edges intersecting the current scan line.

