# BIOMEDICAL ENGINEERING (EC365) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module lays the foundation of biomedical engineering: the origin of bioelectric signals, how electrodes pick them up, and how bio-potential amplifiers condition them. It covers the resting and action potential, the standard bioelectric signals, electrode theory and the main amplifier types.

## Introduction to Biomedical Engineering
Biomedical engineering applies electrical, mechanical, chemical and computer principles to medicine and biology.
- Major areas: biomedical instrumentation, medical imaging, biomaterials, biomechanics, prosthetics and clinical engineering.
- An instrumentation system typically has a sensor/electrode, signal conditioning, display/recording and often a feedback or therapeutic stage.
- Design constraints are safety (electrical isolation, low leakage current), biocompatibility and accurate measurement in the presence of noise.

## Sources of Bioelectric Potential
Resting and action potentials arise from ion distributions across the cell membrane.
- Resting potential: inside about −70 mV relative to outside, maintained by the Na⁺-K⁺ pump (3 Na⁺ out, 2 K⁺ in) and selective membrane permeability (high K⁺ permeability).
- Action potential: stimulus opens voltage-gated Na⁺ channels → rapid depolarization (peak ≈ +20 to +30 mV) → K⁺ efflux repolarizes → refractory period.
- All-or-none behaviour: amplitude is fixed for a given cell; information is encoded in frequency and timing.
- Propagation: local currents excite adjacent membrane; in myelinated axons, saltatory conduction jumps between nodes of Ranvier, giving higher speed.

## Bioelectric Potentials (ECG, EEG, EMG, ERG, EOG, EGG)
- ECG: electrical activity of the heart, used for rhythm and infarction diagnosis.
- EEG: summed cortical activity recorded from the scalp; used in epilepsy and sleep studies.
- EMG: electrical activity of motor units in muscle; used in neuromuscular diagnosis.
- ERG: retinal response to light, recorded at the cornea.
- EOG: potential from eye dipole movement, used to track eye position.
- EGG: electrical activity of the gastrointestinal tract (concept only).

## Electrode Theory: Nernst Equation and the Electrode-Skin Interface
- Nernst equation: E = (RT/zF) ln(C_out/C_in) ≈ (61.5/z) log₁₀(C_out/C_in) mV at body temperature - the potential of an electrode half-cell.
- The electrode-skin interface behaves like a half-cell with an offset potential, plus resistance and capacitance (often modelled as a parallel RC).
- Contact potential, sweat and motion artifact corrupt the signal; abrasive cleaning and conductive gel reduce them.
- **Exam tip:** explain why a differential (two-electrode) arrangement cancels common offset potentials.

## Bio-potential Electrodes
- Microelectrodes: fine glass micropipettes or metal microtips for intracellular recording (high impedance).
- Skin surface electrodes: metal plate/disposable Ag-AgCl electrodes for ECG/EEG/EMG; need electrolyte paste.
- Needle electrodes: thin needles inserted into muscle for EMG; concentric or monopolar types.
- **Exam tip:** match each electrode to its application and impedance level.

## Bio-potential Amplifiers
- Instrumentation amplifier: high CMRR, high input impedance, differential input - the standard front end for ECG/EEG.
- Carrier amplifier: converts an AC-excited bridge (e.g. strain gauge) into an amplitude-modulated signal.
- Isolation amplifier: provides galvanic isolation for patient safety (optical/transformer).
- Chopper amplifier: stabilizes the DC/low-frequency offset by chopping (converting DC to AC, amplifying, then demodulating).
- Key requirements: CMRR ideally > 100 dB, high input impedance, low noise, and low leakage current for safety.

## Quick self-check
1. What maintains the resting potential? - The Na⁺-K⁺ pump plus selective membrane permeability (mainly to K⁺).
2. Write the Nernst equation. - E = (61.5/z) log₁₀(C_out/C_in) mV at body temperature.
3. Why is CMRR important in bio-potential amplifiers? - It rejects large common-mode interference (e.g. 50 Hz mains pickup) while amplifying the small differential bio-signal.
