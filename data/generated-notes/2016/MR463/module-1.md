# Bio Mechatronics (MR463) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module builds the electrophysiology foundations of biomedical instrumentation: the cell and its membrane potentials, the electrode-electrolyte interface and half-cell potential, polarisable versus non-polarisable electrodes, the skin-electrode interface, and the types and equivalent circuits of bioelectrodes.

## Cell structure and bioelectric potentials
- **Cell structure:** a neuron has a cell body, dendrites, an axon and a membrane - a lipid bilayer studded with ion channels and pumps.
- **Resting potential:** about -70 mV inside relative to outside, caused by the Na+/K+ pump and selective permeability (mainly to K+). The Nernst potential for an ion is E = (RT/zF) ln([C]o/[C]i) ≈ 61.5 log10([C]o/[C]i) mV at body temperature.
- **Action potential:** depolarisation (Na+ influx) -> repolarisation (K+ efflux) -> hyperpolarisation; it is all-or-nothing and lasts about 1 ms.
- **Refractory period:** absolute (no stimulus can excite) followed by relative (a stronger-than-normal stimulus can excite).

**Exam tip:** Draw the action potential and label the ion movements and phases.

## Electrode, electrode potential and the electrode-electrolyte interface
- An electrode is a conductor in contact with an electrolyte; a charge distribution (double layer) forms at the interface.
- **Half-cell potential (electrode potential):** the potential developed by a metal in its own ion solution, given by the Nernst equation; it is always measured relative to a reference electrode (e.g. Ag/AgCl).
- The interface behaves like a circuit: a half-cell voltage source in series with a charge-transfer resistance Rct, in parallel with the double-layer capacitance Cd, plus solution resistance Rs (and a Warburg diffusion impedance).

## Polarisable and non-polarisable electrodes
- **Polarisable:** essentially no charge transfer across the interface (e.g. platinum in a Cl- solution) - behaves like a capacitor; requires a polarising current and blocks DC.
- **Non-polarisable:** charge crosses freely (Ag/AgCl electrode - Ag + Cl- <-> AgCl + e) - stable, low half-cell potential and low noise.
- Ag/AgCl is the standard for biosignal recording because it is non-polarisable and stable.

**Exam tip:** Explain why Ag/AgCl is preferred over platinum for biopotential electrodes.

## Skin-electrode interface
- The stratum corneum of the skin is a high-resistance layer; the interface is modelled as an RC network (electrode-electrolyte plus skin impedance).
- Problems: motion artifacts, sweat, pressure-dependent potentials, and high impedance.
- Remedies: abrasive preparation, electrolyte gel, and dry or active electrodes for modern devices.

## Bioelectrodes: types and equivalent circuits
- **Microelectrodes:** metal microelectrodes (tips of a few µm) for intracellular recording; glass micropipettes filled with electrolyte and an Ag/AgCl wire.
- **Depth and needle electrodes:** inserted into tissue - EEG depth electrodes, concentric EMG needles.
- **Surface electrodes:** metal plates or cup electrodes on the skin - ECG, EEG, and gel electrodes; disposable silver/silver chloride types.
- Equivalent circuit: half-cell potential Vhc in series with Rct || Cd, plus Rs; skin adds Rp || Cp. High electrode impedance demands a high-input-impedance amplifier.

## Quick self-check
1. What causes the resting membrane potential? - Unequal ion distribution maintained by the Na+/K+ pump plus selective permeability (mainly K+).
2. Why is Ag/AgCl used for biopotential electrodes? - It is non-polarisable with a stable, low half-cell potential, reducing drift and noise.
3. Absolute vs relative refractory period? - Absolute: no stimulus excites; relative: a stronger-than-normal stimulus can excite.
