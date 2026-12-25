# Structural Analysis-II (CET302) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
The stiffness (displacement) method is the basis of all commercial structural analysis software. This module develops stiffness coefficients, the displacement transformation matrix, the direct stiffness method for beams, assembly and coordinate transformations.

## Stiffness influence coefficients
For a structure with unknown joint displacements D1..Dn, the stiffness matrix K has entries kij = force at i due to a unit displacement at j, with all other displacements zero. K is symmetric (Maxwell-Betti: kij = kji) and positive definite for a stable structure. The equilibrium equation is `[K]{D} = {P} − {P0}`, where {P0} is the vector of fixed-end forces.

## Member stiffness matrix (plane frame)
For a member of length L, area A and second moment I:
- Axial terms: EA/L.
- Bending terms: 12EI/L³, 6EI/L², 4EI/L and 2EI/L.

For a beam element with dofs (v1, θ1, v2, θ2) the local matrix is

`(EI/L³) × [12  6L  −12  6L;  6L  4L²  −6L  2L²;  −12  −6L  12  −6L;  6L  2L²  −6L  4L²]`.

For a truss element only EA/L remains.

## Displacement transformation matrix
Local and global displacements are related by `{d} = [T]{D}`, where T contains direction cosines (rotations are unchanged). The global stiffness is `[K] = [T]^T [k] [T]`. This lets members of any orientation be assembled in one global coordinate system.

## Direct stiffness method for beams
1. Number the nodes and degrees of freedom.
2. Form each element's local stiffness matrix.
3. Transform to global coordinates and assemble into K (add contributions at shared dofs).
4. Form the load vector with fixed-end forces.
5. Apply boundary conditions (delete restrained rows and columns).
6. Solve `[K]{D} = {P}`.
7. Back-substitute to get the member end forces.

## Analysis of indeterminate structures
The method handles any degree of indeterminacy because it solves for displacements first and then finds member forces. For a continuous beam, the dofs are the joint rotations and the unrestrained translations; supports remove translation and rotation as appropriate. Solve for the unknown rotations, then obtain the moments from the member stiffness relations.

## Matrix assembly process
Element matrices are added into the global matrix at the positions given by the element's dof connectivity. Banded, symmetric storage saves memory. The fixed-end force vector receives equivalent nodal loads with the opposite sign. Assembly is the core of every FE program.

## Global vs local coordinate transformations
Local axes follow the member (x along the member); global axes are fixed to the structure. The transformation is a rotation by angle θ:

`[T] = [cosθ sinθ 0 ...; −sinθ cosθ 0 ...; ...]`.

Forces transform as `{F} = [T]^T {f}` and displacements as `{d} = [T]{D}`. Getting the sign conventions right is essential - verify with a simple cantilever.

## Solution of a two-span continuous beam
For two equal spans L with a UDL w, symmetry gives zero rotation at the middle support and equal and opposite rotations at the end supports, so only one rotational unknown remains. Solving the assembled equations gives the hogging moment `−wL²/8` at the middle support and a sagging envelope in the spans.

**Exam tip:** with a computer it is all assembly and solving; by hand, exploit symmetry to reduce the dofs.

## Quick self-check
1. What is a stiffness coefficient? - The force at i due to a unit displacement at j.
2. Give the beam element stiffness for a rotation at one end with the far end fixed. - 4EI/L.
3. Why is K symmetric? - By the Maxwell-Betti reciprocal theorem.
