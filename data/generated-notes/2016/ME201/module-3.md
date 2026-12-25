# Mechanics of Solids (ME201) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Torsion is the twisting of a member by a torque. Circular shafts are the most common case, and their design connects torque, shear stress, angle of twist and transmitted power. This module derives the torsion formula, applies it to solid and hollow shafts, and treats combined bending and torsion.

## Torsion of circular shafts
The governing relation is:

τ/r = T/J = Gθ/L

where τ is shear stress at radius r, T is torque, J = πd⁴/32 is the polar moment of inertia, G is the shear modulus, θ is the angle of twist and L the length.

**Past KTU question:** State the assumptions used in deriving the torsion formula and derive the equation for shear stress in a circular shaft.

- Circular cross-sections remain circular.
- Plane sections remain plane and rotate as rigid discs.
- Material is homogeneous, isotropic and elastic.
- Shear strain varies linearly with radius; shear stress stays within the proportional limit.

**Exam tip:** τ_max occurs at the outer surface, r = d/2, so τ_max = 16T/(πd³) for a solid shaft.

## Power transmission
Power P = 2πNT/60, where N is in rpm and T in N·m (or P in watts). Rearranged, T = 60P/(2πN).

**Past KTU question:** Calculate the torque in a shaft transmitting 2.5 kW at 1200 rpm.

- T = 60 × 2500/(2π × 1200) ≈ 19.9 N·m.

**Past KTU question:** A solid steel shaft transmits 75 kW at 200 rpm. Allowable shear stress is 78 MN/m² and the maximum torque on each revolution exceeds the mean by 30%. Find a suitable diameter.

- Mean torque T = 60P/(2πN); design torque = 1.3T; d = (16T_design/(πτ))^{1/3}.

**Past KTU question:** A shaft is required to transmit 245 kW at 240 rpm. Maximum torque exceeds the mean by 50% and the shear stress is limited to 40 N/mm². Determine the diameter for (i) a solid shaft, (ii) a hollow shaft with external diameter twice the internal diameter, and (iii) the percentage saving in weight.

- Use τ = 16T_d/(πD³) for solid and τ = 16TD/(π(D⁴−d⁴)) for hollow.

**Exam tip:** Convert kW to W and rpm to rad/s before using T = P/ω.

## Hollow versus solid shafts
**Past KTU question:** Show that a hollow shaft is stronger than a solid shaft of the same material, length and weight.

- Equal weight means equal cross-sectional area: D² − d² = d_s².
- Torque capacity T = τ J/R, so the ratio T_h/T_s = (D² + d²)/(2D d_s), which is greater than 1 for d < D.
- The hollow shaft puts material farther from the axis, where it carries more torque per unit area.

## Combined bending and torsion
For a shaft carrying both bending moment M and torque T:

- Equivalent twisting moment T_e = √(M² + T²).
- Equivalent bending moment M_e = ½[M + √(M² + T²)].

**Past KTU question:** Derive expressions for the equivalent bending moment and equivalent twisting moment.

**Past KTU question:** A hollow shaft of 100 mm external diameter and 25 mm thickness transmits power at 500 rpm. What bending moment may safely be applied so that the principal stress does not exceed 100 N/mm²? Also find the minimum principal stress.

- Use σ_max = 16M_e/(πD³(1 − k⁴)) with k = d/D, and σ_min = ½[M − √(M² + T²)] times the section factor.

**Exam tip:** The equivalent moment approach reduces combined loading to an ordinary bending problem.

## Quick self-check
1. Write the torsion equation. - τ/r = T/J = Gθ/L.
2. Why are hollow shafts more efficient? - More material is placed at a larger radius, increasing J per unit area.
3. How does torque relate to power? - P = 2πNT/60.
