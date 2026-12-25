# Thermodynamics (ME205) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module develops the first law of thermodynamics for closed and open systems: the nature of work and heat, enthalpy and specific heats, the mass and energy balances of steady flow, and the limitations that motivate the second law.

## Energy, work and P·dV work
- **Work** is energy transferred by a force acting through a distance: W = ∫ F dx. It is a path function, counted positive when done by the system (expansion).
- **P·dV (displacement) work** for a quasi-static process: W = ∫₁² p dV.
- For an isobaric process W = p(V₂ - V₁); isochoric, W = 0; isothermal ideal gas, W = mRT ln(V₂/V₁); polytropic pV^n = C, W = (p₂V₂ - p₁V₁)/(1 - n) for n ≠ 1.
- On a p-V diagram the work is the area under the process curve.
- Units: 1 kJ = 10³ J; specific work in kJ/kg.

## Other types of work, free expansion, heat and heat capacity
- Other work modes: shaft work (W = 2πNτ or ∫τ dθ), spring work (∫kx dx), electrical work (∫V I dt), surface work (∫σ dA).
- **Free expansion work:** a gas expands into a vacuum against no resistance, so W = 0 (in an insulated free expansion Q = 0 as well).
- **Heat** Q is energy transfer due to a temperature difference; keep one sign convention consistently (engineering texts often count heat into the system as positive).
- **Heat capacity:** C = dQ/dT; specific heat c = dQ/(m dT). For an ideal gas, c_p - c_v = R.

## Joule's experiment and the first law
- Joule's paddle-wheel experiment showed that a given amount of work produces a definite temperature rise - work and heat are both energy transfers and are interchangeable.
- **First law** (energy conservation) for a closed system over a process: Q - W = ΔU = U₂ - U₁ (Q in, W out), or in differential form δQ - δW = dU.
- It introduces the property internal energy U and rules out perpetual motion of the first kind.

## First law for non-flow processes; enthalpy; specific heats; PMM1
- Closed system: Q = ΔU + W (Q in, W out).
- **Enthalpy** H = U + pV, and h = u + pv.
- Constant volume: Q = ΔU = m c_v ΔT (ideal gas). Constant pressure: Q = ΔH = m c_p ΔT.
- For an ideal gas Δu = c_v ΔT, Δh = c_p ΔT, γ = c_p/c_v and R = c_p - c_v.
- **PMM1** (perpetual motion machine of the first kind) would produce work without energy input; the first law forbids it.

## First law for flow processes; mass and energy balance
For a steady-flow control volume with one inlet (1) and one exit (2):
- Mass balance: ṁ = ρ₁A₁V₁ = ρ₂A₂V₂.
- Energy per unit mass: q - w = (h₂ - h₁) + (V₂² - V₁²)/2 + g(z₂ - z₁), where w is shaft work per unit mass.
- Applications: nozzles and diffusers (q ≈ 0, w = 0), turbines (work out), compressors (work in), heat exchangers (w = 0), throttling valves (q ≈ 0, w ≈ 0, h ≈ constant).

## Limitations of the first law
- The first law says nothing about the direction of a process: it permits heat to flow from cold to hot, or a room to warm a cup of water.
- It does not distinguish reversible from irreversible processes, nor the quality of energy.
- These gaps motivate the second law and entropy.

## Quick self-check
1. What is the work for an isochoric process? - Zero.
2. Is enthalpy a property? - Yes: H = U + pV combines properties.
3. Why is a throttling process approximately isenthalpic? - q ≈ 0 and w ≈ 0 with negligible kinetic and potential changes, so h₂ ≈ h₁.
