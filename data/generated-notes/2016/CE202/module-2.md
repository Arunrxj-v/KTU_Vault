# Structural Analysis-I (CE202) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers geometric methods of deflection analysis: the moment-area method based on Mohr's theorems, the conjugate beam method, deflection of beams with varying cross-sections, and standard deflections under uniformly distributed and point loads.

## Moment Area Method (Mohr's Theorems)
- The method uses the $M/EI$ diagram of the beam.
- **First theorem:** the change in slope between two sections A and B equals the area of the $M/EI$ diagram between them: $\theta_B - \theta_A = \int_A^B (M/EI)\,dx$.
- **Second theorem:** the tangential deviation of B from the tangent drawn at A equals the moment of the $M/EI$ area between A and B taken about B: $t_{B/A} = \int_A^B (M/EI)\,x_B\,dx$.
- Choose the point of zero slope (support of a simply supported beam under symmetric load, or fixed end of a cantilever) as the tangent origin; the deflection then follows from geometry: $\delta = t - \theta x$.
- The $M/EI$ diagram may be split into simple shapes (rectangle, triangle, parabola) and evaluated by area × centroid.

## Conjugate Beam Method
- The **conjugate beam** is an imaginary beam with the same length as the real beam but with the $M/EI$ diagram applied as its load.
- It gives both slope and deflection directly: **shear** in the conjugate beam equals the **slope** of the real beam, and **bending moment** in the conjugate beam equals the **deflection** of the real beam.
- Support transformation (real → conjugate): simple end support → simple support; fixed end → free end; free end → fixed end; internal hinge → internal support; internal support → internal hinge.
- Real vs conjugate: the real beam is analysed for $M$ under external loads, while the conjugate beam is loaded by $M/EI$ and analysed for $V$ and $M$ to give slope and deflection. The method handles stepped beams conveniently if each segment's $M/EI$ is applied.

## Deflection of Beams with Varying Cross-section
- For a non-prismatic member, $EI$ varies with $x$, so the $M/EI$ diagram is not proportional to the bending moment diagram; divide $M$ by the local $EI$ at each section before integrating.
- For stepped beams, integrate segment by segment, matching slope and deflection continuity at each step.
- Useful for tapered cantilevers, crankshafts and machine members; the energy methods of Module 3 provide an alternative check.

## Deflection under UDL and Point Loads
Standard particular cases (prismatic, constant $EI$):
- **Cantilever, point load $P$ at free end:** $\delta = PL^3/(3EI)$, $\theta = PL^2/(2EI)$.
- **Cantilever, UDL $w$:** $\delta = wL^4/(8EI)$, $\theta = wL^3/(6EI)$.
- **Simply supported, central point load:** $\delta_{mid} = PL^3/(48EI)$, end slope $PL^2/(16EI)$.
- **Simply supported, UDL:** $\delta_{mid} = 5wL^4/(384EI)$, end slope $wL^3/(24EI)$.
These results are obtained directly from the moment-area method and are worth memorising as benchmarks.

## Prismatic Beam Deformation Response
- When $EI$ is constant, it factors out of both moment-area integrals: $\theta_B - \theta_A = \text{area}(M)/EI$ and $t_{B/A} = \text{moment of area}(M)/EI$.
- Deflection is proportional to load and to $L^3$ (point load) or $L^4$ (UDL), and inversely proportional to $EI$ - doubling the depth reduces deflection eightfold for a rectangular section.
- Elastic curve shapes: slope is zero where the tangent is horizontal (maximum deflection for symmetric cases), and curvature follows the sign of $M$.

**Exam tip:** Sketch the $M/EI$ diagram neatly, mark its area and centroid, and always state which tangent you are measuring from - moment-area problems are marked mostly for the correct geometry.

## Quick self-check
1. State the two moment-area theorems. - Change of slope = area of $M/EI$; tangential deviation = moment of $M/EI$ area about the point.
2. In the conjugate beam, what does bending moment represent? - Deflection of the real beam.
3. Central deflection of a simply supported beam under UDL? - $5wL^4/(384EI)$.
