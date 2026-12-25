# MECHANICS OF MACHINERY (PBMET404) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module builds the vocabulary of mechanism analysis - links, pairs, chains and degrees of freedom - then applies it to inversions of the basic linkages and to special-purpose straight-line and steering mechanisms.

## Kinematics, dynamics, mechanisms and machines
Kinematics treats motion (displacement, velocity, acceleration) without the forces causing it; dynamics includes those forces, split into kinetics and statics.
- A mechanism transmits or transforms motion; a machine also does useful work with energy.
- Links may be rigid, flexible (belt, chain) or fluid in generalised theory.

**Exam tip:** Mechanism transforms motion, machine transforms energy.

## Planar and spatial mechanisms
In a planar mechanism all links move parallel to one plane, so a free link has 3 DOF; in a spatial mechanism it has 6 DOF.
- Planar uses turning and sliding pairs; spatial adds spherical, screw and helical pairs.
- Example: a four-bar is planar, a universal joint is spatial.

## Kinematic pairs, chains and diagrams
A pair constrains the relative motion of two links; a chain is links joined by pairs, and fixing one link makes it a mechanism.
- Lower pair: surface contact (revolute, prismatic, screw, spherical). Higher pair: point or line contact (cam-follower, gears).
- Kinematic diagram: the numbered skeleton of the chain, drawn before analysis.

## Degrees of freedom: Kutzbach and Grübler
Mobility M is the number of independent inputs needed to fix all links.
- Kutzbach, planar: M = 3(L - 1) - 2J1 - J2; spatial: M = 6(L - 1) - 5J1 - 4J2 - 3J3 - 2J4 - J5.
- Grübler's criterion (lower pairs): M = 3(L - 1) - 2J1. Four-bar: M = 9 - 8 = 1.

**Exam tip:** Subtract passive DOF (roller spin) before concluding.

## Grashof's criterion
For a four-bar with shortest s, longest l and others p, q: if s + l ≤ p + q, at least one link rotates fully.
- s + l < p + q, Class I: shortest adjacent to frame - crank-rocker; shortest fixed - double crank; shortest as coupler - double rocker.
- s + l > p + q, Class II: all rockers. Equality: change-point mechanism that may jam at dead centre.

## Kinematic inversion and the three chains
Inversion fixes a different link of the same chain in turn, giving different mechanisms with identical relative motion.
- Four-bar: beam engine (crank-rocker), locomotive coupling rod (double crank), Watt's indicator (double rocker).
- Slider-crank: frame fixed - engine; crank fixed - pendulum pump; connecting rod fixed - oscillating cylinder and crank-and-slotted-lever quick return; slider fixed - Whitworth quick return, rotary engine.
- Double-slider: elliptical trammels, Scotch yoke, Oldham's coupling.

**Exam tip:** Quick-return time ratio = forward-stroke angle / return-stroke angle.

## Exact straight-line mechanisms: Peaucellier and Hart
These trace a straight line using only turning pairs.
- Peaucellier: a rhombus of four equal links plus two longer links from a fixed pivot; the cell inverts a circle through the pivot into a straight line.
- Hart's: six-link contra-parallelogram, also exact and without long links.

## Approximate straight-line mechanism: Watt's
Watt's linkage is a four-bar whose coupler point moves almost straight over a short range (beam-engine guides, indicators); the error grows at the extremes.

## Steering gears: Davis and Ackermann
Correct steering means both front wheels turn about one instantaneous centre: cot φ - cot θ = c/b, with inner/outer angles θ, φ, king-pin spacing c and wheelbase b.
- Ackermann: turning pairs only, low friction, exact at one position.
- Davis: slotted lever with sliding pairs, more friction, closer over a range.

## Quick self-check
1. State Grübler's criterion. - M = 3(L - 1) - 2J1 for lower pairs.
2. What is kinematic inversion? - Fixing another link of the same chain to obtain a different mechanism.
3. Why is the Peaucellier linkage exact? - It inverts a circle through the fixed pivot into a straight line.
