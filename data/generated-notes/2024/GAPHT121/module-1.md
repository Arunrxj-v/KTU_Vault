# Physics for Information Science (GAPHT121) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module explains charge transport in solids and superconductivity at low temperature. It develops the free-electron model, Fermi-Dirac statistics, the band picture of materials, and the BCS explanation of superconductors.

## Classical free electron theory
Metals contain valence electrons that are assumed free to move in a uniform potential, forming an electron gas.
- Assumptions: electrons are free and independent, obey classical kinetic theory, and collide with lattice ions (relaxation time τ).
- Successes: explains Ohm's law, thermal and electrical conductivity, and the Wiedemann-Franz ratio reasonably.
- Failures: predicts far too small a heat capacity, the wrong temperature dependence of resistivity, and cannot explain semiconductors or superconductivity.
**Exam tip:** List both successes and failures - examiners usually allocate marks to each.

## Electrical conductivity in metals
Applying a field E drifts electrons with velocity v_d = -eEτ/m, giving current density J = ne²Eτ/m, hence σ = ne²τ/m = neμ.
- Resistivity arises from electron-lattice scattering: ρ = m/(ne²τ); τ falls as temperature rises.
- In the quantum picture only electrons near the Fermi level participate, because deeper states are filled.
**Exam tip:** Derive σ = ne²τ/m from J = -nev_d and state the meaning of each symbol.

## Fermi-Dirac distribution and Fermi energy
Electrons obey the Pauli principle, so they follow f(E) = 1/[1 + exp((E - E_F)/kT)].
- At T = 0 K, all states below the Fermi energy E_F are filled and all above are empty.
- As T rises, only electrons within about kT of E_F are excited, which is why the electronic heat capacity is small.
- E_F = (h²/8m)(3n/π)^(2/3) for a three-dimensional free-electron gas; it depends on carrier density n.
**Exam tip:** Sketch f(E) at 0 K and at 300 K - a common 3-mark item.

## Energy bands and classification of materials
Overlapping energy levels in a crystal form allowed bands separated by forbidden gaps.
- **Conductors:** partially filled band (or overlapping bands), so electrons easily reach empty states.
- **Semiconductors:** small forbidden gap (about 1 eV), conductivity increases with temperature or doping.
- **Insulators:** large gap (several eV), negligible conduction at ordinary temperatures.
**Exam tip:** Explain the difference using band gap width and Fermi level position inside the gap.

## Superconductivity: transition temperature, critical field, Meissner effect
Below a critical temperature T_c, certain materials lose all electrical resistance.
- **Critical field H_c:** superconductivity is destroyed above a magnetic field; roughly H_c(T) ≈ H_c(0)[1 - (T/T_c)²].
- **Meissner effect:** a superconductor expels magnetic flux (perfect diamagnetism, χ = -1) - different from a mere perfect conductor, which would trap existing flux.
- **Type I:** one critical field, complete flux expulsion, abrupt transition (e.g., lead, tin). **Type II:** two critical fields, partial flux expulsion with vortices between them, higher usable fields (e.g., Nb-Ti, HTS materials).
**Exam tip:** Distinguish Meissner effect from zero resistance with the "cooled in a field" thought experiment.

## BCS theory
Cooper pairs of electrons with opposite momentum and spin bound through electron-phonon interaction.
- Pairing lowers the energy, opening a gap 2Δ around the Fermi level; the pair has bosonic character and condenses into one quantum state.
- Energy gap ≈ 3.5 k_BT_c; below T_c pairs persist until thermal energy breaks them.
- Explains zero resistance (no scattering of the condensate), the Meissner effect and the specific-heat jump.
**Exam tip:** Mention "electron-phonon interaction" and "Cooper pair" - those two phrases carry most of the marks.

## Applications of superconductors
- Lossless power transmission and storage; high-field magnets (MRI, particle accelerators, maglev).
- SQUIDs for extremely sensitive magnetometry; Josephson junctions in quantum circuits and qubits.
- Constraint: cryogenic cooling cost.
**Exam tip:** Name application plus the property that enables it (zero resistance, high field, Josephson effect).

## Quick self-check
1. **Why is the electronic heat capacity small?** Only electrons within about kT of the Fermi level can be excited.
2. **What distinguishes a superconductor from a perfect conductor?** The Meissner effect - it expels magnetic flux.
3. **What is a Cooper pair?** A bound pair of electrons with opposite momentum and spin, formed via electron-phonon interaction.
