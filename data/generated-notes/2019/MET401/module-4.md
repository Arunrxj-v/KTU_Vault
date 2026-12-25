# Design of Machine Elements (MET401) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Gears transmit power between shafts with a constant velocity ratio. This module covers gear nomenclature and materials, the tooth load and stress picture, the Lewis bending equation, the Buckingham dynamic and wear loads, and the design of spur, helical, bevel and worm gears.

## Gear nomenclature and materials
For a spur gear: module m = d/z (d = pitch diameter, z = number of teeth), circular pitch p = πm, diametral pitch, addendum = m, dedendum = 1.25m, clearance = 0.25m, pressure angle (commonly 20°), face width b, and base circle d cos φ. Helical gears add helix angle ψ: normal module m_n = m cos ψ, axial pitch, and overlap. Bevel gears add pitch cone angle δ; worm gears add lead angle λ and ratio z₂/z₁.

Gear materials: cast iron for light duty, carbon and alloy steels (e.g., 40Cr, case-hardening steels) for strength, bronze for worm wheels, and plastics for quiet light drives. Heat treatment (hardening, case carburising) raises surface durability and bending strength.

## Tooth loads and design stresses
The tangential load W_t = 2T/d (T torque). Inclined teeth add radial and axial components: W_r = W_t tan φ, and for helical gears W_a = W_t tan ψ. Basic tooth stresses are bending stress in the tooth root and contact (surface) stress on the flank. Stress concentration at the root fillet is accounted for by the Lewis form factor or a stress-concentration factor.

**Service factor C_s** adjusts the nominal load for duty: design load = C_s W_t. **Velocity factor C_v** reduces capacity as pitch-line speed rises (e.g., Barth's form 3/(3+V) or 6/(6+V) depending on the standard used) because dynamic effects grow with speed.

## Lewis bending equation
Treating the tooth as a cantilever of rectangular section, the Lewis equation is σ_b = W_t/(b m y), where y is the Lewis form factor (tooth form factor). y depends only on the number of teeth and pressure angle (it increases with z), so a pinion with few teeth is weaker than a gear wheel of the same material. The product (b m y) is the "strength" factor.

## Dynamic load and wear load (Buckingham)
- **Buckingham's dynamic load:** W_d = W_t + [21 V (c b + W_t)]/[21 V + √(c b + W_t)], where V is pitch-line velocity, c the deformation factor and b the face width. The dynamic load adds to the transmitted load for the bending check.
- **Wear (surface endurance) load:** W_w = d_p b Q K, where d_p is pinion pitch diameter, Q = 2z₂/(z₁ + z₂) (external gears) and K the load-stress factor depending on materials and hardness (from surface endurance strength).

**Design for strength and wear:** the design is safe when W_w ≥ W_d (wear) and σ_b (under W_d) ≤ allowable bending stress. For helical gears the equivalent (formative) number of teeth z_v = z/cos³ψ is used in Lewis; for bevel gears z_v = z/cos δ; for worm gears the worm wheel is checked in wear and the worm in bending/torsion.

**Exam tip:** for spur gear numericals, follow the sequence: torque → W_t → C_s and C_v → Lewis bending check → Buckingham W_d → wear check → conclude which is the limiting mode.

## Quick self-check
1. Define module. - m = d/z, the pitch diameter per tooth.
2. Why is the pinion usually the weaker gear? - It has fewer teeth, so a smaller Lewis form factor and higher load cycles.
3. What limits a gear by "wear"? - Surface contact fatigue, checked with the Buckingham wear load W_w.
