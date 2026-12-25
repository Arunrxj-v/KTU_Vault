# Measurements and Instrumentation (AET206) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces measurement systems: their block structure, static and dynamic performance characteristics, sources of error, and the analog instruments used to measure voltage and current. These concepts are the vocabulary for the rest of the course.

## Block schematic and performance characteristics
- A measurement system has a **transducer/sensor** (detects the quantity), a **signal conditioner** (amplifies, filters, converts), a **processing/display unit**, and often a **data transmission/recording** stage.
- **Performance characteristics** describe how faithfully the system responds: static characteristics (accuracy, precision, linearity, sensitivity, resolution, hysteresis) and dynamic characteristics (speed of response, fidelity, bandwidth).
- A calibration standard is required to establish traceability.

## Static characteristics and types of errors
- **Accuracy:** closeness of a reading to the true value; **precision:** closeness of repeated readings to each other. A system can be precise but inaccurate (systematic offset).
- **Resolution:** smallest change in input that produces a detectable output change; **sensitivity:** output change per unit input.
- **Types of errors:**
  - Gross errors: human mistakes, misreading.
  - Systematic errors: instrument bias, calibration error, loading effect, environmental effects.
  - Random errors: unknown statistical fluctuations, reduced by averaging.
- Error analysis uses the relative error = (measured - true)/true × 100%.

**Exam tip:** Distinguish accuracy from precision with the dartboard analogy - both are often asked as a short-answer question.

## Dynamic characteristics
- **Repeatability:** same instrument, same conditions, same input repeated - consistent result.
- **Reproducibility:** different instrument/observer/location - consistent result.
- **Fidelity:** ability to reproduce the input waveform without distortion.
- Dynamic behaviour is modelled by the instrument's transfer function; a first-order system has a time constant, a second-order system has damping and natural frequency.
- Bandwidth and rise time determine how fast the instrument tracks changing inputs.

## Measurement of voltage and current
- **Moving coil (PMMC):** a coil in a magnetic field deflects against a spring; responds to average value, needs DC, high accuracy, uniform scale. It is the D'Arsonval movement.
- **Moving iron:** a soft-iron vane is attracted/repelled by the field of a coil; responds to RMS, works on AC or DC, lower accuracy.
- **DC voltmeters:** a moving-coil element in series with a high multiplier resistance; **DC ammeters:** a moving-coil element with a low shunt resistance.
- **AC voltmeters/current meters:** rectifier-type (average-responding, calibrated in RMS for sine waves) or moving-iron type.

## Range extension: shunts and multipliers
- **Ammeter (shunt):** R_sh = R_m/(m - 1), where m = I/I_m is the range multiplication factor.
- **Voltmeter (multiplier):** R_series = R_m(m - 1), where m = V/V_m.
- Shunts carry most of the current; multipliers drop most of the voltage - so the meter element sees only a small fraction.

## Ohmmeters and multimeters
- **Series ohmmeter:** the meter and unknown resistor are in series across a battery; zero current at infinite resistance, full-scale at zero resistance - the scale is non-linear and reversed.
- **Shunt ohmmeter:** better for low resistances.
- **Multimeter (VOM):** selects voltage, current or resistance ranges with a rotary switch; digital multimeters add an ADC for direct numeric display and higher input impedance.
- Loading effect: a voltmeter of finite resistance draws current and lowers the measured voltage - a key source of systematic error.

## Quick self-check
1. Differentiate accuracy and precision. - Accuracy is closeness to the true value; precision is closeness of repeated readings.
2. How is an ammeter range extended? - By connecting a low-value shunt in parallel.
3. What is the loading effect? - The alteration of a measurement caused by the instrument drawing current from the circuit.
