# Advanced Mechanics of Solids (ME202) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module builds the field equations of linear elasticity: the stress and strain tensors, their transformation, the generalized Hooke's law and the equations of equilibrium. It closes with the boundary-value problem and the displacement and force formulations used to solve it.

## Stress at a point: 3D components
Stress is internal force per unit area on a plane through a point; the nine components form the Cauchy stress tensor σ_ij (i = force direction, j = plane normal).
- Rectangular coordinates: normal stresses σx, σy, σz and shear stresses τxy, τyz, τzx.
- Moment equilibrium gives τij = τji, so only six components are independent.
- Cylindrical coordinates (r, θ, z): σr, σθ, σz, τrθ, τθz, τzr.
- The traction on a plane with unit normal n is t_i = σ_ij n_j (Cauchy relation).
**Exam tip:** State the symmetry of the stress tensor whenever you are asked for independent components.

## Strain-displacement relations
Strain is normalized deformation: normal strain is elongation per unit length; shear strain is the angle change between perpendicular fibres.
- Rectangular: εx = ∂u/∂x, εy = ∂v/∂y, γxy = ∂u/∂y + ∂v/∂x (and cyclic permutations).
- Cylindrical: εr = ∂u/∂r, εθ = u/r + (1/r)∂v/∂θ, γrθ = (1/r)∂u/∂θ + ∂v/∂r - v/r.
- Six strain components must satisfy the Saint-Venant compatibility conditions to come from a continuous displacement field.
**Exam tip:** No derivation is expected - quote the relations and show they reduce correctly for a simple field such as u = ax.

## Constitutive equations
The constitutive law links stress and strain through material constants; for linear elasticity σ_ij = C_ijkl ε_kl (generalized Hooke's law).
- Isotropic material: εx = [σx - ν(σy + σz)]/E, γxy = τxy/G.
- Only two elastic constants are independent: G = E/[2(1 + ν)] and K = E/[3(1 - 2ν)].
- Anisotropic crystal classes need up to 21 constants; isotropy reduces this to two.
**Exam tip:** Be ready to derive G, K and λ from E and ν - it is a frequent short question.

## Stress transformation and octahedral shear stress
Principal stresses are eigenvalues of the stress tensor: |σ_ij - σ δij| = 0, with invariants I1, I2, I3.
- Transformation: σ' = Q σ Qᵀ for rotation matrix Q.
- The octahedral plane has normal equally inclined to the principal axes: n = (1, 1, 1)/√3.
- Octahedral normal stress: σ_oct = (σ1 + σ2 + σ3)/3 = I1/3.
- Octahedral shear stress: τ_oct = ⅓√[(σ1 - σ2)² + (σ2 - σ3)² + (σ3 - σ1)²].
**Exam tip:** τ_oct is the von Mises equivalent stress measure and is the classic yield criterion.

## Equations of equilibrium
- Rectangular: ∂σx/∂x + ∂τxy/∂y + ∂τxz/∂z + Bx = 0, with two cyclic equations (B = body force).
- The same balance is written in cylindrical coordinates with curvature terms.
- Equilibrium alone is not sufficient: the stress field must also be compatible (Beltrami-Michell equations in the absence of body forces).
**Exam tip:** In 2D with no body force, equilibrium plus the biharmonic compatibility equation is the starting point of Module 2.

## Boundary value problems
A boundary-value problem is the field equations plus boundary conditions.
- Traction boundary condition: t_i = σ_ij n_j = given on a surface.
- Displacement boundary condition: u_i = given.
- Displacement formulation: substitute strain into Hooke's law and equilibrium to get Navier's equations in u.
- Force formulation: choose stresses (or an Airy stress function) satisfying equilibrium and compatibility, then fit the tractions.
**Exam tip:** Displacement formulation suits fixed supports; stress-function formulation suits traction-only boundaries.

## Quick self-check
1. How many independent stress and strain components exist at a point? → Six each, because both tensors are symmetric.
2. State the generalized Hooke's law for normal strain in an isotropic body. → εx = [σx - ν(σy + σz)]/E.
3. What is the octahedral shear stress? → τ_oct = ⅓√[(σ1 - σ2)² + (σ2 - σ3)² + (σ3 - σ1)²], the shear on planes with normal (1, 1, 1)/√3.
