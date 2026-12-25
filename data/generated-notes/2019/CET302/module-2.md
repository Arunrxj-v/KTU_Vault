# Structural Analysis-II (CET302) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Approximate methods give quick answers for tall frames, and plastic analysis recognises that ductile steel carries load after yield. This module covers the portal and cantilever methods, plastic hinges and shape factors, mechanism analysis, substitute frames and moment redistribution.

## Portal and cantilever methods (lateral loads)
Both estimate wind or earthquake moments in rigid frames.
- **Portal method:** hinges are assumed at mid-height of the columns and mid-span of the beams; each storey's shear is divided between columns in proportion to their tributary areas (an interior column takes twice an exterior one in equal bays); beam moments follow from joint equilibrium.
- **Cantilever method:** the frame is treated as a cantilever fixed at the base; the axial force in each column is proportional to its distance from the centroid times its area; column shears come from the storey shear, and moments follow from equilibrium.

The portal method suits low, wide frames with equal bays; the cantilever method suits tall, narrow frames.

## Plastic hinge and shape factor
A plastic hinge forms where the moment reaches the plastic moment Mp. The shape factor is

`S = Zp / Ze = Mp / My`

where Zp is the plastic section modulus and Ze the elastic one. For a rectangle S = 1.5, a diamond 2.0 and an I-section about 1.1-1.2. `Mp = fy × Zp` and `My = fy × Ze`.

## Plastic analysis: mechanism method
The collapse load is found by equating external work to internal work for a plausible collapse mechanism:

`W_ext = Σ P δ = Σ Mp θ`.

- Simply supported beam with a central point load: hinge at midspan gives `Pc = 4Mp/L`.
- Fixed-ended beam: three hinges form and `Pc = 8Mp/L`.

Procedure: identify possible mechanisms (beam, sway, combined), write the work equations, and take the smallest collapse load (upper-bound theorem). The lower-bound theorem says any statically admissible moment field not exceeding Mp is safe; the true collapse load satisfies both.

## Collapse mechanisms (equilibrium method)
Draw the free bending moment diagram, subtract the redundant moments (bounded by Mp) and require that no moment exceeds Mp. For simple frames, combine the mechanism diagrams, balance them with the redundant moments, and compute the load. Check that no moment exceeds Mp at the chosen hinges.

## Substitute frame method
For vertical loads on a multi-storey frame, each floor is analysed as a substitute frame: the beams of one floor plus the columns above and below, with the far ends of the beams fixed. Distribution factors use the beam stiffness and the column stiffness (`4EI/L` for an interior column, `3EI/L` if the far end is hinged). It gives design moments for continuous frames without solving the whole structure.

## Redistribution of moments
Ductile steel structures can redistribute moments from highly stressed sections to less stressed ones after the first plastic hinge. Elastic analysis gives one distribution; plastic analysis gives the collapse distribution. Codes allow limited redistribution (for example up to 30% for braced frames) provided equilibrium and ductility are satisfied. Redistribution improves economy and reflects real behaviour.

**Exam tip:** plastic analysis needs a ductile material, adequate lateral restraint and compact sections - otherwise elastic analysis governs.

## Quick self-check
1. What is the shape factor of a rectangular section? - 1.5.
2. Give the collapse load of a fixed-ended beam with a central point load. - 8Mp/L.
3. What does the substitute frame analyse? - One floor of a multi-storey frame for vertical loads.
