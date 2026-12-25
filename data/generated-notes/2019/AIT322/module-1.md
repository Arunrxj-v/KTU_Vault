# Concepts In Computer Graphics And Image Processing (AIT322) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module introduces computer graphics output devices and the basic rasterisation algorithms: line drawing (DDA and Bresenham), circle drawing (midpoint), and the display technologies behind them.

## Applications of computer graphics
Computer graphics is used in CAD/CAM, scientific and medical visualisation, games and animation, film VFX, simulation and training, GUIs, GIS and data visualisation.
**Past KTU question:** List out the applications of Computer Graphics.

## Raster scan vs random scan displays
Raster scan draws the screen line by line in a fixed pattern from a frame buffer, refreshing every pixel; it is cheap, supports filled areas and colour, but has stair-step aliasing. Random scan (vector) directs the electron beam along the lines to be drawn directly; it gives smooth lines and no aliasing on vectors but is expensive, limited to line drawings and flickers with many lines.
**Past KTU question:** Differentiate Raster scan display with Random scan display.

## Refresh CRT monitor
A CRT contains an electron gun, deflection coils, a phosphor-coated screen and a refresh buffer. The gun emits an electron beam, the deflection system positions it, and the phosphor glows when hit; because the glow fades, the image must be redrawn (refreshed) at 50-60 Hz or more. Colour uses three guns and RGB phosphors.
**Past KTU question:** Describe the working principle of a Refresh CRT monitor with suitable diagrams.

## DDA line drawing
The Digital Differential Analyser steps along the longer axis, incrementing x and y by dx and dy each step and rounding to integers:
```
dx = x2-x1; dy = y2-y1; steps = max(|dx|,|dy|)
x_inc = dx/steps; y_inc = dy/steps; x=x1; y=y1
repeat steps+1 times: plot(round(x), round(y)); x+=x_inc; y+=y_inc
```
Example from (2,8) to (12,18): steps = 10, increments 1 and 1, points (2,8), (3,9), ..., (12,18). It is simple and uses real arithmetic but accumulates rounding error and needs floating-point operations.
**Past KTU question:** Apply the DDA line drawing algorithm to rasterize a line with endpoints (2,8) and (12,18).

## Bresenham line drawing
Bresenham uses only integer arithmetic. With dx = |x2−x1|, dy = |y2−y1| and the decision parameter p0 = 2dy − dx, at each x: plot the point; if p < 0 the next y is unchanged and p += 2dy, else y increments and p += 2(dy − dx).

Example (9,18) → (14,22): dx = 5, dy = 4, p0 = 3. Points: (9,18); p ≥ 0 → (10,19), p = 1; → (11,20), p = −1; p < 0 → (12,20), p = 7; → (13,21), p = 5; → (14,22).
**Past KTU question:** Calculate the points between (9,18) and (14,22) using Bresenham's line drawing algorithm.
**Past KTU question:** Compare DDA and Bresenham's line drawing algorithm.

## Midpoint circle algorithm
Starting at (0, r) with decision parameter p0 = 1 − r, plot eight symmetric points. If p < 0, choose the next point (x+1, y) with p += 2x + 3; else choose (x+1, y−1) with p += 2(x − y) + 5. Example for r = 20, centre (50, 30): start at (0, 20) → plot (50, 50); p0 = −19 < 0 → (1, 20), p = −14 ... continuing and plotting all octants gives the circle.
**Past KTU question:** Use the Mid-Point circle drawing algorithm to plot a circle whose radius is 20 units and centre at (50, 30).

## Quick self-check
1. Which algorithm uses only integer arithmetic? - Bresenham.
2. Why must a CRT be refreshed? - The phosphor glow decays quickly.
3. How many symmetric points does the midpoint circle algorithm plot per step? - Eight.
