# Computer Graphics (CS401) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module introduces what computer graphics is, the display technologies that present images, and the elementary raster algorithms that draw lines and circles. These algorithms are the building blocks on which transformations, clipping and 3D rendering are later built.

## Computer graphics and its applications
Computer graphics is the creation, storage, manipulation and display of pictures with the help of a computer. It works in two directions: *image synthesis*, where a picture is produced from a scene model, and *image analysis*, where a model is recovered from a picture.
- Applications include CAD/CAM, entertainment and animation, scientific visualisation, medical imaging, geographic information systems, graphical user interfaces, simulation and training.
- A graphics system combines input devices, a processor, memory and one or more display devices.

**Exam tip:** Be ready to give one line each on synthesis versus analysis, with an example.

## Video display devices
- **LED/LCD:** a liquid-crystal panel modulates a backlight; thin, low power and dominant in monitors.
- **OLED:** each pixel emits its own light, so no backlight is needed; excellent contrast and flexible panels.
- **PDP (plasma):** gas cells are excited electrically and strike phosphors; historically used for large screens.
- **FED (field emission display):** tiny electron emitters per pixel strike a phosphor screen, giving CRT-like colour in a flat panel.
- **Reflective displays** (for example e-ink) reflect ambient light instead of emitting it, so they are readable in sunlight and hold an image with almost no power.

## Random scan and raster scan
- **Random (vector) scan:** the beam draws only the line segments that make up the picture, one at a time. Lines are smooth, but filled regions and realistic images are hard.
- **Raster scan:** the screen is a grid of pixels and the beam sweeps row by row. It supports filled areas and colour, but diagonal lines show *aliasing* (staircase or jagged edges).
- A **frame buffer** stores the colour or intensity of every pixel; the **refresh rate** is the number of times per second the picture is redrawn.

## Line drawing algorithms
**Bresenham's line algorithm** is an integer, incremental method that picks the pixel closest to the ideal line. For slope $0 \le m \le 1$:
1. $dx = x_2 - x_1$, $dy = y_2 - y_1$, $p_0 = 2dy - dx$.
2. Plot $(x,y)$. If $p < 0$, next pixel is $(x+1, y)$ and $p \mathrel{+}= 2dy$; otherwise next is $(x+1, y+1)$ and $p \mathrel{+}= 2(dy - dx)$.
3. Repeat $dx$ times.

Example for the line (0,0) to (5,2): pixels are (0,0), (1,0), (2,1), (3,1), (4,2), (5,2).

**Liang-Barsky algorithm** is a parametric line-clipping method. For a point $P = P_1 + t(P_2 - P_1)$, $0 \le t \le 1$, it tests $p_k t \le q_k$ for the four window edges and keeps the range $t_{entry} \le t \le t_{exit}$.

**Exam tip:** State clearly that Bresenham uses only integer arithmetic; that is why hardware uses it.

## Circle drawing algorithms
The circle equation $x^2 + y^2 = r^2$ is not used directly because of square roots. Instead the 8-way symmetry of a circle is exploited: one octant is computed and reflected.
- **Midpoint circle algorithm:** start at $(0,r)$ with decision parameter $p_0 = 1 - r$. If $p < 0$, choose $(x+1, y)$ and update $p \mathrel{+}= 2x + 3$; else choose $(x+1, y-1)$ and update $p \mathrel{+}= 2(x - y) + 5$.
- **Bresenham's circle algorithm** uses a similar error term $d = 3 - 2r$; depending on its sign it updates $d$ with $4x + 6$ or $4(x-y) + 10$ and decreases $y$.
- Both are integer-only and plot up to eight symmetric points.

## Quick self-check
1. **Why is Bresenham's line algorithm preferred in hardware?** It needs only integer addition and comparison, with no floating-point division.
2. **Differentiate random scan and raster scan.** Random scan draws only line segments; raster scan fills a pixel grid row by row and supports shaded areas.
3. **How many points does a circle algorithm plot per step?** Up to eight, by 8-way symmetry about the axes and diagonals.
