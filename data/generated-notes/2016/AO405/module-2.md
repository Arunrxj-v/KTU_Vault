# Finite Element Methods (AO405) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module develops the geometric and interpolation tools of FEM: coordinate systems and transformation, the plane truss element, shape functions for the one-dimensional bar and the constant-strain triangle (CST), convergence requirements of shape functions, and the Pascal triangle used to construct complete polynomials.

## Types of coordinate system in FEM
- **Global coordinates:** a single reference frame for the whole structure.
- **Local (element) coordinates:** attached to each element, convenient for deriving its stiffness.
- **Natural coordinates:** dimensionless ξ, η defined on the element itself (−1 ≤ ξ ≤ 1 for 1-D; 0..1 triangular coordinates L₁, L₂, L₃), ideal for integration and shape functions.

Key points: the element stiffness is derived in local coordinates and transformed to global before assembly; natural coordinates make Gauss quadrature and isoparametric mapping natural.

## Coordinate transformation
If the local axis x′ makes an angle θ with the global x axis, a vector transforms as {u′} = [T]{u} with T = [[c, s], [−s, c]] for 2-D displacement pairs (c = cos θ, s = sin θ). For a truss element:

k_global = Tᵀ k_local T

Key points: T is orthogonal (T⁻¹ = Tᵀ), so transformation preserves eigenvalues of the stiffness matrix; each node has 2 DOF in 2-D.

**Exam tip:** derive k_global for a truss element explicitly - it appears in nearly every exam paper.

## Plane truss stiffness formulation and assembly
A truss element carries only axial load, with 4 DOF (u₁, v₁, u₂, v₂). Its local stiffness is the bar matrix scaled by EA/L, expanded to 4×4:

k_local = (EA/L) [ [1,0,−1,0], [0,0,0,0], [−1,0,1,0], [0,0,0,0] ]

and k_global = Tᵀ k_local T with the 4×4 transformation of direction cosines (C = c, S = s):

k = (EA/L) [[C², CS, −C², −CS], [CS, S², −CS, −S²], [−C², −CS, C², CS], [−CS, −S², CS, S²]]

Assembly follows the same connectivity rule as in Module 1; supports remove rows/columns; joint loads go into the global force vector.

Key points: member forces are recovered as N = (EA/L)(u₂′ − u₁′), with u′ = C u + S v; equilibrium of joints is a useful check.

## Shape functions
A shape function N_i is the interpolation function associated with node i: it equals 1 at node i, 0 at all other nodes, and the field is u(x) ≈ Σ N_i u_i.

Key properties: partition of unity (Σ N_i = 1), Kronecker delta property, and linear independence. They define both the interpolation and the element's approximation quality.

## Derivation of shape functions - 1-D bar
For a bar with nodes at x = 0 and x = L, assume a linear polynomial u(x) = a₀ + a₁x. Enforcing u(0) = u₁, u(L) = u₂ gives a₀ = u₁, a₁ = (u₂ − u₁)/L, hence:

N₁ = 1 − x/L, N₂ = x/L

In natural coordinates ξ = 2x/L − 1: N₁ = (1 − ξ)/2, N₂ = (1 + ξ)/2.

Key points: the polynomial degree equals the number of nodes minus one; the same procedure with more nodes gives quadratic/cubic elements.

## Derivation of shape functions - 2-D CST
A three-node triangle with nodes (x₁,y₁), (x₂,y₂), (x₃,y₃) uses the linear field u(x,y) = a₀ + a₁x + a₂y. Solving for the coefficients and expressing them via the area coordinates L₁, L₂, L₃ (L_i = area opposite node i / total area) gives:

N₁ = L₁, N₂ = L₂, N₃ = L₃, with L₁ + L₂ + L₃ = 1

and L₁ = (a₁ + b₁x + c₁y)/(2A), where 2A = determinant of the coordinate matrix, a₁ = x₂y₃ − x₃y₂, b₁ = y₂ − y₃, c₁ = x₃ − x₂ (cyclic).

Key points: the CST has constant strain because the field is linear; it is the simplest 2-D element but is stiff in bending (hence "stiff triangle" behaviour).

**Exam tip:** be able to compute the area A from the nodal coordinates - it appears inside every CST formula.

## Convergence requirement of shape functions
A conforming element must satisfy:

- **Compatibility (continuity):** the field is continuous across element boundaries (C⁰ for bar/CST, C¹ for beams).
- **Completeness:** the element must represent rigid-body modes and constant strain exactly - equivalently, the shape functions contain a constant term and a linear term (Σ N_i x_i = x, Σ N_i y_i = y).
- **Geometric isotropy:** invariance under coordinate rotation.

If these hold, convergence is guaranteed as the mesh is refined.

Key points: a "patch test" verifies completeness numerically - a constant strain patch must be reproduced exactly.

## Pascal triangle
The Pascal triangle arranges monomials by degree to choose a complete polynomial for a given number of nodes:

1
x y
x² xy y²
x³ x²y xy² y³
...

For a triangle with n nodes, pick the first n terms from the triangle - 3 nodes → 1, x, y (CST); 6 nodes → plus x², xy, y² (LST). This guarantees geometric isotropy (no directional bias).

Key points: the number of terms must equal the number of nodes (for the coefficients to be solvable); symmetric choices preserve isotropy.

**Exam tip:** use the Pascal triangle to justify why a 4-node quadrilateral uses 1, x, y, xy - a favourite short-answer justification.

## Quick self-check
1. Why are natural coordinates preferred in FEM? - They simplify shape functions, integration limits and isoparametric mapping.
2. State three convergence requirements for shape functions. - Compatibility, completeness (rigid-body + constant strain) and geometric isotropy.
3. How many terms of the Pascal triangle does a 6-node triangle use? - Six: 1, x, y, x², xy, y².
