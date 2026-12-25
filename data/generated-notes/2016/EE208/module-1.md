# Measurements and Instrumentation (EE208) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces the generalised measuring system and the language used to judge its quality - static and dynamic characteristics, errors, accuracy and fidelity. It then applies these ideas to the classical analog instruments for voltage, current and resistance measurement.

## Block schematic of a measuring system
A basic measurement system has:
1. Sensing element (detector) - responds to the quantity.
2. Intermediate transfer element - amplifies or converts the signal.
3. Display or recording element - presents the result.
The instrument may be analog (pointer) or digital (numeric display), and may include a data-transmission stage.

## Static characteristics
- Accuracy: closeness of the reading to the true value; error = indicated - true value.
- Precision: repeatability of readings (consistency), independent of accuracy.
- Resolution: the smallest input change the instrument can distinguish.
- Sensitivity: output change per unit input change.
- Linearity, hysteresis, dead band, threshold and loading effect are also static characteristics.
**Exam tip:** A highly precise instrument can be inaccurate (systematic bias) - explain with a target analogy.

## Errors, repeatability, reproducibility and fidelity
- Types of errors: gross/human, systematic (instrument bias, calibration, loading), random (noise, fluctuations) and dynamic errors.
- Correction: calibrate against standards, use proper technique, average repeated readings to reduce random error.
- Repeatability: same observer, same instrument, same conditions.
- Reproducibility: different observer/instrument/location.
- Fidelity: how faithfully the output follows the input waveform (dynamic characteristic).
- Other dynamic characteristics: speed of response, lag, dynamic range.

## Moving coil instruments
The D'Arsonval (permanent-magnet moving-coil) movement has a coil in a permanent magnetic field; deflection torque tau = N B A I, controlled by a spring. It responds to average DC, has a uniform scale and high sensitivity, but must be rectified for AC. It is the basic DC ammeter/voltmeter movement.

## Moving iron instruments
A soft-iron vane is attracted/repelled by the field of a fixed coil; deflection depends on I^2, so it reads RMS values and works on both AC and DC. They are robust and inexpensive but less sensitive and affected by hysteresis and stray fields.

## Range extension: shunts and multipliers
- Ammeter range: low shunt resistance in parallel. I = Im (1 + Rm/Rsh).
- Voltmeter range: high multiplier resistance in series. V = Im (Rm + Rmul).
**Exam tip:** Numerical: a 50 microamp, 1000 ohm movement to read 1 A needs a shunt around 0.05 ohm.

## DC and AC meters, ohmmeters and multimeters
- DC voltmeters draw current; high input resistance minimises loading error.
- AC voltmeters use rectifiers (average-reading, RMS-calibrated) or thermocouples (true RMS).
- Ohmmeters: series type (measures unknown in series with meter), shunt type and bridge type.
- Multimeters: combine voltmeter, ammeter and ohmmeter; digital types use an ADC and give better resolution and accuracy.

## Quick self-check
1. Distinguish accuracy and precision. - Accuracy is closeness to true value; precision is consistency of readings.
2. How is a voltmeter range extended? - With a series multiplier resistance.
3. What does fidelity describe? - How faithfully the instrument output reproduces the input waveform.
