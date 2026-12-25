# Thermal Engineering (ME204) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the air-standard cycles behind reciprocating engines, the differences between ideal and real engine cycles, and engine testing - power, efficiencies, specific fuel consumption, mean effective pressure and the standard tests.

## Air-standard cycles
- Otto cycle (constant-volume heat addition): η = 1 - 1/r^(γ-1), where r is the compression ratio.
- Diesel cycle (constant-pressure heat addition): η = 1 - (1/r^(γ-1))[(ρ^γ - 1)/(γ(ρ - 1))], where ρ is the cut-off ratio.
- Dual cycle: heat added partly at constant volume, partly at constant pressure.
- Atkinson cycle: over-expansion (expansion ratio greater than compression ratio) improves efficiency.
**Exam tip:** For the same compression ratio and heat input, efficiency order is Otto > Dual > Diesel.

## Reciprocating SI and CI engines: ideal versus actual cycles
- The ideal cycle assumes a closed system, reversible adiabatic compression and expansion, and instantaneous heat release.
- The actual engine has finite combustion time, heat loss to the walls, friction, exhaust blowdown and valve timing - all lowering efficiency and power.
- Additional deviations: dissociation at high temperature and variable specific heats.
- Supercharging and turbocharging raise the inlet air density, increasing power; a turbocharger recovers exhaust energy.

## Engine testing and performance
- Brake power: BHP = 2πNT/60 (W), with N in rev/s and T in N·m.
- Indicated power (IHP) comes from the indicator diagram; mechanical efficiency η_m = BHP/IHP.
- Brake thermal efficiency: η_b = BHP/(m_f × CV), where m_f is fuel mass flow and CV the calorific value.
- Specific fuel consumption: SFC = m_f/BHP (kg/kWh).
- Mean effective pressure: mep = W/(V_s × n), with V_s the swept volume and n the number of power strokes per cycle factor (N/2 for a four-stroke).
- Morse test (multi-cylinder): IHP of one cylinder = BHP with all cylinders firing - BHP with that cylinder cut out.
- Heat balance test: Q_fuel = Q_brake + Q_cooling + Q_exhaust + Q_unaccounted.
- Retardation test: friction power from the deceleration of the engine, using the moment of inertia.

## Quick self-check
1. Write the Otto-cycle efficiency. → η = 1 - 1/r^(γ-1).
2. How is mechanical efficiency defined? → η_m = BHP/IHP.
3. What does the Morse test measure? → The indicated power of each cylinder, by cutting out one cylinder at a time.
