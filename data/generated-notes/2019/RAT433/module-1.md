# Theory of Elasticity (RAT433) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module develops the stress analysis of a three-dimensional elastic body: the definition and notation of stress, equilibrium equations, stress on an arbitrary plane, invariants, principal stresses, octahedral stress, maximum shear, transformation laws, plane stress and the three-dimensional Mohr diagram.

## Stress: definition and notation
Stress is the internal force per unit area transmitted across a surface within a material. The nine components form the stress tensor σij:
- **Normal stresses** σx, σy, σz - perpendicular to the face.
- **Shear stresses** τxy, τyz, τzx - parallel to the face.

In σij the first suffix is the normal of the plane and the second is the direction of the force. Units are N/m² (Pa). With the usual sign convention, a positive normal stress acts outward on a positive face.

## Equations of equilibrium in differential form
For a small element in equilibrium (body forces X, Y, Z per unit volume):
- ∂σx/∂x + ∂τxy/∂y + ∂τxz/∂z + X = 0
- ∂τxy/∂x + ∂σy/∂y + ∂τyz/∂z + Y = 0
- ∂τxz/∂x + ∂τyz/∂y + ∂σz/∂z + Z = 0

Moment equilibrium about the axes gives **τxy = τyx, τyz = τzy, τzx = τxz** - the equality of cross shear.

## Stress components on an arbitrary plane
If a plane has unit normal n with direction cosines l, m, n, the traction T is **T_i = σij n_j**, i.e.
- Tx = l σx + m τyx + n τzx
- Ty = l τxy + m σy + n τzy
- Tz = l τxz + m τyz + n σz

The normal stress is σ_n = T · n = Tx l + Ty m + Tz n, and the shear stress is τ = √(|T|² - σ_n²).

## Stress invariants
The combinations
- **I1 = σx + σy + σz**
- **I2 = σxσy + σyσz + σzσx - τxy² - τyz² - τzx²**
- **I3 = determinant of σij**

do not change under rotation of axes.

## Principal stresses
On a principal plane the shear stress is zero. Solving **det(σij - σ δij) = 0** gives the characteristic equation:
**σ³ - I1 σ² + I2 σ - I3 = 0**
Its roots are the principal stresses σ1 ≥ σ2 ≥ σ3, and the corresponding eigenvectors are the principal directions, which are mutually perpendicular.

## Octahedral stress and planes of maximum shear
The octahedral plane is equally inclined to the principal axes (l = m = n = 1/√3).
- Octahedral normal stress: **σ_oct = I1/3 = (σ1 + σ2 + σ3)/3**
- Octahedral shear stress: **τ_oct = (1/3)√[(σ1-σ2)² + (σ2-σ3)² + (σ3-σ1)²]**

Planes of maximum shear bisect the principal planes, with **τ_max = (σ1 - σ3)/2**.

## Stress transformation
For a new set of axes with direction-cosine matrix Q, **σ' = Q σ Qᵀ**. In two dimensions, for plane stress rotated by θ:
- σx' = (σx+σy)/2 + [(σx-σy)/2] cos2θ + τxy sin2θ
- τx'y' = -[(σx-σy)/2] sin2θ + τxy cos2θ

## Plane state of stress
Plane stress means σz = τxz = τyz = 0. The Mohr circle has centre [(σx+σy)/2, 0] and radius √[((σx-σy)/2)² + τxy²].
- Principal stresses = centre ± radius
- Maximum shear = radius
- Principal angle θp = ½ tan⁻¹[2τxy/(σx-σy)]

## Mohr's diagram for the 3D state of stress
Plot σ1, σ2 and σ3 on the normal-stress axis and draw three circles with diameters (σ1-σ2), (σ2-σ3) and (σ1-σ3). Possible (σ, τ) pairs lie in the region between the largest circle and the two smaller ones. The largest circle's radius is τ_max.

**Exam tip:** For any 3D problem, first find σ1 ≥ σ2 ≥ σ3 from the invariants, then read everything else from the three circles.

## Quick self-check
1. Why is τxy equal to τyx? - Moment equilibrium of a differential element.
2. What defines a principal plane? - A plane on which the shear stress is zero.
3. What is τ_oct for σ1 = 100, σ2 = 50, σ3 = 0 MPa? - (1/3)√(50² + 50² + 100²) ≈ 40.8 MPa.
