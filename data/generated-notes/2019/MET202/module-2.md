# Engineering Thermodynamics (MET202) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module develops the first law of thermodynamics for closed systems and control volumes, covers moving-boundary work, enthalpy and specific heats, the steady-flow energy equation and its standard devices, and the efficiency measures of heat engines, refrigerators and heat pumps.

## First law of thermodynamics
- Energy is conserved: energy in - energy out = change of energy stored in the system.
- For a cycle: ∮δQ = ∮δW.
- For a closed process: Q - W = ΔU when kinetic and potential energy changes are negligible.
- Sign convention: Q positive into the system, W positive out of the system.
**Exam tip:** The first law is a balance, not a "heat equals work" identity - internal energy changes must be included.

## Moving-boundary work
- General: W_b = ∫₁² p dV.
- Constant pressure: W = p(V2 - V1).
- Isothermal ideal gas: W = mRT ln(V2/V1).
- Polytropic (pV^n = C, n ≠ 1): W = (p2V2 - p1V1)/(1 - n).
**Exam tip:** The area under the process curve on a p-V diagram is the boundary work - sketch it before integrating.

## Enthalpy and specific heats
- Enthalpy: H = U + pV, or h = u + pv; it includes flow work and is natural for open systems.
- cp = (∂h/∂T)_p and cv = (∂u/∂T)_v; for an ideal gas cp - cv = R and γ = cp/cv.
- Ideal gas: Δu = cv ΔT and Δh = cp ΔT.

## Steady-flow energy equation (SFEE)
For a single stream: Q - W = ṁ[(h2 - h1) + (V2² - V1²)/2 + g(z2 - z1)].
- Nozzle/diffuser: Q ≈ W ≈ 0, so h1 + V1²/2 = h2 + V2²/2.
- Throttling valve: h1 = h2 (isenthalpic).
- Mixing chamber: the energy of incoming streams equals the energy of the mixture.
- Turbine/compressor: work from the enthalpy drop/rise, with kinetic terms if large.

## Thermal energy reservoirs, heat engines, refrigerators and heat pumps
- A thermal reservoir supplies or absorbs heat at constant temperature without changing state.
- Heat engine efficiency: η = W_net/Q_in = 1 - Q_out/Q_in.
- Refrigerator COP: COP_R = Q_L/W_net.
- Heat pump COP: COP_HP = Q_H/W_net = COP_R + 1.
**Exam tip:** COP can exceed 1 (it is a benefit/cost ratio), whereas a heat engine efficiency cannot.

## Quick self-check
1. Write the first law for a closed system and a cycle. → Q - W = ΔU; ∮δQ = ∮δW.
2. Give the polytropic boundary-work formula. → W = (p2V2 - p1V1)/(1 - n) for n ≠ 1.
3. How are refrigerator and heat-pump COP related? → COP_HP = COP_R + 1.
