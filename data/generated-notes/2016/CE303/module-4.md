# Structural Analysis-II (CE303) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the matrix stiffness (displacement) method: stiffness influence coefficients, local and global coordinate transformations, the displacement transformation matrix, the assembly process, the direct stiffness method for beams, its use for indeterminate structures, and the solution of a two-span continuous beam.

## Stiffness Influence Coefficients
- $k_{ij}$ is the force at coordinate $i$ required to produce a unit displacement at coordinate $j$, with all other displacements zero; the collection is the stiffness matrix $[K]$.
- Properties: symmetric (Maxwell-Betti), positive definite for a stable constrained structure, and singular if the structure can move as a rigid body.
- Relations: $[K] = [F]^{-1}$; the stiffness method is the displacement method, the flexibility method is the force method.
- For a beam element (Euler-Bernoulli, two nodes, vertical displacement and rotation each), the local stiffness matrix is
$$[k] = \frac{EI}{L^3}\begin{bmatrix} 12 & 6L & -12 & 6L\\ 6L & 4L^2 & -6L & 2L^2\\ -12 & -6L & 12 & -6L\\ 6L & 2L^2 & -6L & 4L^2\end{bmatrix}.$$

## Global vs Local Coordinate Transformations
- Local axes $(x', y')$ follow the member; global axes $(x, y)$ are common to the whole structure.
- The angle $\alpha$ from global to local gives the transformation matrix of direction cosines:
$$[T] = \begin{bmatrix} \cos\alpha & \sin\alpha\\ -\sin\alpha & \cos\alpha\end{bmatrix}$$
for a 2D vector, expanded to all element degrees of freedom by repeating the block.
- Element matrices in global coordinates: $[K_e] = [T]^T[k_e][T]$, and element loads $\{P_e\} = [T]^T\{p_e\}$.

## Displacement Transformation Matrix
- Relates local displacements to global displacements: $\{d'\} = [T]\{d\}$.
- For a plane frame member with nodes $i, j$ and three DOFs per node (axial, shear, rotation), $[T]$ is $6\times6$ with the $2\times2$ direction-cosine block applied to the translational DOFs and 1 on rotations.
- The matrix is orthogonal: $[T]^{-1} = [T]^T$ - the inverse transformation returns global from local.

## Matrix Assembly Process
- Number the nodes and the degrees of freedom of the structure; each element has a connectivity list mapping its local DOFs to global DOFs.
- Assemble the global stiffness by adding each element's global matrix into the rows and columns given by its connectivity: $[K] = \sum [K_e]$.
- Assemble the global load vector: $\{P\} = \sum \{P_e\}$ where element fixed-end forces are reversed and added at the shared nodes.
- Apply boundary conditions (delete or modify rows/columns for restrained DOFs, or use the penalty method), then solve $[K]\{D\} = \{P\}$.
- Recover element end forces: $\{p\} = [k_e][T]\{d\} + \{p_{FEM}\}$.

## Direct Stiffness Method (Beams)
- For continuous beams with axial deformation ignored, the only unknowns are joint rotations (and support settlements if any).
- Each beam element contributes $4EI/L$ to its own rotational DOF and $2EI/L$ to the coupled rotational DOF at the other end.
- After applying supports, the reduced system is solved for rotations; end moments follow from $M = (2EI/L)(2\theta_i + \theta_j)$ plus fixed-end moments.

## Analysis of Indeterminate Structures (Stiffness)
- Handles any degree of indeterminacy with the same algorithm; the number of unknowns is the kinematic indeterminacy.
- Unknowns are displacements, so support movements are applied directly (prescribed displacements), a major advantage over the force method.
- Member releases (hinges) are introduced by modifying the element stiffness matrix.

## Solution of Two-span Continuous Beam
- Example: two equal spans $L$, UDL $w$, supports A (fixed), B (simple), C (simple).
- Unknown rotations $\theta_B, \theta_C$; assemble the $2\times2$ system from the element matrices, with fixed-end moments $\mp wL^2/12$ as loads.
- Solve for rotations, then compute end moments, reactions and the BMD. This small example demonstrates every step of the method: element matrices, transformation (none needed for collinear beams), assembly, boundary conditions, solution and force recovery.

**Exam tip:** The element stiffness matrix and the assembly rule are high-yield; always state the DOF numbering and show the reduced system after applying supports - marks are given for the procedure, not only the final answer.

## Quick self-check
1. What does $k_{ij}$ mean? - Force at coordinate $i$ due to unit displacement at coordinate $j$.
2. How is an element matrix transformed to global coordinates? - $[K_e] = [T]^T[k_e][T]$.
3. What advantage does the stiffness method have over the force method for support settlement? - Settlements are prescribed displacements and enter directly.
