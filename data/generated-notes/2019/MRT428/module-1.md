# BIO MECHATRONICS (MRT428) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Builds the electrical foundation of biomedical instrumentation: how cells generate bioelectric potentials, how electrodes couple that potential to an electronic circuit, and what non-ideal effects appear at the electrode-electrolyte and skin interfaces.

## Cell Structure and Bioelectric Potentials
- A cell has a membrane enclosing cytoplasm and organelles; the membrane is selectively permeable.
- **Resting potential:** inside-negative (about -70 mV) because of unequal ion concentrations (Na+, K+, Cl-) and K+ permeability, maintained by the Na+/K+ pump.
- **Action potential:** a stimulus opens Na+ channels, causing depolarisation (to about +20 mV); K+ channels then open, causing repolarisation, hyperpolarisation and a return to rest.
- The Nernst equation gives the equilibrium potential of one ion: E = (RT/zF) ln(C_out/C_in), about 61 mV × log ratio at body temperature; the Goldman equation accounts for several permeant ions.
- **Refractory period:** absolute (no new action potential possible) and relative (a stronger stimulus is needed) - it limits the firing rate.

## Electrode Potential and Half-Cell Potential
- An electrode in an electrolyte develops a potential; measured against a reference it is the **half-cell potential** (Ag/AgCl is about +0.22 V against the hydrogen electrode).
- This offset can be much larger than the bio-potential itself, so the amplifier must cope with it.
- **Polarisation (overpotential)** appears when current flows and the interface reaction cannot follow, distorting the measurement.

## Electrode-Electrolyte Interface
- Modelled as a half-cell potential source in series with an impedance (resistance in parallel with double-layer capacitance).
- The **double-layer capacitance** makes impedance frequency-dependent.
- Current crossing the interface drives chemical reaction (electrode polarisation) - hence the use of non-polarisable electrodes.

## Polarisable and Non-Polarisable Electrodes
- **Polarisable:** noble metals such as platinum and gold - potential changes with current; good for stimulation, poor for recording.
- **Non-polarisable:** Ag/AgCl - the reversible reaction keeps potential stable; the standard for bio-potential recording.

## Skin-Electrode Interface
- Skin presents a resistive-capacitive interface (sweat glands, stratum corneum), modelled as a parallel RC network.
- Motion artefacts and skin impedance dominate noise; abrade the skin or use conductive gel.

## Types of Bioelectrodes
- **Microelectrodes:** tiny tips for single-cell recording (glass micropipette, metal microelectrode).
- **Depth and needle electrodes:** penetrate tissue (EEG depth, EMG needle).
- **Surface electrodes:** on the skin (disposable ECG electrodes, limb and cup electrodes).
- **Equivalent circuits:** half-cell potential + electrode impedance + skin impedance + amplifier input impedance - the model used to design bio-amplifiers.

**Exam tip:** Draw the electrode-skin equivalent circuit and explain why the amplifier input impedance must be very high.

## Quick self-check
1. What causes the resting potential? - Selective permeability (K+ leak) plus the Na+/K+ pump, giving an inside-negative potential.
2. Why is Ag/AgCl preferred for recording? - It is non-polarisable, so its half-cell potential stays stable when current flows.
3. What is the refractory period? - The interval after an action potential when the membrane is less or not excitable.
