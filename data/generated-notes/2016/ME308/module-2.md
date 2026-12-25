# COMPUTER AIDED DESIGN AND ANALYSIS (ME308) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers two-dimensional computer graphics: geometric transformations, homogeneous coordinates, projections, and the classic line, circle and curve drawing algorithms. These are the mathematical foundations of every CAD display.

## Transformations of points and lines
A point `P = (x, y)` is transformed to `P' = (x', y')` by a transformation matrix. In two dimensions:
- **Translation** by `(tx, ty)`: `x' = x + tx`, `y' = y + ty`
- **Rotation** by angle `theta` about the origin: `x' = x cos(theta) - y sin(theta)`, `y' = x sin(theta) + y cos(theta)`
- **Scaling** by `(sx, sy)`: `x' = sx*x`, `y' = sy*y`
- **Reflection** about the x-axis: `y' = -y`; about the y-axis: `x' = -x`; about the origin: both negated; about `y = x`: swap coordinates
- **Shearing**: `x' = x + shx*y`, `y' = shy*x + y`

A line transforms by applying the same operation to its endpoints and redrawing.

## Homogeneous coordinates and combined transformations
In homogeneous coordinates a 2D point is `(x, y, 1)`, so every transformation becomes a 3x3 matrix multiplication:
- Translation: `[1 0 tx; 0 1 ty; 0 0 1]`
- Rotation: `[cos -sin 0; sin cos 0; 0 0 1]`
- Scaling: `[sx 0 0; 0 sy 0; 0 0 1]`

Matrices compose: `P' = P * T1 * T2`. The order matters - the rightmost transformation is applied first. To rotate about an arbitrary point `(h, k)`: translate `(h, k)` to the origin, rotate, then translate back: `T(-h,-k) * R(theta) * T(h,k)`.
**Exam tip:** Work a small numerical example, e.g. rotate `(2,0)` by 90 degrees about `(1,1)` and check the result graphically.

## Orthographic and perspective projections
- **Orthographic (parallel) projection:** projectors are parallel, so size does not depend on distance. It includes multiview (front, top, side) views and axonometric views (isometric, dimetric, trimetric).
- **Perspective projection:** projectors converge at the centre of projection; distant objects appear smaller. It produces vanishing points - one, two or three depending on the orientation of the object.

Projection matrices map `(x, y, z)` onto a view plane; perspective requires division by a depth term in homogeneous coordinates.

## Line drawing algorithms - DDA
The **Digital Differential Analyser** uses the differential equation of a line:
1. Compute `dx`, `dy`, and take the number of steps as the larger magnitude, `steps = max(|dx|, |dy|)`.
2. Compute increments `x_inc = dx/steps`, `y_inc = dy/steps`.
3. Start at `(x0, y0)` and repeatedly add the increments, rounding each coordinate to the nearest pixel.

It is simple and uses floating-point arithmetic. For `|m| <= 1` increment x by 1 and y by `m`; for `|m| > 1` swap roles. Its drawbacks are round-off accumulation and dependence on the orientation.

## Line drawing algorithms - Bresenham
Bresenham's algorithm uses integer arithmetic and a decision parameter. For slope `0 < m < 1`:
```
p0 = 2*dy - dx
at each x:
  if p < 0: next = (x+1, y),      p += 2*dy
  else:     next = (x+1, y+1),  p += 2*dy - 2*dx
```
It never needs rounding and is the standard efficient raster line algorithm.
**Exam tip:** Trace both algorithms for a line from `(0,0)` to `(6,4)` - they usually agree but Bresenham avoids floating point.

## Circle and curve drawing algorithms
**Bresenham's circle algorithm** exploits eight-way symmetry: only the second octant is computed, then reflected into the other seven. With decision parameter `p0 = 1 - r`:
```
if p < 0: y unchanged, p += 2x + 3
else:      y -= 1,     p += 2(x - y) + 5
x += 1
```
Curve drawing algorithms generate points along a mathematical curve. Simple approaches evaluate the curve equation and join rounded points; better methods (forward differences, subdivision, de Casteljau for Bezier, de Boor for B-spline) produce smooth, evenly spaced output. Curve mathematics itself is treated in Module 3.

## Quick self-check
1. Why are homogeneous coordinates used? Answer: They let translation be expressed as matrix multiplication, so all transformations compose uniformly.
2. What is the main advantage of Bresenham's line algorithm over DDA? Answer: It uses integer arithmetic only, so it is faster and has no accumulated round-off.
3. How many symmetric points does the Bresenham circle algorithm generate per computed point? Answer: Eight, using symmetry across the axes and diagonals.
