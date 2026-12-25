# Computer Graphics And Image Processing (CST304) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module begins computer graphics from first principles: what graphics is used for, how displays work, and the fundamental raster algorithms that draw lines and circles pixel by pixel (DDA, Bresenham, midpoint circle).

## Basics of Computer Graphics and Applications
Computer graphics is the generation and manipulation of images by computer. Applications include:
- User interfaces and data visualisation
- CAD/CAM and engineering design
- Entertainment - games, animation, film
- Education and training simulations
- Medical imaging and scientific visualisation

Output devices range from monitors and printers to plotters; the core problem is representing continuous shapes on a discrete pixel grid.

## Video Display Devices
- **Refresh Cathode Ray Tube (CRT):** an electron gun fires a beam at a phosphor-coated screen; a deflection system directs it; the image must be refreshed many times per second (refresh rate) because phosphor glow fades. Fields are drawn as scan lines; interleaving draws alternate lines.
- **Random scan (vector) displays:** the beam traces only the lines making up the picture, one at a time, in arbitrary order. Crisp lines, no aliasing, but limited to wireframe drawings and requires a display file of line commands.
- **Raster scan displays:** the beam sweeps the entire screen row by row (like a TV), and each pixel's intensity is read from a frame buffer. Supports filled areas and images; the frame buffer size = x-resolution × y-resolution × bits per pixel.

**Exam tip:** Compare random scan and raster scan on line quality, filled regions, memory and cost.

## Line Drawing Algorithms
Line drawing from (x0, y0) to (x1, y1): ideal is y = mx + c, but we need integer pixel decisions.

**DDA (Digital Differential Analyser):**
- Δx = x1 − x0, Δy = y1 − y0; steps = max(|Δx|, |Δy|)
- x_inc = Δx/steps, y_inc = Δy/steps
- start at (x0, y0); each step: x += x_inc, y += y_inc, plot(round(x), round(y))
- Uses floating point and rounding - simple but slow, and the rounding is biased.

**Bresenham's line algorithm:**
- Uses only integer arithmetic with an error term.
- For |m| ≤ 1: decision parameter p0 = 2Δy − Δx; if p < 0 the next pixel is (x+1, y) and p += 2Δy; else (x+1, y+1) and p += 2(Δy − Δx).
- Generalised for all octants by swapping x/y and the sign of the increments.
- Faster and more accurate than DDA.

**Exam tip:** Work Bresenham by hand for (1,1) to (8,5) - show the table of p values and plotted pixels.

## Circle Drawing Algorithms
A circle x² + y² = r² is symmetric: compute one octant and reflect into all eight.

**Midpoint circle algorithm:**
- Decision parameter decides between pixel (x_k+1, y_k) and (x_k+1, y_k−1) using the midpoint's distance from the circle.
- Initial p0 = 1 − r; if p < 0: p += 2x + 3; else: y−−, p += 2(x − y) + 5; then x++.
- Only integer arithmetic.

**Bresenham's circle algorithm:**
- Equivalent idea with an error term tracking the difference between the true circle and the chosen pixel: start (0, r), decision d = 3 − 2r; if d < 0 choose (x+1, y) and d += 4x + 6; else choose (x+1, y−1) and d += 4(x − y) + 10.
- Both plot eight symmetric points per step.

**Ellipse extension:** the midpoint ellipse algorithm uses two regions (slope < 1 and slope > 1) with separate decision parameters.

## Quick self-check
1. **Why is Bresenham preferred over DDA?** - It uses only integer arithmetic (no floating point or rounding), so it is faster and more accurate.
2. **How does a raster display store an image?** - In a frame buffer as one bit pattern per pixel (x-resolution × y-resolution × bits-per-pixel bits).
3. **Why exploit symmetry in circle drawing?** - Computing one octant suffices - the other seven points are reflections, saving 7/8 of the work.
