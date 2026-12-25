# Computer Graphics (CS401) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module covers the mathematics of moving objects on the screen and the methods for filling closed shapes with colour. Transformations are expressed as matrices so that several operations can be composed, while fill algorithms decide which pixels lie inside a polygon or a connected region.

## 2D and 3D basic transformations
- **Translation:** moves a point by $(t_x, t_y)$: $x' = x + t_x$, $y' = y + t_y$.
- **Rotation** by angle $\theta$ about the origin: $x' = x\cos\theta - y\sin\theta$, $y' = x\sin\theta + y\cos\theta$.
- **Scaling** about the origin: $x' = s_x x$, $y' = s_y y$; a negative scale reflects, and $s_x = s_y$ is uniform scaling.
- **Reflection:** about the x-axis $(y' = -y)$, the y-axis $(x' = -x)$, the origin $(-x,-y)$, and the line $y = x$ (swap coordinates).
- **Shearing:** $x' = x + sh_x y$, $y' = y$ (or the analogous y-shear); it slants the object.

## Matrix representation and homogeneous coordinates
A 2D point is written $(x, y, 1)$ so that translation also becomes a matrix product:
$$T(t_x,t_y)=\begin{bmatrix}1&0&t_x\\0&1&t_y\\0&0&1\end{bmatrix},\quad
R(\theta)=\begin{bmatrix}\cos\theta&-\sin\theta&0\\ \sin\theta&\cos\theta&0\\0&0&1\end{bmatrix},\quad
S(s_x,s_y)=\begin{bmatrix}s_x&0&0\\0&s_y&0\\0&0&1\end{bmatrix}$$
- In homogeneous form $(x, y, w)$, an ordinary point is recovered as $(x/w, y/w)$.
- 3D points use $(x,y,z,1)$ and 4x4 matrices; rotation in 3D can be about the x, y or z axis.
- Transformations compose by matrix multiplication: $P' = M_n\cdots M_2 M_1 P$, so the rightmost matrix is applied first.

**Exam tip:** Matrix order matters: translate-then-rotate differs from rotate-then-translate.

## Scan-line polygon filling
The polygon is filled one horizontal scan line at a time.
1. For each scan line, find all intersections with the polygon edges.
2. Sort the intersection x-values.
3. Fill pixels between successive pairs (1st-2nd, 3rd-4th, ...) using the even-odd rule.
4. The nonzero winding rule fills according to edge direction instead.

Implementation uses an *edge table* (edges sorted by minimum y) and an *active edge list* that is updated as y increases. Horizontal edges are ignored, and vertices need care so that they are counted once. The method is efficient because adjacent scan lines share most intersections.

## Boundary fill and flood fill
- **Boundary fill:** given a seed pixel inside a region and a boundary colour, colour the pixel and recurse into its 4- or 8-neighbours as long as they do not have the boundary colour.
- **Flood fill:** given a seed and an interior colour, recolour all connected pixels that have the same old colour; it does not need a boundary.
- Recursion can overflow the stack on large regions; a stack or queue implementation avoids this.

```text
boundaryFill(x, y, fill, boundary):
    if getPixel(x,y) != boundary and getPixel(x,y) != fill:
        setPixel(x,y,fill)
        boundaryFill(x+1,y,...); boundaryFill(x-1,y,...)
        boundaryFill(x,y+1,...); boundaryFill(x,y-1,...)
```

**Exam tip:** Boundary fill stops at a colour; flood fill stops at a colour change.

## Quick self-check
1. **Why are homogeneous coordinates used?** They let translation and all other transformations be expressed as matrix products, so they can be composed.
2. **Which rule decides inside/outside in simple scan-line filling?** The even-odd parity rule, counting intersections to the left of the pixel.
3. **What is the difference between boundary fill and flood fill?** Boundary fill spreads until it meets a boundary colour; flood fill spreads over a connected area of the same original colour.
