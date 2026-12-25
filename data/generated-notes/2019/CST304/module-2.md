# Computer Graphics And Image Processing (CST304) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers filled area primitives (scan-line polygon fill, boundary fill, flood fill) and the mathematics of two-dimensional transformations - translation, rotation, scaling, reflection and shearing - expressed as matrices in homogeneous coordinates. It ends with the basic three-dimensional transformations that reuse the same matrix machinery with a third coordinate.

## Filled Area Primitives
A filled area primitive colours every interior pixel of a polygon or region rather than only its outline.

**Scan-line polygon fill** works row by row:
1. For each scan line, find all intersections with the polygon edges.
2. Sort the intersection x-coordinates in pairs.
3. Fill between each pair (odd-even parity rule).

**Avoiding shared vertices:** count a vertex twice only if the two edges lie on opposite sides of the scan line; otherwise count it once (or zero). Horizontal edges are ignored. The odd-even rule can be replaced by the non-zero winding number rule for self-overlapping polygons.

- **Boundary fill** starts from an interior seed and colours neighbours until it hits a boundary colour. It needs a boundary colour to test against, and is naturally recursive.
- **Flood fill** starts from a seed and spreads across all pixels of the same old colour, replacing them with the new colour. It does not depend on a boundary outline.
- Both can be implemented with a stack to avoid recursion-depth problems.

**Exam tip:** be ready to trace a scan-line fill on a small polygon and list the active edge table.

## Two-Dimensional Transformations
A point $(x, y)$ is transformed to $(x', y')$ by matrix multiplication.

- **Translation** by $(t_x, t_y)$: $x' = x + t_x$, $y' = y + t_y$.
- **Rotation** by $\theta$ about the origin: $x' = x\cos\theta - y\sin\theta$, $y' = x\sin\theta + y\cos\theta$.
- **Scaling** by $(s_x, s_y)$: $x' = s_x x$, $y' = s_y y$. About a fixed point $(x_f, y_f)$: translate to origin, scale, translate back.
- **Reflection** about the x-axis: $(x, -y)$; about the y-axis: $(-x, y)$; about the origin: $(-x, -y)$.
- **Shearing**: $x' = x + sh_x y$, $y' = y$ (x-shear), and symmetrically for y-shear.

## Homogeneous Coordinates and Composite Transformations
A 2D point is written as $(x, y, 1)$, so translation also becomes a matrix product:

$$T(t_x,t_y)=\begin{bmatrix}1&0&t_x\\0&1&t_y\\0&0&1\end{bmatrix}$$

Every affine transformation is then a 3×3 matrix. **Composition** is matrix multiplication: applying $T_1$ then $T_2$ gives $T_2 T_1 p$ (right-to-left order matters). For example, rotation about an arbitrary point is $T(-x_f,-y_f)\,R(\theta)\,T(x_f,y_f)$.

**Exam tip:** always multiply matrices in the order the operations are applied - a common exam trap.

## Basic 3D Transformations
Points become $(x, y, z, 1)$ and transformations are 4×4 matrices: 3D translation, rotation about the x, y or z axis, scaling, and reflection about planes. Rotation about an arbitrary axis is composed from translations and axis rotations, exactly like the 2D fixed-point case.

## Quick self-check
1. **What is the main difference between boundary fill and flood fill?** Boundary fill tests against a boundary colour; flood fill spreads over pixels matching the seed's original colour.
2. **Why are homogeneous coordinates used?** They make translation expressible as matrix multiplication, so all transformations compose uniformly.
3. **What is the matrix for rotation about a point $(x_f, y_f)$?** $T(-x_f,-y_f)\cdot R(\theta)\cdot T(x_f,y_f)$.
