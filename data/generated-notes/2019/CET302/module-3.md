# Structural Analysis-II (CET302) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Matrix methods unify the analysis of trusses and frames. This module covers the flexibility (force) method in matrix form - influence coefficients, transformation matrices and load vectors - applied to plane trusses and frames.

## Flexibility influence coefficients
For a structure with redundant forces X1..Xn, the flexibility matrix F has entries fij = displacement at i due to a unit force at j (in the direction of Xi). For a linear elastic structure F is symmetric (Maxwell-Betti reciprocal theorem: fij = fji). The compatibility equation is `{Δ0} + [F]{X} = {Δ}` (usually {Δ} = 0). Each coefficient is computed by the unit-load method: `fij = Σ ∫ mi mj / EI dx` plus axial terms.

## Analysis of plane trusses (flexibility)
- Member axial deformation: `ΔL = NL/AE`.
- Degree of indeterminacy: `m + r − 2j` for a plane truss.
- Choose redundant bar forces, compute member forces due to the external loads (N0) and due to each unit redundant (ni).
- `fij = Σ (ni nj L)/(AE)` and `Δi0 = Σ (N0 ni L)/(AE)`.
- Solve `[F]{X} = −{Δ0}`, then `N = N0 + Σ Xi ni`.

## Load transformation matrix
Element end forces in local coordinates relate to nodal forces in global coordinates by `{F} = [T]^T {f}` (and displacements by `{d} = [T]{D}`), where T contains direction cosines. For a plane truss member at angle θ, the transformation is built from cos θ and sin θ at each end. The load transformation converts member loads into equivalent nodal loads: `{P} = [T]^T {p}`.

## Analysis of plane frames (flexibility)
Frames add bending, shear and axial terms. The element flexibility matrix in local coordinates contains `L/AE` for axial deformation and terms such as `L³/3EI` and `L²/2EI` for bending. The global flexibility is `Σ [T]^T f [T]`. Choose releases that make the primary structure determinate and stable, compute Δ0 and F, then solve.

## Concepts of the physical approach
The flexibility method is the "physical approach": it works with forces, compatibility and the actual flexibility of the members. It is intuitive but needs a good choice of redundants, and the matrix bandwidth depends on that choice. The stiffness method is the complementary "displacement approach" - better for computers.

## Nodal and element load vectors
- **Element load vector** `{p}`: loads applied directly to a member, expressed in local coordinates, giving fixed-end forces.
- **Nodal load vector** `{P}`: external loads applied at the joints in global coordinates.

Equivalent nodal loads from member loads: `{P} = −[T]^T {p_fixed-end}`. Consistent load vectors use the same shape functions as the displacement interpolation (for example wL/2 and wL²/12 for a UDL on a beam element).

## Quick self-check
1. What is a flexibility coefficient? - The displacement at i due to a unit force at j.
2. Which theorem makes F symmetric? - The Maxwell-Betti reciprocal theorem.
3. Give the axial flexibility term. - L/AE.
