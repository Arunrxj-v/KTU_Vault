# Structural Analysis - I (PCCET303) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces indeterminate structures and the force method: static indeterminacy, Castigliano's second theorem, the minimum strain-energy method, consistent deformations for beams, frames and trusses, and secondary effects - pre-strain, lack of fit, temperature and support settlement.

## Indeterminate structures and the force method
A structure is statically indeterminate when the equilibrium equations are insufficient to find all reactions or member forces: degree of indeterminacy = (unknown reactions + internal forces) − (available equilibrium equations).
- Plane frame: Ds = 3m + r − 3j (external + internal) - or count redundants directly.
- Force method: choose redundants, release them to get a determinate primary structure, express displacements in terms of the redundants, and solve compatibility equations.
- Kinematic indeterminacy counts unknown joint displacements and is the basis of the displacement method, a useful contrast.

## Castigliano's second theorem and minimum strain energy
- Castigliano's theorem II: the partial derivative of the strain energy with respect to a redundant force gives the displacement in the direction of that force; setting it equal to the known support displacement (often zero) gives the compatibility condition, ∂U/∂R = 0.
- Minimum strain energy method: the true redundant values minimise the total strain energy, so ∂U/∂R = 0 for each redundant - the same condition, from an energy viewpoint.

## Method of consistent deformations
1. Determine the degree of indeterminacy and pick redundants.
2. Remove redundants to obtain the determinate primary structure.
3. Compute displacements due to external loads (Δ_L) and due to unit redundants (flexibility coefficients f_ij) - typically by the unit-load method.
4. Apply compatibility: Δ_L + Σ f_ij R_j = known displacement.
5. Solve for redundants and find the final forces by superposition.
- Simple problems use one redundant; two-redundant problems are illustrations of the same procedure.
- Applies to beams, frames and trusses (trusses use Σ NnL/AE).

**Exam tip:** State the compatibility equation explicitly before substituting numbers - it carries most of the marks.

## Effect of pre-strain and lack of fit
- A member made too long or too short, or a pre-strained member, induces stresses in an indeterminate structure even without external load.
- Treat the misfit as an imposed displacement in the compatibility equation, with the redundant representing the restraint.
- A determinate structure accommodates a misfit without stress; an indeterminate one does not.

## Temperature changes and support settlement
- Temperature change ΔT produces free expansion α ΔT L; when restrained, the incompatibility generates internal forces. In the force method, the free displacement is added to the compatibility equation, with the member stiffness (AE/L) or flexural terms.
- Support settlement: a known displacement at a support is imposed in the compatibility equation; it induces forces in an indeterminate structure but none in a determinate one (rigid-body movement).
- These secondary effects are usually treated as illustration-level problems.

## Quick self-check
1. Degree of indeterminacy of a fixed beam? - 3 (three redundant reactions).
2. What is the compatibility equation for one redundant? - Δ_L + f R = 0 (for zero support displacement).
3. Why does temperature cause stresses only in indeterminate structures? - Because free expansion is restrained; determinate structures expand freely.
