# Structural Analysis-II (CE303) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers approximate analysis of frames under lateral and vertical loads (portal, cantilever and substitute-frame methods), plastic hinges and shape factors, plastic analysis by the mechanism and equilibrium methods, and redistribution of moments.

## Portal Method (Lateral Loads)
- Assumptions: points of contraflexure (inflection points) occur at the mid-height of each column and at the mid-span of each beam; horizontal shear divides between columns so that interior columns carry twice the shear of exterior columns (equal bays).
- Steps: find column shears per storey (total lateral load split by the 1:2:1 rule), get column end moments = shear × half height, then beam moments from joint equilibrium, beam shears from moment change, and column axial forces from beam shear.
- Suitable for low-rise frames with roughly equal bays.

## Cantilever Method (Lateral Loads)
- Assumptions: inflection points at mid-heights of columns and mid-spans of beams; the axial stress in columns varies linearly across the frame, proportional to distance from the centroid of the column group.
- The entire frame acts as a vertical cantilever: the overturning moment from lateral loads at a storey level is resisted by column axial forces: $N_i = \bar{M}\cdot x_i / \sum x_i^2$ (with areas proportional).
- Then beam shears follow from the axial-force differences at joints, and beam/column moments from joint equilibrium.
- Better for tall, slender frames where axial deformation matters.

## Substitute Frame Method (Vertical Loads)
- Approximation for multistorey frames under gravity loads: isolate a typical bay and the beams at two floors above and below, with far ends of the adjacent members fixed.
- Distribution factors and fixed-end moments are applied to the substitute frame (like a small MDM); the result approximates the moments in the real frame.
- Assumes far-end fixed conditions and ignores sway under symmetric vertical loads.

## Plastic Hinge and Shape Factor
- When the extreme fibre reaches yield, the section is fully elastic; further loading spreads yield until the section becomes fully plastic at the **plastic moment** $M_p = \sigma_y Z_p$.
- A **plastic hinge** is a fully yielded section that can rotate at constant moment, forming a local mechanism.
- **Shape factor:** $S = Z_p/Z_e$ (plastic modulus / elastic modulus): rectangle 1.5, circle 1.7, typical I-section ≈ 1.12-1.15, diamond 2.0.
- Plastic analysis assumes ideal elastic-perfectly-plastic steel and ignores instability and strain hardening.

## Plastic Analysis (Mechanism Method)
- Each possible **independent mechanism** (beam mechanism, panel/sway mechanism, joint mechanism) is combined; virtual work gives collapse:
$$\sum W \delta = \sum M_p \theta,$$
where external work of loads equals internal work of plastic hinges.
- For a beam fixed at both ends with a central load: external work $P\,(L/2)\theta$ equals internal work $M_p(\theta + 2\theta + \theta) = 4M_p\theta$, giving the collapse load $P_u = 8M_p/L$. For a simply supported beam: $P_u = 4M_p/L$.
- The true collapse load is the lowest of the mechanism loads (upper bound theorem).

## Collapse Mechanisms (Equilibrium Method)
- Draw the collapsed structure with its plastic hinges, assign $M_p$ at each hinge, and satisfy equilibrium of each part (free-body diagrams).
- For a propped cantilever under central point load: equilibrium of half gives $M_p + M_p/2 = PL/4$, hence $P_u = 6M_p/L$.
- The equilibrium solution gives a statically admissible moment diagram with $M \le M_p$ everywhere (lower bound theorem); when it matches a mechanism, it is the exact collapse load.

## Redistribution of Moments
- Elastic analysis gives peak moments at one section, but ductile plastic hinges rotate and shed moment to other sections, so the collapse load exceeds the first-yield load by the ratio of plastic to elastic capacity.
- Codes permit a limited redistribution (e.g. up to 30%) of elastic moments to exploit ductility; redistribution is bounded by the plastic rotation capacity.

**Exam tip:** Shape factor values, the upper-bound virtual-work formula and the lower-bound equilibrium check are high-yield; always verify your mechanism load with an equilibrium check.

## Quick self-check
1. What is the shape factor of a rectangular section? - 1.5.
2. State the upper bound theorem. - The collapse load is the smallest load from any assumed mechanism.
3. In the portal method, how does shear divide among three equal columns? - 1:2:1 (exterior:interior:exterior).

