# Analysis And Design Of Pavement Systems (221TCE010) - Module 3
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*
## Module overview
How traffic is characterised for design, and how stresses and strains are computed inside flexible and rigid pavements.
## Traffic loading and ESAL
- **Axle configurations:** single, tandem and tridem axles; the standard axle is 80 kN (18,000 lb, about 8.2 t).
- **ESAL:** Equivalent Single Axle Load, the damage of one axle pass expressed in standard-axle repetitions through load equivalency factors (LEF).
- **Design traffic:** ESAL = initial AADT x growth factor x vehicle distribution x LEF x design years x directional and lane distribution factors.
A common approximation is the fourth-power law: damage grows roughly as (axle load / standard load)^4.
**Exam tip:** A doubled axle load produces roughly 2^4 = 16 times the damage - the reason overloaded trucks are so destructive.
## Contact pressure and equivalent wheel load
Tyre contact pressure is close to inflation pressure, and contact area is often treated as circular or elliptical. Equivalent Single Wheel Load (ESWL) converts dual or tandem wheels into one wheel giving equal deflection or equal stress at a chosen depth. ESWL depends on depth: near the surface the wheels act separately, deeper down they merge.
## Stress analysis in flexible pavements
- **Boussinesq theory:** homogeneous elastic half-space. For a point load P at depth z and radial distance r, the vertical stress is sigma_z = (3P/2pi) z^3 / (r^2 + z^2)^(5/2).
- **Burmister layered theory:** two or more elastic layers characterised by modulus ratio and Poisson's ratio, with bonded or smooth interfaces.
- **Critical responses:** tensile strain at the bottom of the bituminous layer (fatigue cracking) and vertical compressive strain at the top of the subgrade (rutting).
## Stresses in rigid pavements
Westergaard's equations give interior, edge and corner stresses. The radius of relative stiffness is l = [E h^3 / (12 (1 - mu^2) k)]^(1/4), where k is the modulus of subgrade reaction and h the slab thickness. A temperature gradient causes curling or warping stresses, and joints transfer load through dowel bars and aggregate interlock.
## Quick self-check
1. Why is an 80 kN standard axle used? - It is a reference load that lets a mixed traffic stream be converted to one damage-equivalent number.
2. What are the two critical strains for flexible pavement design? - Horizontal tensile strain at the bottom of the bituminous layer and vertical compressive strain on the subgrade.
3. What does radius of relative stiffness represent? - The slab's characteristic length balancing bending stiffness against subgrade support.
