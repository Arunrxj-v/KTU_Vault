# THERMODYNAMICS (MRT202) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview

This module treats energy, work and heat as quantities exchanged between a system and its surroundings, and states the first law as their conservation. It applies the law to closed and steady-flow systems, introducing enthalpy and specific heats, and ends with the limits of the first law.

## Energy and Its Forms

- Energy is the capacity to cause change. For a system: E = U + KE + PE.
- Specific energy: e = u + V²/2 + gz (kJ/kg).
- Forms include internal, kinetic, potential, chemical, electrical and nuclear energy.
Specific energy is in kJ/kg.

## Work Transfer and PdV Work

Work is energy transfer associated with a force acting through a distance: W = ∫ F dx. Work done *by* the system is taken positive here.

- **Moving-boundary (PdV) work:** W = ∫ p dV.
- Isobaric: W = p(V₂ - V₁).
- Isochoric: W = 0.
- Isothermal, ideal gas: W = mRT ln(V₂/V₁).
- Polytropic (pVⁿ = C, n ≠ 1): W = (p₂V₂ - p₁V₁)/(1 - n).
- Other work forms: shaft, spring, electrical and wire-stretching work.
- **Free expansion:** gas expands into an evacuated space against no resistance, so W = 0; if insulated, Q = 0 and hence ΔU = 0.

**Exam tip:** Check the sign convention and whether the process is quasi-static before integrating ∫ p dV.

## Heat Transfer and Heat Capacity

- Heat is energy transfer across a boundary because of a temperature difference: Q = m c ΔT.
- Heat capacity C = Q/ΔT; specific heat c = C/m.
- c_v = (∂u/∂T)_v and c_p = (∂h/∂T)_p.
- For an ideal gas: c_p - c_v = R and γ = c_p/c_v.

## Joule's Experiment and the First Law

- Joule's paddle-wheel experiment showed that a fixed amount of work produces the same temperature rise, establishing the mechanical equivalent of heat.
- First law for a cycle: ∮δQ = ∮δW.
- For a closed-system process (neglecting KE and PE): Q - W = ΔU, or δQ - δW = dU.

## First Law for Non-flow Processes, Enthalpy and PMM1

- Constant volume: Q = ΔU.
- Constant pressure: Q = ΔH, where enthalpy H = U + pV.
- Enthalpy h = u + pv is the convenient property for flow processes.
- Ideal gas: ΔU = m c_v ΔT and ΔH = m c_p ΔT.
- **PMM1** (perpetual motion machine of the first kind) would deliver more work than the energy supplied, i.e. create energy. The first law says it cannot exist.

## First Law for Flow Processes

For steady flow of a single stream (ṁ₁ = ṁ₂ = ṁ), the steady flow energy equation is

q - w = (h₂ - h₁) + (V₂² - V₁²)/2 + g(z₂ - z₁)

- Nozzle/diffuser: q = 0, w = 0, so Δh = -Δ(V²/2).
- Turbine: q ≈ 0, work output w = h₁ - h₂.
- Compressor/pump: work input, w is negative in this sign convention.
- Boiler and heat exchanger: w = 0, q = h₂ - h₁.
- Throttling: q = 0, w = 0, KE and PE negligible, so h₁ = h₂.

**Exam tip:** For nozzles and diffusers use the SFEE to convert enthalpy change into velocity change.

## Limitations of the First Law

- It gives no information about the *direction* in which a process occurs (a cup of tea does not spontaneously heat up).
- It does not distinguish the *quality* of energy; work and low-grade heat are treated as equivalent.
- It says nothing about reversibility or about whether a process is feasible.
- These gaps are filled by the second law.

## Quick self-check

1. For an insulated free expansion of an ideal gas, what is ΔT? - Zero: ΔU = 0 and U of an ideal gas depends only on T.
2. Write the steady flow energy equation. - q - w = Δh + Δ(V²/2) + gΔz.
3. Why is PMM1 impossible? - It would deliver more work than the energy supplied, violating the first law.
