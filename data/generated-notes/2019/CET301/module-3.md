# Structural Analysis-I (CET301) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Energy methods turn a deflection problem into an integral of force times displacement. This module covers the unit-load method, Castigliano's theorems, consistent deformations, virtual work, the force method and minimum strain energy.

## Principle of virtual work
For a structure in equilibrium under real loads, the external work of a virtual force equals the internal virtual strain energy:

`1 × δ = Σ ∫ (M m / EI) dx + Σ ∫ (N n / EA) dx + Σ ∫ (V v / GA) dx`

where δ is the real displacement at the point in the direction of the virtual unit load, M, N, V are the real internal forces and m, n, v those due to the unit load. Shear terms are usually neglected.

## Unit load method for deflection
- Apply a unit load at the point and in the direction of the required deflection.
- Find the internal forces m due to the unit load and M due to the actual loads.
- Evaluate `δ = ∫ M m / EI dx` for bending, adding axial terms for trusses: `δ = Σ (N n L / AE)`.
- A positive result means the deflection is in the direction of the unit load.

This is the most general hand method and works for trusses, beams and frames.

## Castigliano's theorems
- **Theorem I (first):** `∂U/∂Δi = Pi` - the partial derivative of strain energy with respect to a displacement gives the corresponding force.
- **Theorem II (second):** `∂U/∂Pi = Δi` - the partial derivative of strain energy with respect to a force gives the displacement at that force in its direction.

For a beam, `U = ∫ M²/(2EI) dx`, so `Δ = ∫ (M/EI)(∂M/∂P) dx`.

To find the deflection at a point without a load there, apply a fictitious load Q, differentiate, and set Q = 0.

**Exam tip:** Castigliano II is the fastest method for a single deflection in a frame; the fictitious-load trick is the key.

## Method of consistent deformations
1. Identify the degree of static indeterminacy.
2. Remove redundant restraints to obtain a determinate primary structure.
3. Compute displacements at the releases due to the actual loads (Δ10, Δ20 ...).
4. Compute flexibility coefficients fij - the displacement at i due to a unit redundant at j.
5. Solve the compatibility equations: `Δ10 + f11 X1 + f12 X2 + ... = 0`, and so on.
6. Superimpose to get the final forces.

## Force method (introduction)
The force method chooses redundant forces as unknowns; the structure must remain stable and determinate when they are removed. The number of unknowns equals the degree of static indeterminacy (or the number of releases). It suits trusses and simple frames, while the displacement method is usually better for highly indeterminate frames.

## Minimum strain energy
For a linear elastic structure in equilibrium, the true force distribution minimises the complementary strain energy subject to equilibrium - the basis of the force method and of the principle of least work. Setting `∂U/∂X = 0` for each redundant X gives the same compatibility equations.

## Quick self-check
1. Formula for deflection by the unit-load method in bending? - δ = ∫ Mm/EI dx.
2. State Castigliano's second theorem. - ∂U/∂P = displacement in the direction of P.
3. How many redundant unknowns does the force method have? - As many as the degree of static indeterminacy.
