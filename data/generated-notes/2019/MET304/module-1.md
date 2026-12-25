# Dynamics And Design Of Machinery (MET304) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Module 1 applies dynamic force analysis to mechanisms and engines, then treats flywheel design. It shows how inertia forces are balanced in calculations and how stored rotational energy smooths speed fluctuations.

## Dynamic force analysis and D'Alembert's principle
- D'Alembert's principle treats inertia as an equivalent force or moment opposite to acceleration, so a dynamic problem becomes a static equilibrium problem: ΣF + F_inertia = 0.
- For a rigid body: inertia force = −m a_G and inertia torque about G = −I_G α.
- A four-bar mechanism is analysed link by link using free-body diagrams with inertia forces at the centres of mass.
- In a reciprocating engine the piston has acceleration a ≈ ω²r(cos θ + cos 2θ/n) for crank radius r, obliquity ratio n = l/r and crank angle θ.
**Exam tip:** state D'Alembert's principle in words before writing equilibrium equations.

## Engine force analysis
- Gas force on the piston: F_g = (p_cylinder − p_crankcase) × piston area.
- Piston effort is the net force along the cylinder axis; side thrust is the normal reaction of the cylinder wall.
- Connecting-rod force F_c = piston effort / cos φ, where φ is the rod angle; the crank-pin tangential force is F_t = F_c sin(θ + φ).
- The inertia of the reciprocating parts reduces the effective piston effort at high speed.
- Turning moment on the crank T = F_t r.
**Exam tip:** draw the force polygon with the gas force, inertia force and reactions labelled.

## Flywheels and turning-moment diagrams
- The turning-moment diagram plots crank torque against angle; the area under it is work. The mean torque line makes the net work per cycle zero.
- The area between the torque curve and the mean torque line represents the fluctuation of energy ΔE.
- Coefficient of fluctuation of speed C_s = (ω_max − ω_min)/ω_mean; coefficient of fluctuation of energy C_e = ΔE / work per cycle.
- Flywheel energy: ΔE = I ω² C_s = m k² ω² C_s, where k is the radius of gyration.
- Example: T = 2500 + 750 sin 3θ Nm at 300 rpm. Mean power = 2500 × 31.42 = 78.5 kW; the excess energy over half a fluctuation is 500 J, so with m = 500 kg and k = 0.8 m (I = 320 kg·m²), C_s = 500/(320 × 31.42²) ≈ 0.0016, or 0.16%.
**Exam tip:** identify the maximum and minimum speed points where the torque crosses the mean line.

## Quick self-check
1. State D'Alembert's principle. Answer: inertia forces can be treated as static forces applied in the opposite direction to acceleration.
2. Define the coefficient of fluctuation of speed. Answer: C_s = (ω_max − ω_min)/ω_mean.
3. Write the flywheel energy relation. Answer: ΔE = I ω² C_s.
