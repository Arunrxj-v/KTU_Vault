# HEAT AND MASS TRANSFER (MET302) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces mass transfer: Fick's law, diffusion coefficients, steady diffusion in stationary and moving media, diffusion through membranes, convective mass transfer and its analogy with heat transfer. It closes with a descriptive treatment of cooling of electronic equipment and battery cooling.

## Introduction and Fick's law
Mass transfer is the transport of a species because of a concentration gradient (or bulk motion). The molar concentration is `C = n/V`, and the mass fraction is `wA = rhoA/rho`.
**Fick's law** for a stationary medium:
`JA = -DAB * dCA/dx`, where `JA` is the molar diffusion flux (mol/m2s) and `DAB` the binary diffusion coefficient (m2/s).
**Exam tip:** Fick's law is mathematically identical to Fourier's law - replace `T` by `C` and `k` by `D`.

## Diffusion coefficient
`DAB` depends on the pair of species, temperature and pressure:
- Gases: `D` increases strongly with `T` (roughly `T^1.5` or `T^1.75`) and decreases with pressure (`D ~ 1/P`); typical value `1e-5 m2/s`.
- Liquids: much smaller (`1e-9 m2/s`), falling as viscosity rises (Stokes-Einstein: `D = kT/(6*pi*mu*r)`).
- Solids: smallest of all, strongly dependent on structure.

**Exam tip:** Remember the order of magnitude: gas > liquid > solid.

## Steady-state diffusion in a stationary medium
For a plane layer of thickness `L` with constant `D`:
`NA = DAB*(CA1 - CA2)/L`, and the concentration profile is linear.

If species B is stagnant and insoluble, there is bulk flow (Stefan flow), and for an ideal gas:
`NA = (DAB*P/(R*T*L)) * ln((1 - yA2)/(1 - yA1))`.

For diffusion through a plane membrane separating two concentrations:
`NA = DAB*K*(CA1 - CA2)/L`, where `K` is the partition coefficient. This is the basis of dialysis and gas separation.

**Exam tip:** Distinguish `JA` (diffusion only) from `NA` (total molar flux, including bulk flow).

## Diffusion in a moving medium
With a bulk velocity, the total flux is the diffusion flux plus a convective term:
`NA = -DAB*dCA/dx + yA*(NA + NB)`, where `yA = CA/C` is the mole fraction.
If `NB = 0`, then `NA = -DAB*dCA/dx / (1 - yA)`, which recovers the Stefan-diffusion result.
**Exam tip:** The sign convention matters: a positive `N` is in the direction of increasing x.

## Convective mass transfer
When a species moves between a fluid and a surface, `NA = hm*(CA,s - CA,inf)`, with `hm` in m/s.
- `Sh = hm*L/D` (Sherwood number, mass-transfer analogue of Nusselt)
- `Sc = nu/D` (Schmidt number, analogue of Prandtl)
- `Le = alpha/D = Sc/Pr` (Lewis number)

The Chilton-Colburn analogy gives `jH = jD`, with `jD = Sh/(Re*Sc^(1/3))`. Typical correlations:
- Fully developed turbulent pipe: `Sh = 0.023 Re^0.8 Sc^(1/3)`
- Laminar flat plate: `Sh = 0.664 Re^0.5 Sc^(1/3)`

**Exam tip:** Use the heat-mass analogy to convert a known `Nu` correlation into a `Sh` correlation by swapping `Pr` for `Sc`.

## Cooling of electronic equipment
Electronic components generate heat that must be removed to keep the junction below its maximum temperature. The need grows with miniaturisation and power density. Methods include:
- **Air cooling:** natural convection with heat sinks, or forced air.
- **Liquid cooling:** cold plates, direct immersion, microchannels - much higher capacity.
- **Phase-change cooling:** heat pipes, vapour chambers, thermosyphons and PCMs.
- **Thermoelectric coolers** for spot cooling.

Influencing factors: power dissipation, allowable junction temperature, ambient temperature, thermal resistance from junction to ambient, and reliability constraints. The system is analysed as a thermal-resistance network from junction to case to heat sink to ambient.

## Electric battery cooling
Batteries (especially lithium-ion) must be kept within a narrow temperature window and with low cell-to-cell variation to avoid capacity loss, ageing and thermal runaway.
- **PCM cooling:** latent heat absorption with fins or graphite to overcome low conductivity.
- **Fin cooling:** extended area to air; simple but limited.
- **Air cooling:** inexpensive and simple, low heat capacity.
- **Liquid cooling:** pumped coolant through cold plates or channels; best performance but adds complexity and mass.
- **Heat pipes:** passive, high effective conductivity.

Influencing factors are the charge/discharge rate (C-rate), ambient temperature, pack geometry and the risk of thermal runaway propagation.

## Quick self-check
1. State Fick's law and its units. Answer: `JA = -D dCA/dx`, mol/m2s, with `D` in m2/s.
2. Define the Sherwood and Schmidt numbers. Answer: `Sh = hm*L/D`; `Sc = nu/D`.
3. Name three methods used to cool lithium-ion battery packs. Answer: Air cooling, liquid cooling and phase-change materials (PCM), along with fins and heat pipes.
