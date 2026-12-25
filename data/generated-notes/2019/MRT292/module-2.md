# Micro Mechatronic Systems (MRT292) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Sensors convert physical quantities into electrical signals, and signal conditioning makes those signals usable by a controller. This module covers the working principles of common microsensors, the conditioning circuits they need, and the specifications used to compare them.

## Classification of sensors

Sensors may be classified by the quantity measured (displacement, force, pressure, temperature, flow, magnetic field, light), by output type (analog or digital), or by principle (resistive, capacitive, inductive, piezoelectric, optical, thermal).

Key points:

- **Active sensors** need an excitation source (for example a strain gauge in a bridge); **passive sensors** generate their own signal (thermocouple, piezoelectric).
- **Static characteristics** - sensitivity, offset, span, linearity, hysteresis, resolution, accuracy.
- **Dynamic characteristics** - bandwidth, time constant, damping and natural frequency.

**Exam tip:** Sensitivity is `S = Δoutput / Δinput` at the operating point; always state units.

## Common microsensor principles

**Piezoresistive sensors.** A doped silicon resistor changes resistance under strain: `ΔR/R = G * ε`, where `G` is the gauge factor (about 2 for metal, 50-200 for silicon) and `ε` is strain. Used in pressure sensors and accelerometers. Simple readout, but temperature sensitive.

**Capacitive sensors.** Capacitance of a parallel plate is `C = εA/d`. Displacement changes either the gap `d` or the area `A`. High sensitivity and low power, but high impedance and prone to parasitic capacitance.

**Piezoelectric sensors.** Charge `Q = d * F` proportional to applied force. Good for dynamic measurements, not for static loads. Used in accelerometers and tactile sensors.

**Thermal sensors.** Resistive temperature detectors, thermopiles and hot-wire flow sensors exploit temperature-dependent resistance or Seebeck voltage.

**Micro examples:** MEMS accelerometer (proof mass with capacitive fingers), pressure sensor (diaphragm with piezo-resistors), gyroscope (vibrating structure with Coriolis coupling), magnetic sensors (Hall effect), and optical detectors.

## Signal conditioning

- **Wheatstone bridge** - converts small resistance changes to a voltage; with all four arms active the output is `Vo = Vs * ΔR/R`.
- **Charge amplifier** - converts piezoelectric charge into a voltage independent of cable capacitance.
- **Instrumentation amplifier** - high input impedance, high common-mode rejection, gain set by one resistor.
- **Filtering** - anti-aliasing low-pass filter before sampling, plus noise rejection.
- **Excitation and linearisation** - stable supply, offset and gain correction, temperature compensation.

## Analog-to-digital conversion

An ADC is usually preceded by a sample-and-hold circuit. The sampling theorem requires `fs > 2 fmax`, otherwise aliasing occurs. Quantisation error for an `N`-bit converter over a full-scale range `VFS` is about `LSB/sqrt(12)`, with `LSB = VFS / 2^N`.

## Calibration and error sources

Errors come from offset, gain, nonlinearity, hysteresis, noise, drift and cross-sensitivity. Calibration fits the raw reading to a reference, usually with a two-point (offset/gain) or multi-point polynomial correction.

## Quick self-check

1. State the gauge factor formula for a piezoresistive sensor.
Answer: `G = (ΔR/R) / ε`, the fractional resistance change per unit strain.
2. Why is a charge amplifier used with piezoelectric sensors?
Answer: It converts charge to voltage with low dependence on cable capacitance.
3. What is the minimum sampling rate for a signal band-limited to 1 kHz?
Answer: 2 kHz (Nyquist rate); practically 2-5 kHz or more with an anti-aliasing filter.
