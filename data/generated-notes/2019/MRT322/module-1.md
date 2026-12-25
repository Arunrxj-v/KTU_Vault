# Biomedical Instrumentation (MRT322) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module introduces biomedical instrumentation: its basic principles, the origin and propagation of bioelectric potentials, examples such as ECG, EEG and EMG, and the electrodes used to acquire these signals, including the electrode–skin interface.

## Overview of biomedical instrumentation
Biomedical instrumentation measures physiological variables for diagnosis, monitoring and research.
- A biomedical system usually includes a transducer/electrode, signal conditioning (amplifiers, filters), processing and display.
- Design constraints: patient safety, high input impedance, low noise, isolation, and biocompatibility.
- Measurements may be electrical (ECG, EEG) or non-electrical (pressure, temperature, flow), the latter needing transducers.
- Electrical safety and artifact rejection are more critical than in industrial instrumentation.

## Sources of bioelectric potentials
Bioelectric potentials arise from the electrical activity of excitable cells.
- Resting potential: the inside of a cell is negative (about `-70 mV`) relative to the outside, due to ion gradients and selective membrane permeability.
- Action potential: a transient depolarization (Na+ influx) followed by repolarization (K+ efflux), about `+20 mV` peak.
- Propagation: action potentials travel along axons and between cells, producing measurable field potentials at the body surface.
- The Nernst equation relates equilibrium potential to ion concentration: `E = (RT/zF) ln([C]o/[C]i)`.

## Bioelectric potentials: ECG, EEG, EMG
These are the classic examples of surface-recorded bioelectric signals.
- ECG: electrical activity of the heart, ~1 mV, bandwidth 0.05–150 Hz.
- EEG: brain activity, 10–100 µV, bandwidth 0.5–100 Hz.
- EMG: muscle activity, up to several mV, bandwidth 20–2000 Hz.
- Each has characteristic amplitude and frequency content that dictate amplifier gain, bandwidth and electrode choice.
**Exam tip:** Remember the order of magnitude of each signal; the ECG is the largest, the EEG the smallest.

## Electrode–skin interface
Electrodes convert ionic current in tissue to electronic current in wires.
- The interface behaves like a half-cell with a potential (offset) plus resistance and capacitance.
- The skin has an outer dry layer (stratum corneum) of high impedance; gel and abrasion lower it.
- Equivalent circuit: electrode–electrolyte half-cell potential in series with a parallel RC network.
- Motion artifacts and polarization potentials are reduced by high-quality electrodes and amplifiers with high input impedance.
**Exam tip:** Explain why input impedance must be much larger than electrode impedance: it reduces loading and offset error.

## Types of electrodes
Electrodes are classified by placement, construction and purpose.
- Limb electrodes: large surface plates on limbs, used for ECG.
- Floating electrodes: metal not in direct contact with the skin (via paste/gel), reducing motion artifacts.
- Pre-gelled disposable electrodes: convenient, consistent, widely used for ECG and EEG.
- Microelectrodes: fine tips for intracellular recording; needle electrodes: inserted into muscle (EMG); surface electrodes: on the skin.
- Material choice (Ag/AgCl, gold, platinum) affects stability and polarization.
**Exam tip:** Match electrode type to application: Ag/AgCl disposable for ECG, microelectrodes for single-cell studies, needle for EMG.

## Quick self-check
1. What is the approximate resting membrane potential? Answer: About `-70 mV`.
2. Why is high input impedance important? Answer: It avoids loading by the electrode–skin impedance.
3. Which electrode is standard for ECG? Answer: The pre-gelled Ag/AgCl surface electrode.
