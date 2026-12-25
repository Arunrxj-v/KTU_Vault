# Nanoelectronics (ECT292) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces quantum transport in nanoscale devices: an atomistic view of resistance, the quantum of conductance, Coulomb blockade, the Schrödinger equation solved by finite differences, band structure and subbands, density of states, and the transition from ballistic to diffusive transport with the Landauer formulas.

## Atomistic view of electrical resistance
Electrons flow when an energy level lies between the source and drain electrochemical potentials (μ_S > μ_D). The energy-level diagram shows the channel level tilted by the bias.

- The quantum of conductance: G0 = 2e²/h ≈ 77.5 μS (resistance h/2e² ≈ 12.9 kΩ).
- A perfect single-mode conductor has conductance G0, not infinite conductance.
- Coulomb blockade: charging energy e²/2C can block single-electron flow in small capacitors at low temperature.
- Towards Ohm's law: in long diffusive wires many modes and scattering give G = G0 M T, reducing to the classical G = σA/L.

**Exam tip:** Conductance adds in parallel: G = G0 Σ T_i over modes.

## Schrödinger equation and finite differences
The time-independent Schrödinger equation: −(ħ²/2m) d²ψ/dx² + Vψ = Eψ.

Finite differences discretise x into points spaced Δ:
−(ħ²/2mΔ²)(ψ_{i+1} − 2ψ_i + ψ_{i−1}) + V_i ψ_i = E ψ_i

This becomes a matrix eigenvalue problem [H]{ψ} = E{ψ}.

Particle in a box (width L, infinite walls): E_n = n²π²ħ²/(2mL²), ψ_n = √(2/L) sin(nπx/L). A finite-difference solution reproduces these levels approximately, improving as Δ decreases.

## Band structure and subbands
Band structure arises from a periodic potential, giving allowed bands and gaps. In 1-D, E(k) is plotted and, with a basis, generalised to multiple atoms per cell. The 2-D example shows energy contours.

**Subbands:** Confinement in a well, wire, or dot quantises transverse motion, creating subbands; each subband is a 1-D or 2-D mode. Quantum wells (2-D), wires (1-D), dots (0-D), graphene (linear E–k near K points) and carbon nanotubes (band gap depends on chirality).

## Density of states (DOS)
D(E) counts available states per unit energy:
- 3-D: ∝ √E
- 2-D: constant per subband
- 1-D: ∝ 1/√E
- 0-D: delta functions

**Minimum resistance of a wire:** even a ballistic wire has resistance ~h/2e² per mode; the number of modes at the Fermi level sets the conductance.

**Exam tip:** For a 1-D wire, D(E) = (1/πħ)√(2m*/E), diverging at the bottom of each subband.

## Ballistic to diffusive transport
- Ballistic: no scattering, the length is shorter than the mean free path.
- Diffusive: many scatterings, Ohm's law applies.
- Transmission T is the fraction of incident modes that cross the channel.

Landauer formula: G = (2e²/h) T (for one mode), generalised G = (2e²/h) Σ T_i.

Landauer–Büttiker extends this to multi-terminal devices with S-matrix relations between currents and chemical potentials. Conductance is thus determined by transmission, not by a classical resistance of the material alone.

## Quick self-check
1. What is G0? The conductance quantum 2e²/h ≈ 77.5 μS.
2. Ground-state energy of a particle in a box? E1 = π²ħ²/(2mL²).
3. What does T represent in the Landauer formula? The transmission probability summed over modes.
