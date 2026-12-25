# Biomedical Engineering (ECT414) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Before any biomedical quantity can be processed it must be picked up by a transducer and amplified. This module covers electrodes, the instrumentation amplifier, and the overall block structure of a biomedical instrumentation system.

## The electrode-electrolyte interface
A biopotential electrode converts ionic current in tissue into electronic current in a wire. At the metal-electrolyte interface a half-cell potential appears (offset of tens to hundreds of mV); it must be balanced or rejected. The interface behaves approximately as a resistance in series with a capacitance, so its impedance falls as frequency rises.

Electrode types:
- **Surface (skin) electrodes:** flat silver/silver-chloride discs with conductive paste; the Ag/AgCl electrode is popular because its offset is stable and low-noise. Contact impedance is a few kΩ.
- **Needle electrodes:** a fine stainless-steel or platinum needle inserted into tissue or muscle; concentric and monopolar types are used for EMG and EEG. Applications: EMG, evoked potentials, intraoperative monitoring.
- **Microelectrodes:** metal or glass micropipettes for single-cell recording.

**Past KTU question:** Explain the constructional details of any two skin surface electrodes. Explain the basic structure of needle electrodes and list two applications.

**Exam tip:** Always prepare the skin (abrade and clean) to reduce contact impedance and motion artifact.

## Bioelectric amplifiers
Biopotentials are small (10 μV-10 mV) and ride on large DC offsets and common-mode interference (50/60 Hz). Requirements: high input impedance, high common-mode rejection ratio (CMRR), low noise, safety-limited isolation, and a bandwidth matched to the signal.

An **instrumentation amplifier** is the standard front end: a three-op-amp topology providing differential gain, very high input impedance, and CMRR of 80-120 dB set by resistor matching. Its gain is:

Vo = (1 + 2R/RG)(V2 − V1)

**Past KTU question:** Explain any one biopotential amplifier used in biomedical applications. What is the significance of an instrumentation amplifier in instrumentation?

**Exam tip:** The driven-right-leg circuit reduces common-mode pickup by driving the body with the inverse of the common-mode signal.

## Isolation and safety
Patient safety demands electrical isolation (optical or transformer) and leakage-current limits (typically below 50-100 μA at body-connected parts). Isolation amplifiers also improve CMRR.

## Block diagram of a biomedical instrumentation system
A typical system ("man-instrument system") consists of:
1. **Patient** (source of physiological signal).
2. **Transducer/electrode** converting the physiological variable to an electrical signal.
3. **Signal conditioning:** protection, isolation, instrumentation amplifier, filters, and level shifting.
4. **Signal processing:** analog-to-digital conversion, microcomputer, feature extraction.
5. **Display/recording:** oscilloscope, chart recorder, LEDs, or digital display.
6. **Feedback/control:** alarms or therapy delivery (e.g. pacemaker).
7. **Power supply and calibration** source.

**Past KTU question:** Draw and explain the basic block diagram of a biomedical instrumentation system.

**Exam tip:** Mention calibration and patient isolation explicitly; they are what distinguishes biomedical from ordinary instrumentation.

## Quick self-check
1. Why is Ag/AgCl used for surface electrodes?
   A: It has a stable, low half-cell potential and low contact impedance, reducing baseline drift.
2. What are the key requirements of a biopotential amplifier?
   A: High input impedance, high CMRR, low noise, adequate bandwidth and patient isolation.
3. What does the driven-right-leg circuit do?
   A: It senses common-mode voltage and drives the body with an inverted copy to cancel interference.
