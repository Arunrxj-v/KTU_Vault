# Structural Analysis - I (PCCET303) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the conjugate-beam method for determinate beam deformations and energy principles - Castigliano's first theorem, the principle of virtual work, Betti's theorem and Maxwell's reciprocal law - applied through the unit-load method.

## Conjugate beam method
The real beam is replaced by a conjugate beam whose loading is the M/EI diagram of the real beam.
- Conjugate support conditions: a real pin/roller becomes a hinge (zero moment), a real fixed end becomes a free end, and a real free end becomes a fixed end.
- The conjugate beam is in equilibrium under the M/EI load, so its shear force equals the slope of the real beam and its bending moment equals the deflection.
- Boundary conditions make the correspondence exact: zero slope/deflection in the real beam become zero shear/moment in the conjugate beam.

**Exam tip:** Get the conjugate supports right first - most errors come from the wrong end conditions, not from the M/EI diagram.

## Applications
- Cantilever with an end point load W: conjugate beam is a simply supported beam loaded by a triangular M/EI diagram; slope at free end WL²/(2EI), deflection WL³/(3EI).
- Simply supported beam with UDL w: conjugate beam is a simply supported beam carrying a parabolic M/EI load; maximum deflection 5wL⁴/(384EI).
- Beams of varying cross-section: split the M/EI diagram into segments with different EI and use the conjugate beam with the loading stepped accordingly.
- Concentrated loads: deflection under a load is the conjugate moment at that section.

## Energy principles and energy theorems
Strain energy U stored by a member: axial U = N²L/(2AE); bending U = ∫M²dx/(2EI); shear and torsion terms are analogous.
- Castigliano's theorem I: the partial derivative of strain energy with respect to a load gives the displacement in the direction of that load, Δ = ∂U/∂P (for linear elastic structures).
- Principle of virtual work: for a virtual displacement system, external virtual work equals internal virtual work: 1×Δ = ∫ (M m/EI) dx + ∫(N n/AE) dx.
- Betti's theorem: the work done by a set of loads P through the displacements caused by another set Q equals the work done by Q through the displacements caused by P - valid for linear elastic structures.
- Maxwell's law of reciprocal deflections: the deflection at A due to a unit load at B equals the deflection at B due to a unit load at A (a special case of Betti).

## Unit load method
The unit-load (virtual work) method is the most versatile hand method:
1. Apply the real loads and find M (and N).
2. Remove the loads, apply a unit load at the point and in the direction of the required displacement, and find the corresponding m (and n).
3. Integrate Δ = ∫M m dx/(EI) (+ ∫N n dx/(AE) for trusses).
- For trusses: Δ = Σ (N n L)/(AE), where N is the member force from real loads and n from the unit load.
- For frames and beams: integrate over each member; use tables of ∫Mm dx for common diagram shapes (e.g. Simpson's rule for combinations).
- Deflection can be found at any point in any direction, including rotations (unit moment).

**Exam tip:** Choose a unit load in the direction of the wanted deflection, and always sketch the m diagram alongside M - the integral is then just a product of areas and ordinates.

## Quick self-check
1. In the conjugate beam, what corresponds to real deflection? - The bending moment.
2. State Castigliano's first theorem. - Δ = ∂U/∂P.
3. Unit-load displacement for a truss? - Δ = Σ NnL/AE.
