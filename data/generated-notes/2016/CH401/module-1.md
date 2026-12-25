# Transport Phenomena in Processes (CH401) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module introduces transport phenomena as the study of how momentum, energy and mass move through a medium under the influence of gradients, and shows how one mathematical framework describes all three. It states the three fundamental flux laws, fixes unit conventions, and treats steady one-dimensional molecular transport as a set of resistances in series.

## Scope of transport phenomena
Transport phenomena deals with the rates of exchange of momentum, heat and mass within a system or between a system and its surroundings. The driving force is always a gradient: a velocity gradient, a temperature gradient, or a concentration gradient. The subject has a common structure - conservation laws plus a constitutive flux law - which is why the same equations recur with different variables.

- Three transported quantities: momentum, energy (heat), and mass.
- Three corresponding fields: fluid dynamics, heat transfer, mass transfer.
- Two levels of description: molecular (diffusion-like) transport and convective (bulk-flow) transport.

## The three fundamental flux laws
**Newton's law of viscosity:** τ_yx = -μ (dv_x/dy). Momentum flux is proportional to the negative velocity gradient, with dynamic viscosity μ (Pa·s).

**Fourier's law of heat conduction:** q_y = -k (dT/dy). Heat flux is proportional to the negative temperature gradient, with thermal conductivity k (W/m·K).

**Fick's law of diffusion:** J_Ay = -D_AB (dc_A/dy). The molar flux of species A is proportional to the negative concentration gradient, with diffusivity D_AB (m²/s).

**Exam tip:** memorise the three laws as "flux = -(transport property) × gradient"; this lets you map any derivation from one field onto the other two.

Each law also appears with a turbulent or effective coefficient: eddy viscosity, eddy diffusivity, and combined molecular-plus-eddy values.

## Flux, gradient and unit conventions
A flux is a quantity per unit area per unit time. Momentum flux (kg/(m·s²)) is numerically equal to a shear stress (N/m² = Pa), which is why τ is used for both. Heat flux is W/m²; molar flux is mol/(m²·s).

- Mass basis vs molar basis: Fick's law can be written with mass concentration ρ_A and mass diffusivity, or molar concentration c_A and D_AB; be consistent.
- Molar average velocity: J_A = c_A (u_A - u), where u is the molar average velocity; the diffusive flux is measured relative to the bulk motion.
- Sign convention: flux is positive in the direction of increasing y, so the minus sign makes it flow down the gradient.

**Exam tip:** check units in every balance; a wrong sign or a missing area factor is the most common error.

## Steady molecular transport and resistances in series
For a plane slab of thickness L with constant properties and no generation, each flux law gives a linear profile and a constant flux:

- Momentum: τ = μ (v_0 - v_L)/L
- Heat: q = k (T_0 - T_L)/L = ΔT / (L/kA)
- Mass: N_A = D_AB (c_A0 - c_AL)/L = Δc_A / (L/D_AB A)

The group L/kA is a thermal resistance, L/(D_AB A) a diffusion resistance, and L/(μA) the momentum analogue. For composite layers, resistances add like electrical resistances: R_total = Σ R_i, and flux = driving force / R_total.

A tiny example: two walls in series with L1/k1 = 0.1 and L2/k2 = 0.3 K·m²/W give a total resistance of 0.4; a 20 K difference then gives q = 50 W/m².

**Exam tip:** resistances in series add; resistances in parallel add reciprocals. Most numerical problems reduce to this.

## Quick self-check
1. **Write the three fundamental flux laws and name each transport property.** Answer: τ = -μ dv/dy, q = -k dT/dy, J_A = -D_AB dc_A/dy, with μ, k and D_AB.
2. **Why is momentum flux numerically equal to shear stress?** Answer: both are force per unit area; momentum flux has units kg/(m·s²) = N/m².
3. **Two slabs with resistances 0.2 and 0.5 K·m²/W carry a 14 K difference - what is the heat flux?** Answer: q = 14 / 0.7 = 20 W/m².
