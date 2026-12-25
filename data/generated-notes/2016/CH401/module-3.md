# Transport Phenomena in Processes (CH401) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module applies the transport framework to energy: shell energy balances, conduction in common geometries, convective heat-transfer coefficients, radiation, and the overall coefficient used to design heat exchangers. The emphasis is on setting up balances and choosing the right resistance.

## Shell energy balance and conduction
The energy balance for a thin shell is: rate of heat in - rate out + generation = accumulation. With Fourier's law inserted, the steady one-dimensional forms are:

- Plane wall: d²T/dx² = 0 → linear profile, q = k ΔT / L.
- Cylinder (radial): (1/r) d/dr (r dT/dr) = 0 → T = A ln r + B, and q = 2πkL ΔT / ln(r₂/r₁).
- Sphere: T = A/r + B, and q = 4πk ΔT / (1/r₁ - 1/r₂).

With uniform generation q''' (e.g. electrical heating), a plane wall gives a parabolic profile with T_max at the centre.

**Exam tip:** cylindrical and spherical resistances are ln(r₂/r₁)/(2πkL) and (1/r₁ - 1/r₂)/(4πk). They add in series just like plane-wall resistances.

## Fins and extended surfaces
A fin increases the heat-transfer area at the cost of conduction along the fin. For a uniform cross-section fin with constant h, the energy balance gives d²θ/dx² - m²θ = 0, where θ = T - T_∞ and m² = hP/(kA_c).

- Long-fin solution: θ/θ₀ = e^(-mx).
- Fin efficiency η_f = (tanh mL)/mL for an insulated-tip rectangular fin.
- Fin effectiveness ε_f = heat transferred with fin / heat transferred without fin; a fin is worthwhile when ε_f > 2.

## Convective heat transfer
Convection combines conduction at the wall with bulk fluid motion. The rate law is Newton's law of cooling: q = h (T_s - T_∞), where h is the convective coefficient (W/m²·K).

- Forced convection depends on Re and Pr; e.g. turbulent flow in a tube: Nu = 0.023 Re^0.8 Pr^0.33 (Dittus-Boelter), with Nu = hD/k and Pr = μc_p/k.
- Natural (free) convection is driven by buoyancy and depends on Gr = gβΔT L³/ν² and Pr, often combined as Ra = Gr·Pr.
- The thermal boundary layer is the heat-transfer analogue of the velocity boundary layer.

**Exam tip:** h is not a material property - it depends on the flow, geometry and fluid. Know the dimensionless groups rather than memorising every correlation.

## Radiation heat transfer
Radiation needs no medium. The Stefan-Boltzmann law for a black body is E_b = σT⁴, with σ = 5.67 × 10⁻⁸ W/(m²·K⁴).

- For a grey surface: E = εσT⁴, with emissivity 0 ≤ ε ≤ 1.
- Net exchange between a small surface and large surroundings: q = εσA(T_s⁴ - T_sur⁴).
- Radiation becomes dominant at high temperature because of the T⁴ dependence.
- A radiation heat-transfer coefficient h_r can linearise the exchange: q = h_r A (T_s - T_sur).

## Overall heat-transfer coefficient and heat exchangers
Resistances (convection inside, wall conduction, convection outside, and fouling) combine as:

1/(UA) = 1/(h_i A_i) + R_fi/A_i + ln(r₂/r₁)/(2πkL) + R_fo/A_o + 1/(h_o A_o)

For a heat exchanger, q = UA ΔT_lm, where ΔT_lm = (ΔT₁ - ΔT₂)/ln(ΔT₁/ΔT₂) for counter-current or parallel flow. The number of transfer units method uses NTU = UA/C_min and the effectiveness ε = q/q_max.

**Exam tip:** the temperature-difference correction factor F applies to multipass and cross-flow exchangers: q = U A F ΔT_lm.

## Quick self-check
1. **What is the thermal resistance of a cylindrical shell?** Answer: ln(r₂/r₁)/(2πkL).
2. **Define the fin efficiency.** Answer: actual heat lost by the fin divided by the heat lost if the whole fin were at the base temperature.
3. **Why does radiation matter more at high temperature?** Answer: emitted power scales as T⁴, so it grows much faster than convection or conduction.
