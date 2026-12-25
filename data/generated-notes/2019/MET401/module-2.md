# Design of Machine Elements (MET401) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module applies strength design to three families of machine elements: internal combustion engine parts, clutches and brakes. Common themes are combined loading, fatigue, wear limits and the use of empirical design factors.

## Design of IC engine parts
**General design considerations:** gas pressure on the piston crown, inertia forces from reciprocating mass, thermal stresses from uneven temperature, vibration, wear, and material selection (cast iron, alloy steels, aluminium alloys). Peak gas pressure often sizes the parts, while fatigue life is checked at the alternating load.

- **Cylinder and cylinder head:** the cylinder is treated as a thin-walled pressure vessel - hoop stress σ = p d/(2t) and longitudinal stress p d/(4t). The head is designed for gas pressure bending, with studs sized for the total load and tightened preload.
- **Piston and its parts:** piston crown thickness resists gas pressure bending; the skirt takes side thrust. The piston pin is a hollow circular beam checked for bending and ovalisation; piston rings are designed for radial pressure and wear.
- **Connecting rod:** subjected alternately to compression (gas force) and tension (inertia), it is designed as a column in buckling for the small end to big end length, usually with an I-section for stiffness and weight.
- **Crankshaft:** a crank web or throw subjected to combined bending and torsion; treated like a shaft with equivalent moment, with additional stress concentration at fillets.

## Design of clutches
A friction clutch transmits torque T = μ W R_m, where W is the axial clamping force and R_m the mean friction radius. For **uniform wear** R_m = (r₁ + r₂)/2; for **uniform pressure** R_m = (2/3)(r₂³ − r₁³)/(r₂² − r₁²).
- **Multiple-disc clutch:** T = n μ W R_m, where n is the number of active friction surfaces (n = pairs of plates for alternating plates).
- **Cone clutch:** T = μ W R_m / sin α (α = semi-cone angle); the wedge action gives a larger torque for the same force, but the cone is harder to disengage.
- **Centrifugal clutch:** shoes press outward with speed, so engagement is automatic; force grows with ω².

**Design considerations:** torque capacity, heat dissipation, wear life, smooth engagement and inertia.

## Design of brakes
The brake absorbs kinetic energy as heat: energy = ½ I ω² or ½ m V².
- **Block brake:** a shoe presses on a drum with force N; braking torque T = μ N r. The actuating force is found from the moment balance about the pivot, and the shoe may be self-energising if friction moment assists the application.
- **Band brake:** a flexible band wraps the drum with angle θ; the tension ratio is T₁/T₂ = e^(μθ) and the braking torque is (T₁ − T₂) r.
- **Band and block brake:** with n blocks, T₁/T₂ = [(1 + μ tan(θ/2n))/(1 − μ tan(θ/2n))]^n.
- **Internal expanding shoe brake:** two shoes inside a drum; the moment balance includes the normal-force and friction contributions, and one shoe is usually self-energising (leading) and the other de-energising (trailing).

**Exam tip:** always state the theory used (uniform wear or uniform pressure) and draw the free body of the shoe with all forces, since the moment balance is where marks are earned.

## Quick self-check
1. Which clutch theory is used for worn-in linings? - Uniform wear, R_m = (r₁ + r₂)/2.
2. Give the band-brake tension ratio. - T₁/T₂ = e^(μθ).
3. Why is the connecting rod checked for buckling? - It carries a compressive gas load and is slender, like a column.
