# Engineering Mechanics (GBEST213) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers friction and the geometry properties used in statics: centroid, moment of inertia, polar moment of inertia, radius of gyration and mass moment of inertia. Expect numericals on blocks and ladders, and on composite areas built from rectangles, triangles and semicircles.

## Laws of friction
**Friction** is the tangential force that opposes relative motion (or its tendency) between contacting surfaces.
- The **limiting friction** is proportional to the normal reaction: F = μN, where μ is the coefficient of friction.
- Friction is independent of apparent contact area and, at the limit, of sliding speed; it depends on the nature of the surfaces.
- Static friction ≤ limiting value; kinetic friction is roughly constant once sliding begins.

## Analysis of blocks and ladders
Draw the FBD of every body, keep the normal reactions perpendicular to the contacting surfaces, and use friction at its limiting value at incipient motion.
- **Block on an inclined plane:** N = W cos θ, friction F = μN, and motion impends when W sin θ = μW cos θ, i.e. tan θ = μ.
- **Ladder against a wall:** reactions at wall (horizontal) and floor (normal + friction); take moments about the floor point to eliminate the floor reactions.
**Exam tip:** At impending motion, set friction exactly equal to μN; the direction opposes the motion that would occur.

## Centroid of composite areas
The **centroid** is the centroid of area, found by treating a composite section as a sum of simple parts.
- x̄ = ΣAi xi / ΣAi, ȳ = ΣAi yi / ΣAi, with hole areas taken as negative.
- Symmetry axes pass through the centroid; use them to reduce work.
- Keep a table of part, area, x and y to avoid arithmetic slips.
**Exam tip:** For a semicircle of radius r, the centroid lies at 4r/(3π) from the diameter.

## Moment of inertia and parallel/perpendicular axis theorems
**Second moment of area** (moment of inertia) measures how area is distributed about an axis.
- Rectangle about its base: I = bh³/3; about the centroidal axis: I = bh³/12.
- **Parallel axis theorem:** I = Icentroid + A d², where d is the distance between parallel axes.
- **Perpendicular axis theorem** (plane lamina): Iz = Ix + Iy.
- Circle about a diameter: πd⁴/64; about its centre: πd⁴/32.

## Polar moment of inertia and radius of gyration
The **polar moment of inertia** about an axis perpendicular to the plane is J = Ix + Iy = ∫r² dA; for a circular section, J = πd⁴/32. The **radius of gyration** k is the distance at which the whole area could be concentrated to give the same inertia: k = √(I/A). It is convenient for comparing slender and compact sections.

## Mass moment of inertia: ring and disc
For a uniform body, I = ∫r² dm.
- Thin ring of mass M and radius R about its central axis: I = MR².
- Solid disc of mass M and radius R about its central axis: I = MR²/2.
- Use the parallel axis theorem for an offset axis: I = Icm + Md².

## Quick self-check
1. Block on a plane moving when tan θ = μ: what is this condition? — Impending sliding, friction at its limit.
2. I of a rectangle b×h about a centroidal axis parallel to b? — bh³/12.
3. Radius of gyration in terms of I and A? — k = √(I/A).
