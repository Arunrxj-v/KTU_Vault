# Computer Graphics (CS401) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module extends graphics from two dimensions to three: how a 3D scene is transformed and projected onto a 2D display, and how hidden surfaces are removed so that only visible objects are drawn. Both object-space and image-space approaches to visibility are covered.

## The 3D viewing pipeline
A point passes through several coordinate systems:
1. **Model coordinates** (each object's own frame).
2. **World coordinates** (all objects placed in one scene).
3. **Viewing coordinates** (camera at the origin, looking along a chosen direction, with a view volume).
4. **Projection coordinates** (3D view volume mapped to a canonical volume).
5. **Normalised device coordinates**, then the **2D viewport** on the screen.

The viewing transformation is built from the camera position, the look-at point and the up vector. The view volume (a box for parallel projection, a frustum for perspective) defines what can be seen, and objects outside it are clipped in 3D before projection.

## Parallel and perspective projections
A projection maps 3D points onto a 2D projection plane.
- **Parallel projection:** projectors are parallel. In *orthographic* projection the direction is perpendicular to the plane, so lengths are preserved and it is useful for engineering drawings; *oblique* projection slants the direction to show more of the object (e.g. cavalier and cabinet).
- **Perspective projection:** projectors converge at the centre of projection, so distant objects appear smaller (foreshortening). Using the pinhole model with eye at origin and projection plane at distance $d$: $x_p = x \cdot d/z$, $y_p = y \cdot d/z$.
- In homogeneous coordinates the perspective divide is achieved by the $w$ component: dividing by $w$ produces foreshortening automatically.
- Vanishing points appear where parallel lines in the scene converge; they make perspective pictures look natural but distances and angles are not preserved.

**Exam tip:** A one-line comparison: parallel preserves size, perspective preserves the illusion of depth.

## Visible surface detection
Also called hidden-surface removal, it decides which surfaces are visible. Methods are **object-space** (compare objects geometrically) or **image-space** (decide per pixel).

### Back-face detection
For a closed polyhedron with outward normals, a face is back-facing if its normal $N$ points away from the viewer: $N \cdot V \le 0$, where $V$ is the view vector. It removes roughly half the faces cheaply but does not handle overlapping objects.

### Depth buffer (z-buffer) algorithm
1. Initialise all depth values to the far plane and the colour buffer to the background.
2. For each polygon, for each pixel it covers, compute depth $z$.
3. If $z$ is nearer than the stored depth, write the colour and the new depth.

It needs a depth buffer the size of the frame buffer and processes polygons in any order; it is simple and hardware-friendly but memory hungry.

### Scan-line algorithm
For each scan line, maintain an active edge table of polygon edges; compute spans per polygon with their depths, and fill only the span nearest to the viewer. It is efficient in memory (one scan line at a time) but needs sorting and careful handling of shared edges.

### A-buffer (area averaging buffer)
The A-buffer extends the depth buffer with an accumulation buffer and a linked list per pixel that stores all fragment contributions (colour, opacity, depth, coverage). It supports anti-aliasing and transparency at the cost of more memory and processing.

**Exam tip:** Compare z-buffer and A-buffer: both image-space per-pixel methods; A-buffer stores a list per pixel and handles transparency.

## Quick self-check
1. **What is the key difference between parallel and perspective projection?** Projectors are parallel in the first and converge in the second, so perspective shows foreshortening.
2. **When is a face back-facing?** When its outward normal has a non-positive dot product with the view direction.
3. **What extra structure does an A-buffer keep per pixel?** A linked list of fragments with colour, opacity and coverage, enabling anti-aliasing and transparency.
