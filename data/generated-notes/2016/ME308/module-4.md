# COMPUTER AIDED DESIGN AND ANALYSIS (ME308) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces numerical analysis in design: the finite element method (steps, pre-processing, discretisation, element types, stiffness matrix) and the finite volume method (grid types, surface and volume integrals, interpolation, governing equations).

## Introduction to finite element analysis
FEA solves continuous field problems by splitting the domain into small elements connected at nodes. Within each element the unknown field is approximated by shape functions:
`u(x) = sum(Ni(x) * ui)`.
The governing equations are converted into an algebraic system `[K]{u} = {F}`, which is solved for nodal values and then post-processed (stresses, strains, temperatures, fluxes). It applies to structures, heat transfer, fluid flow, electromagnetics and vibration.

## Steps involved in FEM
1. **Pre-processing:** define geometry, discretise into elements, choose element type, assign material properties, apply loads and boundary conditions.
2. **Solution:** assemble the global stiffness matrix and load vector, apply constraints, solve the equations (direct or iterative methods).
3. **Post-processing:** compute derived quantities, display contour plots, deformations and check convergence (mesh refinement, error estimates).

**Exam tip:** Remember the pre-processing phase as geometry + mesh + material + loads + boundary conditions.

## Discretisation and element types
Discretisation divides the continuum into a mesh of nodes and elements joined by connectivity.
- **1D:** line/bar elements (2 nodes), quadratic bar (3 nodes).
- **2D:** triangles (3 or 6 nodes), quadrilaterals (4 or 8 nodes).
- **3D:** tetrahedra (4 or 10 nodes), hexahedra (8 or 20 nodes), wedges and pyramids.

Element shapes may be simplex (triangle, tetrahedron) or complex (quadrilateral, hexahedron). Higher-order elements have additional mid-side nodes and can capture curved boundaries and linear stress fields better. Mesh quality (aspect ratio, skewness) strongly affects accuracy.

## The stiffness matrix
For an element, the stiffness matrix is generally:
`[K] = integral(B^T * D * B) dV`, where `B` relates strains to nodal displacements and `D` is the material (constitutive) matrix.
For a 1D bar element with area `A`, length `L`, modulus `E`:
`[K] = (A*E/L) * [1 -1; -1 1]`.
The global matrix is assembled element by element, is symmetric, positive definite and banded, and boundary conditions are imposed by elimination or penalty methods.
**Exam tip:** Practise assembling two bar elements in series - it tests understanding of connectivity.

## Fundamentals of finite volume methods
FVM discretises the governing equations in conservative form over control volumes. Integrating over a volume:
`integral(div F) dV = surface integral(F . n) dA`,
so the net flux through the faces balances the source term inside. This guarantees local and global conservation - the main advantage of FVM for fluids and heat transfer.

## Types of finite volume grids
- **Structured grids:** regular index-based connectivity; Cartesian or body-fitted (curvilinear) meshes.
- **Unstructured grids:** arbitrary connectivity; triangles/tetrahedra or polyhedra, good for complex boundaries.
- **Hybrid and polyhedral grids:** mix of cell types for boundary layers and interiors.

Data may be stored at cell centres (cell-centred) or vertices (vertex-centred).

## Approximation of surface and volume integrals
Surface integrals are evaluated as a sum of fluxes over each face: `sum(F_face . n_face * A_face)`. Volume integrals (source terms) are approximated by the midpoint rule: `integral(S) dV ~ S_center * V`. Second-order accuracy is obtained with face-centre interpolation and adequate quadrature. Boundary conditions are applied by setting face fluxes or cell values.

## Interpolation methods
Values at faces must be interpolated from cell values. Common schemes:
- **Upwind differencing:** uses the upstream cell; stable but first-order (numerical diffusion).
- **Central differencing:** averages neighbours; second-order but can oscillate in convection-dominated flows.
- **QUICK:** quadratic upwind interpolation; third-order on uniform grids.
- **Power law / hybrid:** switches between upwind and central based on the Peclet number.

**Exam tip:** Stability versus accuracy is the recurring theme - upwind is stable and diffusive, central is accurate but unbounded.

## Review of governing equations
The conservation laws in differential form:
- Continuity: `d(rho)/dt + div(rho*V) = 0`
- Momentum (Navier-Stokes): `d(rho*V)/dt + div(rho*V*V) = -grad(p) + div(mu*grad(V)) + rho*g`
- Energy: `d(rho*cp*T)/dt + div(rho*cp*T*V) = div(k*grad(T)) + qgen`

These are integrated over each control volume and turned into algebraic equations. The continuity equation is often handled with pressure-velocity coupling algorithms (SIMPLE family), and turbulence is modelled with extra equations (k-epsilon, k-omega, LES).

## Quick self-check
1. What are the three main phases of an FEM analysis? Answer: Pre-processing, solution and post-processing.
2. Write the stiffness matrix of a 1D bar element. Answer: `(AE/L)[1 -1; -1 1]`.
3. Why is FVM preferred for fluid flow? Answer: It enforces conservation locally and globally, since fluxes cross control-volume faces.

