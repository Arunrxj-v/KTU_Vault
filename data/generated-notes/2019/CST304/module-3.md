# Computer Graphics And Image Processing (CST304) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module moves from drawing primitives to the viewing pipeline: mapping a window onto a viewport, clipping lines and polygons to the window, projecting three-dimensional scenes onto a plane (parallel and perspective), and deciding which surfaces are visible in the final image with the depth-buffer and scan-line algorithms.

## Window-to-Viewport Transformation
The **window** (world-coordinate rectangle) is mapped onto the **viewport** (screen-coordinate rectangle):

$$x_v = x_{v_{\min}} + (x_w - x_{w_{\min}})\,\frac{v_{w}}{w_{w}},\qquad y_v = y_{v_{\min}} + (y_w - y_{w_{\min}})\,\frac{v_{h}}{w_{h}}$$

where $v_w, v_h$ are viewport dimensions and $w_w, w_h$ window dimensions. If the aspect ratios differ, the picture is stretched - a common visible artifact.

## Cohen-Sutherland Line Clipping
Each endpoint gets a 4-bit **region code**: inside (0000), left, right, bottom, top. Then repeat:
1. If both codes are 0000, accept the line.
2. If both share a 1 bit in the same position, reject.
3. Otherwise pick outside endpoint, intersect the line with the corresponding window boundary, replace the endpoint, and repeat.

- Uses parametric line: $x = x_1 + u(x_2-x_1)$, $y = y_1 + u(y_2-y_1)$.
- Efficient rejection of wholly outside lines is its main advantage.

**Exam tip:** trace the region codes on a line crossing one corner - the classic exam question.

## Sutherland-Hodgeman Polygon Clipping
Clip the polygon against each window boundary in turn (left, right, bottom, top). For each edge pair (current vertex S, next vertex P) output:
- both inside → output P
- S inside, P outside → output intersection
- S outside, P inside → output intersection and P
- both outside → output nothing

The output vertex list of one boundary becomes the input to the next. **Limitation:** concave polygons can produce spurious connecting edges.

## Three-Dimensional Viewing Pipeline
1. Modelling coordinates
2. World coordinates
3. Viewing (eye) coordinates
4. Clipping
5. Projection to 2D
6. Window-to-viewport mapping
7. Rasterization

## Projections
- **Parallel (orthographic/oblique):** projectors are parallel; objects keep relative size. Good for engineering drawings.
- **Perspective:** projectors converge at the centre of projection; distant objects appear smaller. In the canonical case $x_p = x \cdot d/z$, $y_p = y \cdot d/z$ - a foreshortening divide by depth.

**Exam tip:** perspective projection preserves straight lines but not parallel lines or angles.

## Visible Surface Detection
- **Depth buffer (z-buffer):** for every pixel keep the nearest z. Initialize depth to infinity; for each polygon, compute its z at each covered pixel and overwrite colour when the new z is smaller. Simple, order-independent, needs extra memory.
- **Scan-line algorithm:** for each scan line, find spans of active polygons, sort them by depth, and fill the nearest span. Works on polygon tables and avoids a full-screen depth buffer but is more complex.

## Quick self-check
1. **What is the region code of a point left of and above the window?** Left and top bits set (e.g. 1001 depending on bit convention).
2. **Why does Sutherland-Hodgeman fail on concave polygons?** Each boundary clip can create disconnected output joined by extra edges.
3. **What does the depth buffer store?** The nearest z value seen so far per pixel (with its colour).
