# Finite Element Methods (AO405) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the weighted-residual route to FEM (strong and weak forms, Galerkin's method), its application to a 1-D axially loaded bar and heat flow in a bar, natural coordinates, and isoparametric elements: quadrilateral and serendipity elements, the Jacobian matrix, and stiffness matrices obtained by numerical integration.

## Strong and weak forms
The **strong form** is the original differential equation with its boundary conditions: for the 1-D bar, d/dx(EA du/dx) + q = 0, with u prescribed where displacement is essential and EA du/dx = P where traction is natural.

The **weak form** is obtained by multiplying by a test function w, integrating over the domain and applying integration by parts:

∫₀^L EA (dw/dx)(du/dx) dx = ∫₀^L w q dx + [w P]₀^L

Key points: the weak form lowers the continuity requirement on u from C² (strong) to C⁰ (weak); natural (flux) boundary conditions appear automatically, essential (value) conditions must be imposed on the solution space; the weak form is the basis of Galerkin FEM.

**Exam tip:** derive the weak form from the strong form step by step - the integration-by-parts step is where most marks are earned.

## Galerkin's weighted residual FEM formulation
In the weighted residual method, substitute the approximation u ≈ Σ N_j u_j into the strong form; the residual R is weighted by the test functions w_i and set to zero: ∫ w_i R dx = 0. Galerkin chooses w_i = N_i (the same functions as the trial functions).

Combining with the weak form for the bar:

Σ_j [∫ EA (dN_i/dx)(dN_j/dx) dx] u_j = ∫ N_i q dx + [N_i P] boundary

which is exactly the element equation k d = f with k_ij = ∫ EA N_i′ N_j′ dx.

Key points: Galerkin is equivalent to the Rayleigh-Ritz variational method when a functional exists; it also works for non-self-adjoint problems (convection-diffusion), where the variational principle is unavailable.

## One-dimensional axially loaded bar
For EA constant, the element stiffness (from Galerkin) is again (EA/L)[[1,−1],[−1,1]] and the consistent load for uniform q is qL/2 per node. Assemble, apply essential BCs, solve, and recover axial stress σ = E (du/dx).

Key points: the Galerkin result matches the direct method for the bar - a good consistency check.

## Heat flow in a bar
For 1-D steady conduction: d/dx(k dT/dx) + Q = 0. The weak form:

∫ k (dN_i/dx)(dN_j/dx) dx T_j = ∫ Q N_i dx − (q N_i)|boundary

with q = −k dT/dx the specified flux. Element stiffness k_e = (kA/L)[[1,−1],[−1,1]] and consistent source QAL/2; a convective boundary adds h into the boundary diagonal and hT_∞ into the load vector.

Key points: heat conduction and elasticity share the same matrix structure - the thermal conductivity matrix plays the role of the stiffness matrix; convection is a Robin term.

**Exam tip:** note the analogy between the thermal and structural matrices - examiners sometimes ask for it explicitly.

## Natural coordinate system
Natural coordinates are dimensionless coordinates intrinsic to the element: ξ ∈ [−1, 1] for 1-D; ξ, η ∈ [−1, 1] for quadrilaterals; area coordinates for triangles.

Key points: shape functions are simpler in natural coordinates; integration limits are standard (−1 to 1), ideal for Gauss quadrature; derivatives require the Jacobian to convert d/dξ to d/dx.

## Isoparametric elements
An element is isoparametric when the same shape functions interpolate geometry and field: x = Σ N_i x_i, u = Σ N_i u_i.

Key points: this allows curved-sided elements and arbitrary orientation; the price is that element integrals must be evaluated numerically; sub-parametric or super-parametric elements use different functions for geometry and field.

## Quadrilateral elements - serendipity
The 4-node bilinear quad has N_i = ¼(1 + ξξ_i)(1 + ηη_i). The 8-node serendipity quad adds midside nodes and omits the ξ²η² term to keep the polynomial complete and the element efficient: N_i = ¼(1 + ξξ_i)(1 + ηη_i)(ξξ_i + ηη_i − 1) for corner nodes and ½(1 − ξ²)(1 + ηη_i) for midside nodes.

Key points: serendipity elements use fewer interior DOF than Lagrange elements of the same order; the 8-node quad is the standard workhorse for 2-D work.

## Jacobian matrix and stiffness matrices
The mapping from natural to physical coordinates has the Jacobian:

J = [[∂x/∂ξ, ∂y/∂ξ], [∂x/∂η, ∂y/∂η]] = Σ [[∂N_i/∂ξ x_i, ∂N_i/∂ξ y_i], [∂N_i/∂η x_i, ∂N_i/∂η y_i]]

Then [[∂N_i/∂x], [∂N_i/∂y]] = J⁻¹ [[∂N_i/∂ξ], [∂N_i/∂η]] and dx dy = det(J) dξ dη.

The stiffness matrix becomes k = ∫∫ Bᵀ E B det(J) dξ dη, evaluated by Gauss quadrature (2×2 Gauss points integrate bilinear elements exactly). The determinant must stay positive for a valid (non-inverted) element.

Key points: reduced integration (1×1) can cause hourglassing; full integration can cause shear locking in thin elements; Jacobian positivity is a mesh-quality check.

**Exam tip:** computing J and det(J) for a given quadrilateral - and explaining why det(J) > 0 matters - is a classic 9-mark exercise.

## Quick self-check
1. What is the weak form of the 1-D bar equation? - ∫ EA w′u′ dx = ∫ wq dx + [wP] boundaries for all admissible w.
2. What distinguishes an isoparametric element? - The same shape functions interpolate both geometry and the field variable.
3. Why must det(J) be positive? - It ensures the mapping is invertible and the element is not inverted - otherwise the stiffness integral is meaningless.
