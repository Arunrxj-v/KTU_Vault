# Thermodynamics (MR307) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module develops the First Law of Thermodynamics from work and heat as energy transfers. It applies the law to non-flow and flow processes, defines enthalpy and specific heats, and introduces the steady-flow energy equation and the limitations of the First Law.

## Work and heat transfer
Work is energy transferred by a force acting through a distance - for a moving boundary, W = ∫p dV. Other forms include shaft work, spring work, electrical work and work in stretching a wire. Heat is energy transferred because of a temperature difference, e.g. Q = mcΔT for solids and liquids. Sign convention: work done by the system and heat added to the system are positive. Both are path functions, not properties.

## p-dV work and other types of work
For a quasi-static process W = ∫₁² p dV. Common paths:
- Isochoric (V constant): W = 0
- Isobaric (p constant): W = p(V2 − V1)
- Isothermal (T constant, ideal gas): W = mRT ln(V2/V1)
- Adiabatic (ideal gas, pV^k = C): W = (p1V1 − p2V2)/(k − 1)
- Polytropic (pV^n = C, n ≠ 1): W = (p1V1 − p2V2)/(n − 1)

Free expansion (unresisted expansion into an evacuated chamber) does no work, W = 0.

## Heat capacity and Joule's experiment
Heat capacity C = Q/ΔT and specific heat c = C/m. For gases cp − cv = R (Mayor's relation) and γ = cp/cv. Joule's paddle-wheel experiment showed that a given amount of work always produces the same temperature rise, establishing the mechanical equivalent of heat and the equivalence of heat and work as energy transfers.

## First law of thermodynamics
The First Law states that energy is conserved. For a closed system Q − W = ΔU = m(u2 − u1), or in rate form Q̇ − Ẇ = dE/dt. For a cycle ∮Q = ∮W. Enthalpy is defined as H = U + pV (h = u + pv) and is useful for flow processes. The specific heats are cv = (∂u/∂T)v and cp = (∂h/∂T)p.

## First law for non-flow processes
For a closed system Q = ΔU + W. Example: constant-pressure heating of an ideal gas gives Q = m cp ΔT and W = mRΔT. For an adiabatic closed process, W = −ΔU.

## PMM1
A perpetual motion machine of the first kind (PMM1) would create energy from nothing or produce work with no energy input. The First Law forbids it - no machine can have an efficiency above 100%.

## First law applied to flow processes
For steady flow with negligible kinetic and potential energy changes: Q − W = m(h2 − h1). More generally Q − W = m[(h2 − h1) + (V2² − V1²)/2 + g(z2 − z1)]. Examples: a nozzle (Q = W = 0, so h1 = h2 + V2²/2 - velocity rises as enthalpy falls), a turbine (W = m(h1 − h2)), a compressor (W = m(h2 − h1)) and a throttling valve (h1 = h2).

## Limitations of the First Law
The First Law says nothing about the direction of a process. It does not forbid a cup of coffee warming itself while the surroundings cool, nor does it predict the efficiency limit of a heat engine. These require the Second Law.

## Quick self-check
1. What is the First Law for a closed system? - Q − W = ΔU.
2. Why is enthalpy useful in flow processes? - The steady-flow equation naturally groups u + pv because flow work crosses the boundary.
3. What is PMM1? - A machine producing work with no energy input, forbidden by the First Law.
