# Nanoelectronics (EC402) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module applies quantum mechanics to real devices: tunnelling, heterojunctions and modulation doping, resonant tunnelling, single-electron devices, and spintronics. It connects the transport theory of the previous module to the operating principles of nanoscale components.

## Tunnelling and applications
Solutions of the Schrödinger equation illustrate the three basic cases:
- **Free space:** plane waves ψ = e^{ikx} with E = ħ²k²/2m.
- **Potential well:** bound states with quantised energies.
- **Tunnelling through a barrier:** inside a rectangular barrier of height V_0 the wavefunction decays as exp(−κx) with κ = sqrt(2m(V_0 − E))/ħ, and the transmission is T ≈ exp(−2κa) for E < V_0.

At material interfaces the potential profile is set by band offsets. Applications include tunnel diodes, flash memory, scanning tunnelling microscopy, tunnel FETs, and gate leakage, which is a problem rather than a feature in scaled MOSFETs.

## Heterojunctions and resonant tunnelling
- **Modulation-doped heterojunction:** donors are placed in a wide-bandgap layer, so electrons fall into an adjacent undoped channel with high mobility.
- **SiGe strained heterostructures:** strain adjusts the band offsets.
- **MODFET (HEMT):** a two-dimensional electron gas forms at a heterointerface; the separation of donors from the channel gives very high mobility.
- **Resonant tunnelling:** a double barrier forms a quantum well; transmission peaks at the resonance energies. The resonant tunnelling diode shows negative differential resistance, and the resonant tunnelling transistor adds a control terminal.

**Exam tip:** Sketch the I–V curve of a resonant tunnelling diode and label the negative differential resistance region.

## Single-electron devices
- A nanocapacitor of capacitance C needs a charging energy E_C = e²/2C; Coulomb blockade occurs when E_C >> kT, so no single electron can tunnel until the bias overcomes it.
- **Tunnel junction:** a thin barrier with capacitance and tunnel resistance.
- **Double tunnel junction:** two junctions in series form an island; as bias increases, the I–V curve shows the Coulomb staircase.
- **Single-electron transistor (SET):** the island is also coupled to a gate; current oscillates periodically with gate charge, making the SET an extremely sensitive electrometer.

## Spintronics
- **Spin transport:** electrons carry spin, with a spin diffusion length limited by relaxation.
- **GMR (giant magnetoresistance):** the resistance depends on the relative magnetisation of ferromagnetic layers - used in read heads and MRAM.
- **TMR (tunnel magnetoresistance):** spin-dependent tunnelling through a thin barrier - used in modern MRAM.
- **Spin transistor:** spin injection, gate-controlled precession, and spin detection; the Datta-Das proposal uses Rashba spin-orbit coupling.

## Quick self-check
1. What is the Coulomb blockade condition? - Charging energy much larger than thermal energy, E_C >> kT.
2. What causes GMR? - Spin-dependent scattering when the magnetisations of adjacent ferromagnetic layers change from parallel to antiparallel.
3. When does resonant tunnelling occur? - When the electron energy matches a bound state of the double-barrier well.
