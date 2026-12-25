# Structural Analysis-II (CE303) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces the matrix flexibility (force) method: flexibility influence coefficients, the physical approach, analysis of plane trusses and plane frames, the load transformation matrix, and nodal and element load vectors.

## Flexibility Influence Coefficients
- $f_{ij}$ is the displacement at coordinate $i$ produced by a unit force at coordinate $j$ (all other forces zero); the set forms the flexibility matrix $[F]$.
- **Maxwell-Betti reciprocal theorem:** $f_{ij} = f_{ji}$, so $[F]$ is symmetric; it is also positive definite for a stable structure.
- Coefficients are computed by the unit load method: $f_{ij} = \int \frac{m_i m_j}{EI}\,dx$ (frames) or $\sum \frac{n_i n_j L}{AE}$ (trusses).
- Flexibility corresponds to the force method: the number of coordinates equals the degree of static indeterminacy.

## Concepts of the Physical Approach
- The physical approach chooses redundants as the basic unknowns and enforces compatibility of displacements at the released coordinates.
- Member end forces are written as the superposition of the effect of the given loads on the primary structure plus the redundants: $\{P\} = \{P_0\} + [B]\{X\}$, where $[B]$ collects the member forces due to unit redundants.
- The compatibility equation is $[F]\{X\} + \{\Delta_0\} = \{\Delta\}$; for a rigid structure with no support movement, $\{\Delta\} = 0$ and $\{X\} = -[F]^{-1}\{\Delta_0\}$.
- Once the redundants are found, all member forces follow by superposition.

## Analysis of Plane Trusses (Flexibility)
- For a truss with $r$ redundants (degree of indeterminacy $m + r - 2j$), the flexibility coefficients are $f_{ij} = \sum (n_i n_j L)/(AE)$ and the load displacements $\Delta_{i0} = \sum (n_i N_0 L)/(AE)$.
- $n_i$ are member forces due to unit redundant $i$; $N_0$ are member forces in the primary structure under the actual loads.
- Solve $[F]\{X\} = -\{\Delta_0\}$ for the redundants, then member forces $N = N_0 + \sum n_i X_i$.
- The same table of members, lengths and $AE$ serves all coefficients - organise the computation in a table.

## Analysis of Plane Frames (Flexibility)
- Members carry axial force, shear and bending; the dominant term is bending: $f_{ij} = \sum\int \frac{m_i m_j}{EI}\,dx$ plus axial contributions.
- The virtual-work integrals are evaluated member by member from the $m_i$ diagrams for unit redundants.
- Choose redundants that simplify the primary structure and reduce coupling between coordinates.
- Release rotations, forces or internal hinges to obtain a determinate primary structure.

## Load Transformation Matrix
- The load transformation matrix $[T]$ relates the loads applied to an element to the global nodal loads: $\{P\} = [T]^T\{P_e\}$ or $\{P_e\} = [T]\{P\}$ depending on convention.
- It contains direction cosines and geometric terms connecting local member axes to global axes; for plane frames it is a $6 \times 6$ transformation for a member with two nodes.
- It is used to assemble global quantities from element quantities in both the flexibility and stiffness methods.

## Nodal and Element Load Vectors
- **Element load vector** $\{P_e\}$: fixed-end forces of a member under its span loading (e.g. UDL gives $\pm wL^2/12$ moments and $wL/2$ shears).
- **Nodal load vector** $\{P\}$: external joint loads plus the equivalent nodal loads obtained by reversing the fixed-end forces at joints.
- Assembly: $\{P\} = \sum [T]^T\{P_e\} + \{\text{joint loads}\}$; for the flexibility method these nodal loads define the load vector of the analysis.

**Exam tip:** Reciprocity ($f_{ij} = f_{ji}$) saves half the coefficient computations, and equivalent nodal loads from fixed-end forces are commonly examined - practise converting a UDL on a member into a nodal load vector.

## Quick self-check
1. What does $f_{12}$ represent? - Displacement at coordinate 1 due to a unit force at coordinate 2.
2. By which theorem is $[F]$ symmetric? - Maxwell-Betti reciprocal theorem.
3. How is an element load vector obtained from member loading? - From the fixed-end forces of the loaded member.

