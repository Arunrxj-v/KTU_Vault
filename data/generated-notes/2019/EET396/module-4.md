# Analysis Of Power Electronic Circuits (EET396) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Inverters produce AC from DC - the key stage in drives, UPS systems, solar systems and HVDC. This module analyses single- and three-phase inverter topologies, square-wave and PWM operation, and the harmonic implications of each switching strategy.

## Single-phase inverters
- Half-bridge: two switches and a split DC source; the output alternates between ±Vs/2.
- Full-bridge: four switches; the output alternates between ±Vs.
- Square-wave operation (180° conduction) gives a square wave rich in odd harmonics with 1/n amplitude.
- Phase-shifted legs give a quasi-square output with adjustable pulse width.

## Three-phase inverters
- Six switches; 180° or 120° conduction modes; line voltages are six-step waveforms.
- In six-step operation the fundamental phase voltage has magnitude ≈ 2Vs/π.
- Widely used in induction-motor drives with constant V/f control.

**Exam tip:** A six-step three-phase inverter has harmonics of order 6k ± 1 (5th, 7th, 11th, ...).

## PWM techniques
- Sinusoidal PWM compares a sinusoidal reference with a triangular carrier; the modulation index m = Vref/Vcarrier.
- The switching frequency is much higher than the output frequency; the output has the fundamental plus sidebands around the carrier.
- Advantages: control of magnitude and suppression of low-order harmonics; the trade-off is switching loss.
- Space-vector PWM uses the eight switching states of a three-phase bridge and gives about 15% more fundamental voltage than SPWM.
- Multilevel inverters (NPC, flying capacitor, cascaded H-bridge) reduce harmonics at high power.

## Analysis of inverter output
- The Fourier series decomposes the waveform; THD = √(Vrms² − V1²)/V1.
- RMS and average values are defined over the fundamental period.
- Output filters (L, LC, LCL) shape the waveform; dead time introduces distortion.

## Applications
- Uninterruptible power supplies, solar and wind grid interfaces, variable-frequency drives, active filters and HVDC.
- Grid-connected inverters synchronise with a phase-locked loop and provide anti-islanding protection; standalone inverters set their own voltage and frequency.

## Quick self-check
1. Fourier series of a square wave of amplitude Vs? - (4Vs/π)Σ(1/n)sin(nωt) for odd n.
2. What does the modulation index control in SPWM? - The fundamental output-voltage magnitude.
3. Define THD. - The RMS of all harmonics divided by the RMS of the fundamental.
