# Theory of Elasticity (RAT433) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module treats deformation: the displacement field, strain in terms of displacement, infinitesimal strain at a point, engineering shear strains, strain invariants, principal and octahedral strains, plane strain, compatibility equations and strain transformation. It ends with superposition and Saint-Venant's principle.

## Displacement field and strains
A point moves (u, v, w) in the x, y, z directions. For small deformations:
- εx = ∂u/∂x, εy = ∂v/∂y, εz = ∂w/∂z
- γxy = ∂u/∂y + ∂v/∂x
- γyz = ∂v/∂z + ∂w/∂y
- γzx = ∂w/∂x + ∂u/∂z

Normal strains are length changes per unit length; shear strains are changes of angle between originally perpendicular lines.

## Infinitesimal strain at a point
The strain tensor is **εij = ½(∂ui/∂xj + ∂uj/∂xi)**. It is symmetric. The antisymmetric part, **ωij = ½(∂ui/∂xj - ∂uj/∂xi)**, represents rigid-body rotation and produces no deformation. "Infinitesimal" means the displacement gradients are much smaller than one, so products of derivatives are neglected.

## Engineering shear strains
Engineers use **γxy = 2 εxy**, the total angular distortion, while the tensor shear strain εxy is half of it. This factor of two is essential in Mohr-circle and transformation calculations.

## Strain invariants
- **J1 = εx + εy + εz** (volumetric strain, ΔV/V)
- **J2 = εxεy + εyεz + εzεx - (γxy² + γyz² + γzx²)/4**
- **J3 = determinant of εij**

They are independent of the axis orientation.

## Principal strains
The eigenvalues of εij solve **ε³ - J1 ε² + J2 ε - J3 = 0**. The principal strains ε1 ≥ ε2 ≥ ε3 occur on mutually perpendicular principal directions, where there is no shear strain. The maximum engineering shear strain is γmax = ε1 - ε3.

## Octahedral strains
On the octahedral plane:
- **ε_oct = J1/3**
- **γ_oct = (2/3)√[(ε1-ε2)² + (ε2-ε3)² + (ε3-ε1)²]**

## Plane state of strain
Plane strain means εz = γxz = γyz = 0 (deformation only in the x-y plane). Its Mohr diagram is like that for stress if γ/2 is plotted on the shear axis. In plane stress, by contrast, εz = -ν(σx + σy)/E is generally non-zero.

**Exam tip:** Plane stress (thin plate, σz = 0) and plane strain (long body, εz = 0) are different idealisations - state which one applies before using a formula.

## Compatibility equations
The six strain components come from only three displacements, so they cannot be independent. The Saint-Venant compatibility conditions include:
- ∂²εx/∂y² + ∂²εy/∂x² = ∂²γxy/∂x∂y
- ∂²εy/∂z² + ∂²εz/∂y² = ∂²γyz/∂y∂z
- ∂²εz/∂x² + ∂²εx/∂z² = ∂²γzx/∂z∂x

plus three mixed equations of the form
- ∂²εx/∂y∂z = ½ ∂/∂x(-∂γyz/∂x + ∂γzx/∂y + ∂γxy/∂z)

and its cyclic counterparts. Satisfying them guarantees a single-valued displacement field.

## Strain transformation
Strains transform like the stress tensor, **ε' = Q ε Qᵀ**. In two dimensions, replacing σ by ε and τ by γ/2 gives the same Mohr-circle formulas as for stress.

## Principle of superposition
For a linear elastic material, the response to several loads is the sum of the responses to each load separately. This permits complex problems to be split, and it underpins superposition of stress or strain states.

## Saint-Venant's principle
Two statically equivalent load systems applied over a small region produce stresses that differ appreciably only near that region; at distances large compared with the loaded area, the fields are effectively the same. It allows a complicated local loading to be replaced by its resultant for the global stress analysis - but not for the local stress concentration.

## Quick self-check
1. Relate tensor and engineering shear strain. - γxy = 2εxy.
2. What is J1 physically? - Volumetric strain (dilation).
3. State Saint-Venant's principle. - Statically equivalent loads produce nearly identical stresses far from the loaded region.
