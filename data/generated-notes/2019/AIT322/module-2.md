# Concepts In Computer Graphics And Image Processing (AIT322) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers 2D geometric transformations, homogeneous coordinates, and area-filling algorithms for polygons and regions.

## Homogeneous coordinates
A 2D point (x, y) is represented as (x, y, 1); transformations become 3×3 matrices, so translation can be expressed as matrix multiplication instead of addition. This lets translation, rotation, scaling, shearing and reflection be composed by simple matrix products, and for 3D it generalises to 4×4 matrices. Significance: a single uniform pipeline handles all transformations, including perspective projection.
**Past KTU question:** Discuss on Homogeneous coordinate system and specify one significance.
**Past KTU question:** What do you mean by homogeneous coordinate system? What is its significance?

## Basic 2D transformations
Translation: x' = x + tx, y' = y + ty. Rotation about the origin by θ: x' = x cosθ − y sinθ, y' = x sinθ + y cosθ. Scaling: x' = x·sx, y' = y·sy (about a fixed point: translate, scale, translate back). Shearing: x' = x + shx·y, y' = shy·x + y. Reflection: about x-axis (y → −y), y-axis (x → −x), origin (−x, −y) or line y = x (swap).
**Past KTU question:** Compare Scaling and Shearing operations in 2D Transformations.

## Worked example on A(3,5) and B(6,9)
- Translate by (2, 3): A'(5, 8), B'(8, 12).
- Rotate 45° CCW: A' = ((3−5)·0.707, (3+5)·0.707) = (−1.41, 5.66); B' = ((6−9)·0.707, (6+9)·0.707) = (−2.12, 10.61).
- Reflect about y = x: A'(5, 3), B'(9, 6).
- Reflect about the origin: A'(−3, −5), B'(−6, −9).
- Scale about vertex A by (2, 3): A stays (3, 5); B' = (3 + 2·3, 5 + 3·4) = (9, 17).
**Past KTU question:** Perform the following transformations on a line with endpoints A(3, 5) and B(6, 9) ... translate, rotate, reflect, scale.

## Two reflections equal a rotation
Reflecting (x, y) about the x-axis gives (x, −y); reflecting the result about the y-axis gives (−x, −y). But (−x, −y) is exactly a rotation by 180° about the origin: x' = x cos180 − y sin180 = −x, y' = x sin180 + y cos180 = −y. Hence two successive reflections about the two coordinate axes are equivalent to one rotation by 180°.
**Past KTU question:** Show that two successive reflections about either of the coordinate axes is equivalent to a single rotation about the coordinate origin.

## Boundary fill vs flood fill
Boundary fill fills while the boundary colour is not hit, starting inside a region with a known boundary colour. Flood fill fills connected pixels of the same interior colour, regardless of a boundary. Flood fill is better when the region colour varies but the interior is uniform; boundary fill is better when the boundary is clearly defined.

```text
BoundaryFill4(x, y, fill, boundary):
  if getPixel(x,y) != boundary and getPixel(x,y) != fill:
      setPixel(x,y, fill)
      BoundaryFill4(x+1,y); BoundaryFill4(x-1,y)
      BoundaryFill4(x,y+1); BoundaryFill4(x,y-1)
```
**Past KTU question:** Compare the procedures of Flood Fill and Boundary Fill Algorithm.
**Past KTU question:** Write down 4-neighbour Boundary Filling algorithm.

## Scan-line polygon filling
For each scan line, find all intersections with polygon edges, sort them, and fill between pairs (odd-even rule). The active edge table (AET) holds edges crossing the current scan line, sorted by x; the edge table (ET) stores edges by their minimum y. The AET is updated incrementally from scan line to scan line, avoiding recomputation.
**Past KTU question:** Explain the Scan line polygon filling algorithm and the data structures used.

## Quick self-check
1. Why are homogeneous coordinates used? - They turn translation into matrix multiplication so all transforms compose uniformly.
2. What does scaling about a fixed point require? - Translate the point to the origin, scale, then translate back.
3. Which data structure holds edges crossing the current scan line? - The active edge table (AET).
