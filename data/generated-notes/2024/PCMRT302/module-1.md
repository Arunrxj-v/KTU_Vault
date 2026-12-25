# Electrical Machines & Drives (PCMRT302) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces the two workhorses of electrical engineering: DC machines and transformers. It covers construction, working principles, EMF and torque relations, generator and motor behaviour, and the basic tests and losses of transformers.

## DC machines: construction and EMF equation
Essential parts:
- **Stator (field system):** poles, yoke and field winding produce the magnetic flux.
- **Rotor (armature):** core, armature winding, commutator and brushes.
- The commutator converts alternating armature EMF into direct current at the terminals.
EMF equation: E = (P φ N Z)/(60 A)
where P = poles, φ = flux per pole (Wb), N = speed (rpm), Z = armature conductors, A = parallel paths (A = P for lap winding, A = 2 for wave winding).

## DC generators
- Working principle: electromagnetic induction - relative motion between conductors and flux induces an EMF.
- **Types:** separately excited, shunt, series and compound (cumulative/differential) generators.
- **No-load characteristics** (E vs I_f) show the open-circuit magnetisation curve; **load characteristics** show terminal voltage against load current.
- Voltage drop on load comes from armature resistance drop and armature reaction.
- For a shunt generator: V = E - I_a R_a, with I_a = I_L + I_f.

**Exam tip:** In numericals, fix the circuit (E, V, I_a, I_L, I_f) before applying Kirchhoff's laws; most errors are bookkeeping.

## DC motors
- Working principle: a current-carrying conductor in a magnetic field experiences force, producing torque.
- **Back EMF:** the rotating armature induces E_b = (P φ N Z)/(60 A), opposing the supply voltage.
- V = E_b + I_a R_a, so I_a = (V - E_b)/R_a; the back EMF regulates the motor current.
- **Types:** shunt, series, compound; shunt motors have nearly constant speed, series motors high starting torque.
- Torque: T = (P φ I_a Z)/(2π A) (N·m with P in watts), and T ∝ φ I_a.
- Mechanical power developed: P_m = E_b I_a = T ω.

## Transformers: construction and EMF equation
- A transformer transfers electrical energy between two AC circuits at the same frequency by mutual induction, with no rotating parts.
- **Construction:** laminated silicon-steel core with primary and secondary windings; **core type** has windings around a single magnetic path, **shell type** surrounds the windings with the core.
- EMF equation: E = 4.44 f φ_m N, derived from Faraday's law with sinusoidal flux (φ_m = maximum flux, N = turns).
- **Voltage transformation ratio** k = V₂/V₁ = N₂/N₁; step-up if k > 1, step-down if k < 1.

## Ideal transformer, tests and losses
- An **ideal transformer** has no winding resistance, no leakage flux, no core loss and infinite permeability: V₁/V₂ = N₁/N₂ and I₁/I₂ = N₂/N₁ (power is conserved).
- **Open-circuit test** (secondary open, rated voltage on primary) gives core loss and magnetising current; **short-circuit test** (secondary shorted, reduced voltage) gives copper loss and leakage impedance.
- **Losses:** core (hysteresis and eddy current, constant with load) and copper (I²R, varies with load). Efficiency η = output/(output + losses), maximum when copper loss equals core loss.

## Quick self-check
1. Write the DC machine EMF equation. - E = PφNZ/(60A).
2. What is back EMF and why is it important? - The induced EMF opposing the supply; it sets the armature current.
3. Which transformer test gives core loss? - The open-circuit test.
