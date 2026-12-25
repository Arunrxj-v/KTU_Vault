# Finite Element Methods (AO405) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces the finite element method: how engineering field problems are modelled mathematically, how a continuous domain is discretised into elements, and the general steps of a finite element analysis. It then applies the direct stiffness method to one-dimensional spring and bar elements, including assembly and solution.

## Introduction to FEM and mathematical modelling of field problems
FEM is a numerical technique for solving boundary-value problems by dividing the domain into small elements, approximating the unknown field within each element by shape functions, and assembling the element equations into a global system.

Field problems in engineering include structural stress/strain, heat conduction, fluid flow, torsion of shafts, electrostatics and seepage. Each is governed by a differential equation plus boundary conditions, and the same finite element machinery solves all of them because their mathematical structure (self-adjoint elliptic operators) is similar.

Key points: the unknown is approximated only at nodes (discrete unknowns), the approximation is piecewise, and the solution is interpolated inside elements. Advantages: arbitrary geometry, heterogeneous materials, mixed boundary conditions; disadvantages: approximate solution, computational cost, mesh-dependent accuracy.

## Governing equations - discrete and continuous models
A **continuous model** is a differential equation (or variational principle) describing the field at every point: e.g. EA d²u/dx² + q = 0 for a bar, or k∇²T + Q = 0 for heat conduction. A **discrete model** replaces it by a finite set of algebraic equations for nodal values.

Key points: the continuous model has infinite degrees of freedom; discretisation reduces it to finite DOF; the FEM solution converges to the exact solution of the continuous problem as the mesh is refined (for conforming elements satisfying completeness and compatibility).

## Discretisation and convergence behaviour
Discretisation replaces the domain by elements (segments, triangles, quadrilaterals, tetrahedra, hexahedra) connected at nodes.

Convergence behaviour: as element size h → 0, the error in the energy norm decreases at a rate O(h^p) where p is the polynomial order of the shape functions (for smooth problems). This is the "h-convergence"; alternatively p-convergence increases the polynomial order on a fixed mesh. The solution also converges monotonically in strain energy from below (for displacement-based elements).

Key points: eigenvalue error is smaller than displacement error; stress (derived quantity) converges more slowly than displacement; singularities degrade the rate.

## General procedure of finite element analysis
1. Discretise the domain into elements and choose the element type.
2. Select the interpolation (shape) functions.
3. Derive the element stiffness matrix and load vector.
4. Assemble the global stiffness matrix and load vector.
5. Apply boundary conditions.
6. Solve the global equations for nodal unknowns.
7. Post-process: strains, stresses, reaction forces, error estimation.

Key points: steps 3-4 are the core; connectivity (element node lists) is what makes assembly possible.

## Types of elements
- **1-D:** spring, bar (truss), beam.
- **2-D:** triangular (CST, LST), quadrilateral (4-node bilinear, 8-node serendipity), axisymmetric.
- **3-D:** tetrahedron, hexahedron.
- Classified also as simplex (triangles, tetrahedra) or complex elements (rectangles), and by order (linear, quadratic, cubic).

Key points: the choice depends on geometry, expected gradient behaviour, and desired accuracy vs cost.

## Formulation of stiffness matrix - one-dimensional spring element
For a spring of stiffness k connecting nodes 1 and 2 with displacements u₁, u₂, the strain energy is Π = ½k(u₂ − u₁)². Equilibrium gives:

k [ [1, −1], [−1, 1] ] {u₁, u₂} = {F₁, F₂}

Key points: the element stiffness matrix is symmetric, singular (rigid-body mode row sum = 0), and positive semi-definite. This 2×2 matrix is the prototype of every stiffness matrix.

**Exam tip:** be able to derive it from the potential energy and to assemble a two-spring system by hand.

## Bar element
For a bar of area A, modulus E, length L, the axial displacement is interpolated linearly: u(x) = N₁u₁ + N₂u₂ with N₁ = 1 − x/L, N₂ = x/L.

The strain ε = du/dx = (u₂ − u₁)/L gives B = [−1/L, 1/L], so:

k = ∫₀^L EA BᵀB dx = (EA/L) [ [1, −1], [−1, 1] ]

Key points: same structure as the spring with k = EA/L; the bar resists only axial load.

## Assembly and solution procedure
Element matrices are placed into the global matrix using element connectivity: for each element, add k_ij into K_(node_i, node_j). Global equilibrium: K U = F. Apply boundary conditions (eliminate rows/columns, or penalty method, or modify diagonal), solve for the free DOF, then compute reactions R = K U − F.

Tiny example: two bar elements in series, fixed at node 1, force F at node 3: assemble a 3×3 K, apply u₁ = 0, solve the 2×2 reduced system.

Key points: assembly enforces compatibility at shared nodes; boundary conditions prevent rigid-body motion (otherwise K is singular).

**Exam tip:** in exams, show the assembled global K, the reduced system and the reaction calculation - each earns marks independently.

## Quick self-check
1. State the seven general steps of FEM. - Discretise, choose shape functions, derive element equations, assemble, apply BCs, solve, post-process.
2. Write the stiffness matrix of a bar element. - (EA/L)[[1, −1], [−1, 1]].
3. Why is an unconstrained global stiffness matrix singular? - It contains rigid-body modes - rows sum to zero, so K is singular without boundary conditions.
