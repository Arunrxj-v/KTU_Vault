# Design Of Machine Elements-Ii (ME402) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module extends gear design to helical, bevel and worm gears, each with its own geometry and load characteristics.

## Design of helical gear
- Helix angle β gives smoother, quieter transmission and greater load capacity than spur gears.
- Normal and transverse modules: mt = mn/cos β; normal and transverse pressure angles also differ.
- Virtual number of teeth: zv = z/cos³β; use zv with the Lewis form factor.
- Axial thrust is produced, so bearings must be selected to carry it; opposite hand of the mating gear cancels thrust in a double-helical gear.
- Axial pitch pa = pn/sin β; the face width should be at least one axial pitch for smooth engagement.
**Exam tip:** Remember zv = z/cos³β and the axial thrust produced by helical teeth.

## Design of bevel gear
- Used for intersecting shafts, usually at 90°; pitch cone angles δ1 and δ2 with tan δ1 = z1/z2.
- Cone distance R = sqrt((d1/2)² + (d2/2)²); the module is defined at the large end.
- Formative (virtual) number of teeth: zv = z/cos δ; use it with the Lewis equation.
- Tangential load acts at the mean radius, giving bending plus axial and radial components; bearings must resist them.
- Tangential load Wt = 2T/dm at the mean diameter dm = d − b sin δ; axial and radial components follow from the pressure angle and cone angle.

## Design of worm and worm wheel
- Worm has zw threads, wheel z2 teeth; velocity ratio i = z2/zw.
- Lead angle λ: tan λ = (zw·m)/d1, where d1 is the worm pitch diameter and m the axial module.
- Efficiency: η = tan λ / tan(λ + φ), where φ = tan⁻¹ μ is the friction angle.
- Self-locking when λ < φ, which is useful for hoists.
- Materials: hardened steel worm and bronze wheel; heat generation is high, so cooling and lubrication are important.
- Sliding speed vs = π d1 N1/(60 cos λ); high sliding speed makes worm drives prone to wear and heating.
**Exam tip:** Efficiency and self-locking of a worm drive both depend on comparing the lead angle with the friction angle.

## Quick self-check
1. Give the virtual tooth number for a helical gear. → zv = z/cos³β.
2. Why are worm drives self-locking at small lead angles? → Because the lead angle is less than the friction angle.
3. What load components arise in bevel gears? → Tangential, radial and axial components.
