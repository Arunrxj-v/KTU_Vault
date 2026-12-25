# Transducers & Measurements (PCMRT205) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers bridge circuits for measuring resistance, inductance and capacitance, and the display and recording chain: CRO, DSO and recorders. Bridges remain the standard precise method for comparing impedances.

## DC bridges
- **Wheatstone bridge**: four resistive arms; at balance the ratio of opposite-arm products is equal (R1 R4 = R2 R3 in the usual arrangement). It is used for medium resistances, and sensitivity is best when all arms are comparable. A galvanometer is the null detector.
- **Kelvin bridge (double bridge)**: for very low resistances; separate ratio arms and a shunt keep contact and lead resistance out of the measurement.
- Sources and detectors: DC supply and galvanometer.
- The general balance idea is that the detector reads zero when the potential across it is zero.

## AC bridges
AC bridges use AC excitation and a null detector; the arms are complex impedances.
- **General balance condition**: Z1 Z4 = Z2 Z3, which must hold in both magnitude and phase.
- Sources: audio oscillator. Detectors: headphones, vibration galvanometer or tuned amplifier.
- **Maxwell's inductance bridge**: measures an unknown inductance against a standard inductance; at balance Lx = L2 R3/R4 and Rx = R2 R3/R4.
- **Maxwell's inductance-capacitance bridge**: measures inductance using a standard capacitance; with unknown Lx-Rx in arm 1 and R3 in parallel with C3 in arm 3, balance gives Lx = R2 R3 C3 and Rx = R2 R3/R4. It is convenient because capacitance standards are more precise than inductance standards.
**Exam tip:** Write the general balance condition first, then equate real and imaginary parts.

## Cathode ray oscilloscope (CRO)
- Main blocks: CRT (electron gun, deflection plates, fluorescent screen), vertical amplifier, time-base sweep generator, trigger circuit and power supply.
- The electron beam is deflected by electrostatic fields, so the spot position maps the input voltage against time.
- Measurements: peak and peak-to-peak voltage, period and frequency, phase difference (Lissajous figures).
- Limitations: finite bandwidth, phosphor persistence, no pre-trigger storage, input loading and calibration errors.
**Exam tip:** The CRO block diagram is a frequent question.

## Digital storage oscilloscope (DSO)
- The DSO digitises the input with an ADC, stores samples in memory and displays or reprocesses them.
- Signal path: attenuator -> amplifier -> ADC -> memory -> display and processor.
- Advantages: captures transients, pre-trigger data, averaging, FFT and cursor measurements.
- Measurements: amplitude, rise time, frequency, phase and pulse width using cursors or automatic functions.
- Limitations: aliasing if the sampling rate is too low, ADC resolution and memory depth.

## Recording instruments
- **Strip chart recorder**: a pen moves across paper driven at constant speed; gives a continuous hard copy but has limited frequency response.
- **X-Y plotter**: plots one variable against another, for example a hysteresis loop.
- **LCD displays**: compact, low power and digital; standard in modern instruments.
- Magnetic or optical recorders are used where higher bandwidth is needed.

## Quick self-check
1. Which DC bridge is used for very low resistance? Answer: the Kelvin double bridge.
2. What are the two balance requirements of an AC bridge? Answer: magnitude and phase.
3. What is the main advantage of a DSO over an analog CRO? Answer: it stores and processes digitised waveforms, so transients can be captured.
