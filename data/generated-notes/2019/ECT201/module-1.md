# SOLID STATE DEVICES (ECT201) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module reviews the physics underpinning all semiconductor devices: equilibrium statistics, excess-carrier behaviour and the transport mechanisms of drift and diffusion. It builds the equations (Poisson, continuity, current density) used in later modules.

## Equilibrium carriers, effective mass and Fermi level
- Effective mass m*: the mass a carrier appears to have in response to a force, accounting for the periodic lattice potential; holes have a different m* than electrons.
- Density of states: g_C(E) ∝ √(E − E_C) in the conduction band, with effective densities N_C = 2(2πm_n*kT/h²)^(3/2) and N_V = 2(2πm_p*kT/h²)^(3/2).
- Equilibrium concentrations: n₀ = N_C e^(−(E_C − E_F)/kT), p₀ = N_V e^(−(E_F − E_V)/kT), and n₀p₀ = n_i².
- The Fermi level E_F is constant at equilibrium; in intrinsic material it lies near mid-gap.

## Excess carriers and quasi-Fermi levels
- Generation creates electron–hole pairs (thermal or optical); recombination annihilates them (band-to-band, SRH through traps, Auger).
- For low-level injection Δn = Δp, and the recombination rate is ≈ Δn/τ, where τ is the carrier lifetime.
- Quasi-Fermi levels F_n and F_p replace the single E_F out of equilibrium: n = n_i e^((F_n − E_i)/kT), p = n_i e^((E_i − F_p)/kT).
- Example: under illumination F_n shifts toward the conduction band and F_p toward the valence band, so np > n_i².

## Drift, conductivity, mobility and Hall effect
- Drift velocity v_d = μE; current densities J_n = q n μ_n E and J_p = q p μ_p E; conductivity σ = q(nμ_n + pμ_p).
- Mobility falls with temperature (lattice scattering, ~T^(−3/2)) and with doping (ionized-impurity scattering).
- Hall effect: a magnetic field B perpendicular to the current creates a transverse field E_H. The Hall coefficient R_H = E_y/(J_x B) = ±1/(nq) (its sign gives the carrier type), and the Hall voltage for a slab of thickness t is V_H = B I/(q n t).

## Diffusion and the fundamental equations
- Diffusion current: J_n = q D_n dn/dx, J_p = −q D_p dp/dx.
- Einstein relation: D/μ = kT/q ≈ 25.9 mV at 300 K.
- Poisson equation: d²ψ/dx² = −ρ/ε = −q(p − n + N_D⁺ − N_A⁻)/ε.
- Continuity: ∂n/∂t = (1/q) dJ_n/dx − Δn/τ_n + G_n (analogous for holes).
- Total current: J_n = q n μ_n E + q D_n dn/dx, and J = J_n + J_p.
- Diffusion length L = √(Dτ).
- The gradient of the quasi-Fermi level drives current: J_n = q n μ_n dF_n/dx, which is zero when F_n is flat.
**Exam tip:** the Einstein relation and the continuity equation are frequent 9-mark derivations; watch the sign conventions for hole diffusion current.

## Quick self-check
1. State the Einstein relation. - D/μ = kT/q (≈25.9 mV at 300 K).
2. What do the quasi-Fermi levels represent? - Separate electron and hole electrochemical potentials when the system is out of equilibrium (np ≠ n_i²).
3. What is the Hall coefficient of an n-type semiconductor? - R_H = −1/(nq); its sign identifies the carrier type.
