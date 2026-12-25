# Computer Graphics (CS401) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module deals with mapping a scene onto the screen and removing the parts that fall outside the visible area. It first defines the window-to-viewport transformation and then presents line and polygon clipping algorithms.

## Window-to-viewport transformation
The *window* is the rectangle in world coordinates that we wish to show; the *viewport* is the rectangle on the screen where it is displayed. Mapping preserves relative position:
$$x_v = x_{vmin} + (x_w - x_{wmin})\frac{x_{vmax}-x_{vmin}}{x_{wmax}-x_{wmin}}$$
$$y_v = y_{vmin} + (y_w - y_{wmin})\frac{y_{vmax}-y_{vmin}}{y_{wmax}-y_{wmin}}$$
- If the aspect ratios of window and viewport differ the picture is stretched; equal ratios keep shapes undistorted.
- The transformation is a combination of scaling and translation, expressible as one matrix in homogeneous coordinates.

**Exam tip:** Write the mapping formula rather than only describing it.

## Cohen-Sutherland line clipping
Each endpoint gets a 4-bit outcode for **left, right, bottom, top** (1 if outside that boundary, else 0).
- If both outcodes are 0000, the line is trivially accepted.
- If the bitwise AND of the outcodes is nonzero, the line lies entirely outside one boundary and is trivially rejected.
- Otherwise the line is split at the boundary indicated by a set bit and the process repeats.

Intersection with a vertical boundary $x = x_{min}$: $y = y_1 + m(x_{min} - x_1)$, where $m = (y_2-y_1)/(x_2-x_1)$.

It is fast for many trivially accepted or rejected lines, but repeated splitting is inefficient for lines that cross many boundaries.

## Midpoint subdivision line clipping
This is a binary-search version of clipping. If a line cannot be trivially accepted or rejected, its midpoint is tested:
- If the midpoint is outside, the half containing it is discarded and the remaining half is examined.
- If it is inside, the two halves are examined separately.

It is simple and robust but slower than Cohen-Sutherland for typical cases; it is useful when intersection arithmetic is expensive.

## Sutherland-Hodgeman polygon clipping
The polygon is clipped against one window boundary at a time, and the output list of one stage becomes the input of the next (left, right, bottom, top).
For each edge from $S$ to $P$ compare inside/outside status:
1. $S$ inside, $P$ inside: output $P$.
2. $S$ inside, $P$ outside: output intersection.
3. $S$ outside, $P$ inside: output intersection, then $P$.
4. $S$ outside, $P$ outside: output nothing.

- It works for convex and concave polygons, but clipping a concave polygon can leave degenerate edges joining separate pieces.
- The result is a single vertex list, not necessarily a simple polygon.

## Weiler-Atherton polygon clipping
This is a general algorithm that handles concave polygons and can produce several separate output polygons.
- Intersections of subject and clip polygon edges are computed and inserted into both lists.
- Starting from an intersection point that enters the clip region, the algorithm follows the subject polygon until it meets the clip boundary, then switches to the clip polygon, alternating as needed.
- Direction (inside/outside) decides which list is followed next.
- It is more complex than Sutherland-Hodgeman but gives correct topology for cases like a polygon clipped into two pieces.

**Exam tip:** Use a table of the four Sutherland-Hodgeman cases; it is a common short-answer question.

## Quick self-check
1. **What does an outcode of 0000 mean?** The endpoint is inside all four window boundaries.
2. **When is a Cohen-Sutherland line trivially rejected?** When the bitwise AND of its two outcodes is nonzero.
3. **Why can Weiler-Atherton output more than one polygon?** It follows both subject and clip boundaries, so a concave subject can be split into disconnected pieces.
