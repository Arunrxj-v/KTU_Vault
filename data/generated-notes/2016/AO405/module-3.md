# Finite Element Methods (AO405) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module builds the element equations from first principles: the strain-displacement matrix B for bar, CST and beam elements, the principle of minimum potential energy and the variational formulation of FEM, element stiffness matrices for bar and CST elements, and the treatment of consistent loads.

## Derivation of strain-displacement relation - B matrix
Strain is the derivative of displacement: ε = D u, where D is the differential operator and u = N d (d = nodal displacement vector). Hence:

ε = D N d = B d, with B = D N

For the bar (1-D): ε_x = du/dx = [−1/L, 1/L] {u₁, u₂}.
For the CST (2-D): ε = {ε_x, ε_y, γ_xy}ᵀ = [B]{u} with constant B:

B = (1/2A) [[b₁, 0, b₂, 0, b₃, 0], [0, c₁, 0, c₂, 0, c₃], [c₁, b₁, c₂, b₂, c₃, b₃]]

where b_i and c_i come from the area-coordinate coefficients and A is the element area.
For the beam: with w(x) interpolated by Hermite cubics, κ = d²w/dx² = B d with B = [d²N_i/dx²].

Key points: B relates nodal displacements to element strains; the CST's B is constant (constant strain); the beam uses C¹ (Hermite) interpolation because curvature involves second derivatives.

**Exam tip:** write B for the CST with its 1/2A factor clearly - examiners check the b/c coefficients.

## Potential energy and equilibrium
Total potential energy Π = U − W, where U is strain energy and W is work done by external loads. For a linear elastic element:

Π = ½ dᵀ k d − dᵀ f

where k = ∫ Bᵀ E B dV and f = ∫ Nᵀ q dV + surface tractions + point loads.

Equilibrium is the stationary condition ∂Π/∂d = 0 ⇒ k d = f.

Key points: the stiffness matrix is the second variation of the functional; the equilibrium equations are the minimum of Π for stable systems; the energy method is equivalent to the Rayleigh-Ritz method with piecewise polynomial trial functions.

## Principle of minimum potential energy
Among all admissible displacement fields (satisfying compatibility and essential boundary conditions), the true equilibrium field minimises the total potential energy.

Key points: for displacement-based elements the approximate solution is more stiff than reality (it overestimates strain energy for a given load), so displacements are lower bounds and stresses tend to be underestimated; convergence is monotonic from below in energy.

## Variational formulation in FEM
Start from the weak (variational) form: find u such that ∫ vᵀ (Dᵀ E D u) dV = ∫ vᵀ q dV + boundary terms for all admissible test functions v.

Substitute u ≈ N d, v = N δd, and use the arbitrariness of δd to obtain the element equations:

(∫ Bᵀ E B dV) d = ∫ Nᵀ q dV + Nᵀ p|_{boundary}

Key points: variational formulations apply to any self-adjoint physical problem (solid mechanics, heat conduction, torsion), not just structures; the functional for heat conduction is Π = ½∫ k (∇T)² dV + ∫ Q T dV − ∫ q T dS.

## Element stiffness - bar element
k = ∫₀^L (EA) Bᵀ B dx with B = [−1/L, 1/L]:

k = (EA/L) [ [1, −1], [−1, 1] ]

If EA varies along the element (e.g. tapered bar), the integral must be evaluated numerically or analytically with EA(x).

Key points: for a 2-node bar the integrand is constant, making the exact integral trivial.

## Element stiffness - CST element
k = t A Bᵀ E B, where t is thickness, A the area and E the plane-stress (or plane-strain) elastic matrix:

E_plane stress = (E/(1 − ν²)) [[1, ν, 0], [ν, 1, 0], [0, 0, (1 − ν)/2]]

The 6×6 stiffness matrix is obtained by the triple product; numerically integrate (one-point quadrature suffices for the CST since B is constant).

Key points: the CST is stiff in bending; the element is exact for constant strain states; the matrix is symmetric and singular (3 rigid-body modes in 2-D: 2 translations + 1 rotation).

## Consistent loads
A consistent load vector is obtained by the same shape functions used for the displacement field: f = ∫ Nᵀ q dV. For example, for a uniformly distributed axial load q on a bar, the consistent nodal loads are (qL/2) at each node.

Key points: lumped loads (simply placing the total load on nodes) differ from consistent loads; consistent loads preserve the polynomial order of the solution and give better accuracy. For a transverse load on a beam, the consistent nodal forces are qL/2 and moments qL²/12 at each end.

**Exam tip:** the distinction between lumped and consistent load vectors, with the beam example, is a recurring exam question.

## Quick self-check
1. Define the B matrix. - The strain-displacement matrix, B = D N, where D is the differential operator and N the shape functions.
2. State the principle of minimum potential energy. - Among all kinematically admissible fields, the equilibrium field minimises the total potential energy Π = U − W.
3. What is a consistent load vector? - The load vector derived with the same shape functions as the displacement field, f = ∫ Nᵀ q dV.
