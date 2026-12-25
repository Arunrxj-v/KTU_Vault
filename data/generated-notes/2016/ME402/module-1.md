# Design Of Machine Elements-Ii (ME402) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
Clutches engage and disengage power, and brakes absorb it. This module covers friction clutches and their design considerations, brake types and their torque analysis.

## Clutches
- A clutch transmits torque through friction between contacting surfaces.
- Design considerations: torque capacity with a service factor, heat dissipation, wear life, smooth engagement, size and weight, and ease of operation.
- Single-plate clutch: torque T = μ W rm, with mean radius rm.
- Multiple-disc clutch: T = n μ W rm, where n is the number of effective friction pairs.
- Uniform wear assumption (worn clutch): rm = (r1 + r2)/2.
- Uniform pressure assumption (new clutch): rm = (2/3)·(r1³ − r2³)/(r1² − r2²).
- Cone clutch: T = μ W rm / sin α, where α is the half cone angle; the wedge effect gives a higher torque for the same axial force.
- Centrifugal clutch: engagement depends on speed; the centrifugal force on the shoes is Fc = m r ω², and it transmits torque when Fc exceeds the spring force.
**Exam tip:** State clearly whether you assume uniform wear or uniform pressure; uniform wear is usual for worn surfaces.

## Brakes
- A brake converts kinetic energy into heat, so the design must consider heat dissipation and fade.
- Block brake: braking torque T = μ N r, with N found from moment equilibrium of the lever.
- Band brake: tension ratio T1/T2 = e^{μθ}; braking torque T = (T1 − T2) r.
- Band and block brake: combine the band tension ratio over the smooth parts with the block factor for each block: T1/T2 = e^{μθ} · Π((1 + μ tan α)/(1 − μ tan α)).
- Internal expanding shoe brake: analyse each shoe about the pivot; the leading shoe is self-energising while the trailing shoe is not.
**Exam tip:** For brakes, first draw the free-body diagram of the lever or shoe, then take moments about the pivot.

## Quick self-check
1. Give the torque formula for a multiple-disc clutch under uniform wear. → T = n μ W (r1 + r2)/2.
2. Why is a cone clutch able to transmit more torque? → The wedge action multiplies the normal force (/sin α).
3. State the band-brake tension ratio. → T1/T2 = e^{μθ}.
