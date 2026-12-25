# Transport Phenomena in Processes (CH401) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module ties momentum, heat and mass transport together through dimensionless groups and the transfer analogies, then applies the unified picture to process equipment such as packed beds, driers, absorbers and reactors. It also reviews how to choose a model and check its assumptions.

## Dimensionless groups
Dimensionless numbers compare the various terms in the transport equations.

- **Reynolds number** Re = ρvL/μ: inertia / viscosity (momentum transport).
- **Prandtl number** Pr = μc_p/k = ν/α: momentum diffusivity / thermal diffusivity.
- **Schmidt number** Sc = ν/D: momentum diffusivity / mass diffusivity.
- **Nusselt number** Nu = hL/k: convective / conductive heat transfer.
- **Sherwood number** Sh = k_c L/D: convective / diffusive mass transfer.
- **Péclet number** Pe = Re·Pr (heat) or Re·Sc (mass): convection / diffusion.
- **Grashof number** Gr = gβΔT L³/ν²: buoyancy / viscous force.

**Exam tip:** Pr and Sc both compare momentum transport with another transport; when Pr = Sc = 1, the velocity, thermal and concentration profiles are identical.

## Analogies between momentum, heat and mass transfer
Because the governing equations have the same form, the transfer coefficients can be related by analogy.

- **Reynolds analogy:** for Pr = 1, f/2 = St_h = h/(ρc_pv), relating friction factor to heat transfer.
- **Chilton-Colburn j-factor analogy:** j_H = St_h Pr^(2/3) = f/2 and j_D = St_m Sc^(2/3) = f/2, valid over a wide range of Pr and Sc. Here St_h = Nu/(Re·Pr) and St_m = Sh/(Re·Sc).
- The mass-heat analogue gives j_D ≈ j_H, so a heat-transfer correlation can be converted into a mass-transfer correlation (and vice versa).

These analogies are powerful for estimating an unknown mass-transfer coefficient from a measured friction factor or heat-transfer coefficient.

## Momentum-heat-mass coupling in practice
In simultaneous transfer, the fluxes interact:

- High mass-transfer rates can alter the velocity profile (blowing or suction at a surface).
- Evaporative cooling couples mass transfer out of a surface with the heat balance at that surface: q = N_A λ + h (T_s - T_∞), where λ is the latent heat.
- In drying, heat flows to the surface while moisture diffuses out; the wet-bulb temperature is set by the balance of these two rates.

**Exam tip:** write the surface energy balance before attempting any coupled problem: heat conducted to the surface = latent heat carried away by evaporation.

## Applications to process equipment
- **Packed beds:** Ergun equation combines viscous and inertial resistance: Δp/L = 150 μ(1-ε)²v/(ε³d_p²) + 1.75 ρ(1-ε)v²/(ε³d_p). Mass and heat transfer in packed beds use j-factors based on particle Reynolds number.
- **Absorption columns:** interfacial mass transfer with overall coefficients, Henry's law equilibrium, and height of a transfer unit HTU = G/K_y a.
- **Heat exchangers and reactors:** overall coefficients and plug-flow or back-mix models decide conversion and temperature profiles.
- **Drying and humidification:** simultaneous heat and mass transfer at gas-liquid interfaces.

## Modelling strategy and assumptions check
A sound transport analysis follows a repeatable path:

1. Define the control volume and the quantity being transported.
2. State assumptions: steady/unsteady, one-dimensional, constant properties, laminar/turbulent, reaction or not.
3. Write the conservation balance and insert the flux law.
4. Solve, apply boundary conditions, and check the result dimensionally and with limiting cases.
5. Compare with experiment or correlations and refine the model if needed.

Common pitfalls: ignoring a second mechanism (radiation, natural convection), using a correlation outside its Re/Pr range, and mixing mass and molar units.

## Quick self-check
1. **What does the Chilton-Colburn analogy state?** Answer: j_H = j_D = f/2, linking heat, mass and momentum transfer through the friction factor.
2. **Which dimensionless group compares momentum and mass diffusivity?** Answer: the Schmidt number, Sc = ν/D.
3. **Write the energy balance at an evaporating surface.** Answer: heat arriving = latent heat carried by the vapour plus sensible heat, q = N_A λ + h(T_s - T_∞).
