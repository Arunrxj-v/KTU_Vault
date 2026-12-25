# Structural Analysis-I (CE202) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers statically determinate plane structures: trusses by the method of joints and sections, cables and suspension bridges, cables with supports at different levels, three-hinged stiffening girders, the pressure of wind on towers with their supporting forces, and the length of cables under concentrated and uniformly distributed loads.

## Method of Joints & Sections (Trusses)
- A **perfect truss** has $m = 2j - 3$ members for $j$ joints; a simple truss is built from a triangle.
- **Method of joints:** apply $\sum F_x = 0$, $\sum F_y = 0$ at each joint. Assume all member forces as tension (pulling away from the joint); a negative result means compression. Begin at a joint with at most two unknowns.
- **Zero-force members:** if two non-collinear members meet at an unloaded joint, both are zero; if three members meet with two collinear and no load, the third is zero.
- **Method of sections:** cut the truss through at most three unknown members, consider either part, and use $\sum M = 0$ about the intersection of two cut members to get the third directly. Use it for checking a specific member force without solving the whole truss.
- **Support reactions** are found first from the whole truss equilibrium.

## Cables & Suspension Bridges (Tension)
- A cable carries only **tension** along its tangent; its shape is the **funicular curve** for the applied loads.
- For a suspension bridge, the cable hangs from towers and supports the stiffening girder through hangers: the cable carries load in tension while the girder distributes it.
- At any point: $T = \sqrt{H^2 + V^2}$, with horizontal component $H$ constant along the cable (no horizontal load) and $\tan\theta = V/H$.
- For a UDL $w$ over span $l$ with central sag $h$ (parabolic cable): $H = wl^2/(8h)$, $T_{max} = \sqrt{H^2 + (wl/2)^2}$ at the supports.

## Cables with Supports at Different Levels
- When the two supports are at different elevations, the lowest point is not at midspan; measure sag from the chord joining the supports.
- For UDL, the cable is still parabolic, $H = wl^2/(8h)$ where $h$ is the sag measured at midspan from the chord.
- The two support tensions differ since the vertical reactions differ: $V_A = wl/2 - H(d/l)$, $V_B = wl/2 + H(d/l)$, where $d$ is the difference in support levels.
- Length is measured along the curve from support to support.

## Three Hinged Stiffening Girders
- A suspension bridge stiffened by a three-hinged girder is statically determinate: the hinge makes four reaction components minus one condition, solved by $H = M_c/h$, where $M_c$ is the simple-beam bending moment at the centre and $h$ the cable sag at the centre.
- Bending moment at any section: $M = M_0 - H\,y$, where $M_0$ is the BM as a simple beam and $y$ the cable ordinate.
- Shear: $V = V_0 - H\tan\theta$ (the cable slope term).

## Pressure on Towers & Supporting Forces
- A tower of height $h$ subject to wind pressure $p$: the resultant horizontal force is $P = p \times$ exposed area, acting at the centroid of the area (often $h/2$ for uniform pressure).
- Supporting forces at the base: vertical reaction equal to the weight, horizontal reaction $H = P$, and holding moment $M = P\bar{z}$ (about the base), plus any overturning effect of the foundation.
- If stays are provided, their tension components share the horizontal load, reducing the base moment.

## Length of Cables (Concentrated & UDL)
- General: $L = \int \sqrt{1 + (dy/dx)^2}\,dx$.
- **Concentrated loads:** each segment is straight, so $L = \sum \sqrt{x_i^2 + y_i^2}$ between successive load points.
- **UDL (parabola):** $L \approx l\left[1 + \frac{8}{3}\left(\frac{h}{l}\right)^2\right]$ for small sag; more exactly $L = \frac{l}{2}\sqrt{1 + 4a^2} + \frac{1}{2a}\sinh^{-1}(2a)$ with $a = 4h/l$.

**Exam tip:** Trusses, three-hinged stiffening girders and the cable sag formula $H = wl^2/8h$ are high-yield; always state "tension positive" and draw the reactions before starting.

## Quick self-check
1. What is the condition for a statically determinate plane truss? - $m = 2j - 3$.
2. Write the horizontal thrust of a parabolic cable under UDL. - $H = wl^2/(8h)$.
3. For a three-hinged stiffening girder, how is $H$ found? - From zero bending moment at the centre hinge: $H = M_c/h$.
