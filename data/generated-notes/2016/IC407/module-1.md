# Biomedical Instrumentation (IC407) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces biomedical instrumentation - what it measures and why it differs from ordinary electronic measurement. It then develops the origin and propagation of bioelectric potentials and the electrodes used to record them from the body.

## Overview of biomedical instrumentation
Biomedical instrumentation applies electronic measurement principles to living systems to measure, record or process physiological variables.

- A typical instrument has a **transducer/electrode** (converts a physiological quantity into an electrical signal), a **signal-conditioning block** (amplifier, filters, isolation) and a **display/recording** stage.
- Measurements may be **in vivo/in vitro** and **invasive/non-invasive**.
- Design is stricter: patient safety, no disturbance of the process, µV-mV signals from high source impedance, and 50 Hz rejection.
- Common quantities: biopotentials, blood pressure, flow, temperature, respiration, blood gases.

**Exam tip:** Why high input impedance and isolation? Because of the high electrode source impedance, and to keep leakage current away from the patient.

## Sources of bioelectric potentials
Biopotentials come from ion movement across the membranes of excitable cells (neurons, muscle fibres).

- The selectively permeable membrane keeps different ion concentrations on each side, producing a **transmembrane potential**.
- Contributions: the **resting potential**, the **action potential**, and slower potentials from cell aggregates (smooth muscle, glands).
- Surface signals are small: ECG ~1 mV, EEG 10-100 µV, EMG up to a few mV, picked up against a common reference.

## Resting and action potential
The **resting potential** of an unexcited cell is typically -70 to -90 mV (inside negative).

- It is set by K⁺, Na⁺, Cl⁻ gradients, with the membrane far more permeable to K⁺ at rest. The Nernst equation gives an ion's equilibrium potential; Goldman-Hodgkin-Katz combines permeabilities:
  **E_m = (RT/F) ln [(P_K[K⁺]ₒ + P_Na[Na⁺]ₒ + P_Cl[Cl⁻]ᵢ) / (P_K[K⁺]ᵢ + P_Na[Na⁺]ᵢ + P_Cl[Cl⁻]ₒ)]**
- The **action potential** is a transient reversal: depolarisation (Na⁺ channels open, peak ~+20 mV), repolarisation (K⁺ channels open, Na⁺ inactivates), and a refractory period; the Na⁺/K⁺ pump restores the resting state.

**Exam tip:** Draw the waveform with resting, depolarisation, overshoot, repolarisation and hyperpolarisation, and give the ionic basis of each phase.

## Propagation of action potentials
An action potential travels along a fibre without decrement.

- In unmyelinated axons local currents bring adjacent membrane to threshold continuously.
- In myelinated fibres conduction is **saltatory** between nodes of Ranvier - faster and more efficient.
- Velocity increases with fibre diameter and myelination; the all-or-none law fixes amplitude above threshold.
- At synapses the signal becomes a chemical transmitter that excites or inhibits the next cell.

## Bioelectric potentials: ECG, EEG, EMG
- **ECG:** summed cardiac activity, ~1 mV, with P (atrial depolarisation), QRS (ventricular depolarisation) and T (ventricular repolarisation) waves.
- **EEG:** cortical activity, 10-100 µV, in delta (<4 Hz), theta (4-8), alpha (8-13) and beta (13-30 Hz) bands.
- **EMG:** muscle-fibre activity, a few mV, broadband (20 Hz to several kHz).

**Exam tip:** Quote typical amplitudes and bandwidths - they justify the gain and filter design of each instrument.

## The electrode-skin interface
The electrode measures through skin, which has resistance and capacitance.

- Modelled as a **half-cell potential** in series with a **parallel RC network**.
- Dry stratum corneum is a poor conductor; abrasion or electrolytic gel lowers impedance.
- **Offset potential** (dissimilar metals, electrolyte differences) can saturate the amplifier and must be balanced or blocked.
- Electrode motion changes the interface and causes **artefacts**, hence good adhesion and low-motion designs.

## Types of electrodes
- **Surface/limb electrodes:** Ag/AgCl plates on limbs for ECG; non-invasive and easy to apply.
- **Floating electrodes:** metal recessed in an insulated electrolyte-filled housing, not touching skin - reduces motion artefact.
- **Pre-gelled disposable electrodes:** adhesive pads with gel applied; convenient and hygienic.
- **Microelectrodes:** fine metal or glass micropipettes (tip a few µm) for intracellular recording.
- **Needle electrodes:** inserted into muscle or tissue (EMG); invasive but local.

**Exam tip:** Match type to use - limb/pre-gelled for ECG, micro/needle for single-cell or EMG, floating for low artefact.

## Quick self-check
1. **Why is the resting potential negative inside?** K⁺ leaves down its gradient while impermeant anions remain (Nernst/Goldman).
2. **What does the QRS complex represent?** Ventricular depolarisation, large due to ventricular muscle mass.
3. **Why use a floating electrode?** Its recessed metal-electrolyte surface reduces motion artefacts.
