# Introduction To Sensors And Transducers (ICT281) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

This module introduces the basic vocabulary of measurement: what sensors and transducers are, how a measurand travels through a measurement system, and how a sensor's performance is described by static and dynamic characteristics. It also covers error sources and calibration, which are the foundation for every later module.

## Sensors and transducers

A **sensor** responds to a physical stimulus (temperature, force, light, displacement) and produces a usable signal. A **transducer** converts energy from one form to another; every sensor is a transducer, but a transducer also includes actuators such as motors or speakers.

Key points:
- **Active (self-generating) sensors** produce an electrical output directly from the measurand, e.g. thermocouples, piezoelectric crystals, photovoltaic cells.
- **Passive (modulating) sensors** change an electrical parameter and need an external excitation source, e.g. strain gauges, RTDs, thermistors, LVDTs, capacitive probes.
- A typical measurement chain is: measurand -> sensing element -> signal conditioning -> ADC -> processing -> display/storage.
- The **sensing element** is the part that first reacts; the **transduction element** converts that reaction to electricity.

**Exam tip:** Be ready to classify a given example (thermocouple = active; strain gauge = passive) and to draw the measurement-chain block diagram.

## Static characteristics

Static characteristics describe the sensor's steady-state response to a constant input.

- **Range and span:** span = maximum input - minimum input.
- **Sensitivity:** S = Δoutput / Δinput (e.g. mV/V for a strain gauge bridge).
- **Accuracy** is closeness to the true value; **precision** is repeatability of readings. A reading can be precise but inaccurate.
- **Linearity:** deviation of the transfer curve from a straight line, often given as % of full scale.
- **Hysteresis:** different output for increasing and decreasing input at the same value.
- **Resolution:** smallest input change that produces a detectable output change.
- **Threshold, dead band, drift, repeatability, loading effect** also belong to this family.

**Exam tip:** A worked question often asks you to compute sensitivity or percentage error; state the formula and substitute with units.

## Dynamic characteristics

Dynamic characteristics describe behaviour when the input changes with time. Sensors are modelled by the order of their governing differential equation.

- **Zero order:** instantaneous response, y = Kx (ideal potentiometer).
- **First order:** τ(dy/dt) + y = Kx. For a step input, y(t) = KA(1 - e^{-t/τ}); the **time constant τ** sets the 63.2 % point. A thermometer is a classic first-order sensor.
- **Second order:** (1/ω_n²)(d²y/dt²) + (2ζ/ω_n)(dy/dt) + y = Kx, where ω_n is the natural frequency and ζ the damping ratio. ζ < 1 is underdamped (oscillatory), ζ = 1 critically damped, ζ > 1 overdamped.
- Related terms: rise time, settling time, bandwidth, ringing and resonance.

**Exam tip:** For a first-order step response, remember the 63 % / 95 % values and that a smaller τ gives a faster, more faithful sensor.

## Errors and calibration

No measurement is exact; the measured value m relates to the true value x by m = x + error.

- **Systematic (bias) errors** repeat consistently: zero offset, gain error, nonlinearity, loading, drift. They can be corrected by calibration.
- **Random errors** vary unpredictably: noise, fluctuations, operator effects. They are reduced by averaging and shielding.
- **Gross errors** come from mistakes such as wrong reading or wrong units.
- **Calibration** compares the sensor against a traceable standard, producing a calibration curve (often a least-squares line). Traceability links the standard to a national institute.
- **Uncertainty** combines sensitivity, hysteresis, linearity, repeatability and quantization contributions.

**Exam tip:** Distinguish accuracy, precision and uncertainty in one sentence each; examiners often award marks for the definitions plus an example.

## Quick self-check

1. Give one active and one passive transducer. - Thermocouple (active); RTD (passive).
2. Define sensitivity and state a typical unit. - Δoutput/Δinput, e.g. mV/V.
3. Write the first-order step response. - y(t) = KA(1 - e^{-t/τ}).
