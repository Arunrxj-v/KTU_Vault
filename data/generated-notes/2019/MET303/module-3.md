# THERMAL ENGINEERING (MET303) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview

This module moves to internal combustion engines: air-standard cycles (Otto, Diesel, Dual and Atkinson), the comparison of ideal and actual engine cycles, supercharging and turbocharging, and engine testing with the associated performance parameters and tests. Simple numerical problems on engine performance are included.

## Air-Standard Cycles

Air-standard analysis assumes a fixed mass of air as a perfect gas, a closed cycle, reversible processes and no change of state. Heat addition replaces combustion.

- **Otto cycle** (constant-volume heat addition): η = 1 - 1/r^(γ-1), where r is the compression ratio.
- **Diesel cycle** (constant-pressure heat addition): η = 1 - (1/r^(γ-1)) · [(ρ^γ - 1)/(γ(ρ - 1))], where ρ is the cut-off ratio.
- **Dual cycle** (mixed heat addition at constant volume then constant pressure): η = 1 - (1/r^(γ-1)) · [(λρ^γ - 1)/((λ - 1) + γλ(ρ - 1))], where λ is the pressure ratio.
- **Atkinson cycle:** the expansion stroke is longer than the compression stroke (over-expansion), giving higher thermal efficiency than Otto; it is used in hybrid engines with complex linkage or crank arrangements.

**Exam tip:** For the same compression ratio the Otto efficiency is higher than the Diesel efficiency; for the same maximum pressure and temperature, the Diesel cycle is more efficient.

## Ideal versus Actual Engine Cycles

The actual cycle deviates from the air-standard cycle because of: variable specific heats, finite combustion time and incomplete combustion, heat losses to walls, valve timing (overlap, early exhaust opening), pumping losses, friction, exhaust blowdown, and chemical dissociation at high temperature.

**Supercharging** raises the inlet air density with a blower to increase the mass of air per cycle and hence power. **Turbocharging** uses an exhaust-driven turbine to drive the compressor; an intercooler is often added. Boost pressures are limited by knock in SI engines and by thermal and mechanical stresses in both types.

## Engine Testing and Performance

- Torque T is measured with a dynamometer (rope brake, Prony brake, hydraulic, eddy-current or electric).
- Brake power: **BHP = 2πNT/60 = Tω**.
- Indicated power (IHP) is obtained from indicator diagrams; friction power FHP = IHP - BHP; **mechanical efficiency = BHP/IHP**.
- Brake thermal efficiency = BP/(m_f × CV); indicated thermal efficiency = IP/(m_f × CV).
- **Specific fuel consumption:** BSFC = m_f/BP; ISFC = m_f/IP.
- **Mean effective pressure** = work per cycle / swept volume; correspondingly IMEP and BMEP.

Tests:
- **Morse test** (multi-cylinder): cut out one cylinder at a time at constant speed and measure the change in brake power; IHP of a cylinder = BHP(all) - BHP(with that cylinder cut).
- **Heat balance test:** partition the heat input into useful work, cooling water, exhaust gases and unaccounted losses.
- **Retardation test:** with a known moment of inertia, measure angular deceleration to estimate friction power: FHP = Iω(dω/dt).

**Exam tip:** Morse test assumes constant speed and load readjustment after each cylinder is cut - state that assumption.

## Quick self-check

1. Give the Otto cycle efficiency formula. - η = 1 - 1/r^(γ-1).
2. Define BMEP. - Brake work per cycle divided by swept (displacement) volume.
3. Why does turbocharging increase power? - Higher inlet air density allows more air and fuel per cycle.
