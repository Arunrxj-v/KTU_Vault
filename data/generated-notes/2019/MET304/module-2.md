# Dynamics And Design Of Machinery (MET304) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Module 2 covers mechanical vibrations: free and forced response of damped systems, transmissibility and isolation, and the standard methods for finding natural frequencies. It connects differential equations to practical machine design.

## Free damped vibration
The equation of motion is m ẍ + c ẋ + k x = 0.
- Damping ratio ζ = c/(2√(km)) = c/c_c, where c_c = 2√(km).
- Natural frequency ω_n = √(k/m); damped natural frequency ω_d = ω_n√(1 − ζ²).
- Logarithmic decrement δ = ln(x₁/x₂) = 2πζ/√(1 − ζ²), so ζ ≈ δ/(2π) for small damping.
- Underdamped (ζ < 1) oscillates, critically damped (ζ = 1) returns fastest without overshoot, and overdamped (ζ > 1) returns slowly.
- Example: m = 3 kg, k = 100 N/m, c = 3 Ns/m gives ω_n = 5.77 rad/s, ζ = 0.087, ω_d = 5.75 rad/s and δ ≈ 0.547.
**Exam tip:** compute ζ first; all other quantities follow from it.

## Forced vibration, transmissibility and isolation
- For harmonic excitation F₀ sin ωt, the amplitude X = (F₀/k)/√((1 − r²)² + (2ζr)²), with frequency ratio r = ω/ω_n.
- Force transmissibility TR = √(1 + (2ζr)²)/√((1 − r²)² + (2ζr)²).
- Motion transmissibility relates base motion to mass motion; displacement transmissibility compares transmitted and applied displacement, while force transmissibility compares transmitted force and applied force.
- Vibration isolation is effective only when r > √2; increasing damping helps near resonance but worsens isolation at high r.
- Example: m = 1000 kg, F₀ = 2450 N, 1500 rpm, static deflection 2 mm, ζ = 0.2 gives ω_n ≈ 70 rad/s, r ≈ 2.24 and TR ≈ 0.33, so the transmitted force is about 800 N.
**Exam tip:** sketch the transmissibility curve and mark r = √2.

## Natural frequency methods
- Newton's method: write the equation of motion, assume x = X sin ωt, and solve the resulting characteristic equation.
- Energy method (Rayleigh): equate maximum kinetic energy to maximum potential energy for an assumed mode shape, giving an approximate ω_n.
- Dunkerley's method combines several modes approximately for multi-DOF systems.
- For a simply supported beam with mass, add equivalent mass factors to the stiffness formula.
**Exam tip:** state the assumed mode shape when using the energy method.

## Quick self-check
1. Define damping ratio. Answer: ζ = c/c_c = c/(2√(km)).
2. Write the logarithmic decrement relation. Answer: δ = 2πζ/√(1 − ζ²).
3. When is vibration isolation effective? Answer: when the frequency ratio r > √2.
