# Nanoelectronics (EC402) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module develops the quantum-mechanical picture of electron transport, from the atomistic origin of resistance to the Landauer description of ballistic and diffusive conductors. It also introduces the Schrödinger equation, band structure, subbands and density of states as the tools needed to understand nanoscale devices.

## Atomistic view of electrical resistance
- Electrons occupy discrete energy levels; current flows when filled states on one side face empty states on the other at the same energy.
- The quantum of conductance is G_0 = 2e²/h ≈ 77.5 μS, i.e. a resistance of about 12.9 kΩ for one perfect mode.
- A potential profile shifts the energy levels along the conductor; Coulomb blockade blocks transport when the charging energy exceeds thermal energy.
- Ohm's law emerges as the average behaviour of many modes with scattering.

## Schrödinger equation and finite differences
The time-independent Schrödinger equation is

−(ħ²/2m) d²ψ/dx² + V(x)ψ = Eψ

Discretising x with spacing a turns the second derivative into (ψ_{i+1} − 2ψ_i + ψ_{i−1})/a², giving a matrix eigenvalue problem Hψ = Eψ solved numerically.

Example - particle in a box of width L with infinite walls:
E_n = n²π²ħ²/(2mL²), ψ_n = sqrt(2/L) sin(nπx/L).

## Band structure, subbands and density of states
- In a crystal, allowed energies form bands E(k); one-dimensional examples give parabolic dispersion, a general result is obtained by expanding on a basis, and two-dimensional examples give subbands.
- Confinement in one, two or three directions creates quantum wells, wires and dots; graphene has a linear (Dirac) dispersion and carbon nanotubes have one-dimensional subbands.
- The density of states D(E) is proportional to sqrt(E) in 3-D, constant in 2-D, proportional to 1/sqrt(E) in 1-D, and a set of delta functions in 0-D.
- The minimum resistance of a wire is about h/2e² per mode.

## Ballistic to diffusive transport
- **Ballistic transport:** no scattering, transmission T = 1 per mode; the current is limited by the contacts.
- **Diffusive transport:** many scattering events, described by drift-diffusion, with conductance G = σA/L.
- **Landauer formula:** G = (2e²/h) T, where T is the total transmission probability.
- **Landauer-Büttiker formula** extends this to multi-terminal systems: I_i = (2e²/h) Σ_j (T_ji V_i − T_ij V_j), which reproduces terminal voltages in Hall-type measurements.
- Transmission falls with length as exp(−L/ℓ) in the diffusive limit, where ℓ is the mean free path.

**Exam tip:** Remember that in the Landauer picture conductance is set by transmission, not by the bulk conductivity alone.

## Quick self-check
1. What is the conductance quantum? - G_0 = 2e²/h ≈ 77.5 μS.
2. State the Landauer formula. - G = (2e²/h)T.
3. How does the 2-D density of states depend on energy? - It is constant, independent of energy.
