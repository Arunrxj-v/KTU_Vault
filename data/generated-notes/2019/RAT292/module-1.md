# Sensors And Actuators For Robots (RAT292) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module establishes the vocabulary for describing sensors and actuators: what physical quantities they transduce, how their performance is characterised, and how errors enter a measurement. Later modules apply these criteria to specific devices.

## Transducers, sensors and actuators
A transducer converts one form of energy into another; a sensor is a transducer used for measurement, and an actuator is a transducer used to produce motion or force.

- Sensing chain: physical variable → sensing element → signal conditioning → ADC → controller.
- Actuation chain: controller → DAC/PWM → driver → actuator → mechanical output.
- Examples: a strain gauge converts strain to resistance change; a DC motor converts current to torque.
- Both sensors and actuators are characterised by static and dynamic specifications.

**Exam tip:** A motor is an actuator, not a sensor - but an encoder on it is a sensor; keep the terms distinct.

## Static characteristics
Static characteristics describe the steady-state input-output relation.

- Range: minimum to maximum measurable value.
- Sensitivity: slope of the output-input curve, S = Δy/Δx.
- Resolution: smallest detectable change; accuracy: closeness to the true value.
- Linearity: deviation from a straight-line fit, often expressed as % of full scale.
- Hysteresis: different output for increasing and decreasing input; dead band: no response to small changes.
- Repeatability: spread of repeated measurements under identical conditions; drift: slow change with time.

**Exam tip:** Example - a 0-10 bar pressure sensor with 0.5% accuracy has an error of ±0.05 bar at full scale.

## Dynamic characteristics
Dynamic characteristics describe the response to changing inputs.

- Time constant τ: time to reach 63.2% of the final value for a first-order response.
- Rise time, settling time, and overshoot for a second-order response (damping ratio ζ).
- Bandwidth: frequency range over which the response is within a specified ratio (often -3 dB).
- For a second-order sensor, ω_n and ζ determine both speed and ringing; ζ ≈ 0.7 gives a fast response with little overshoot.

**Exam tip:** A sensor must be faster than the process it measures - a slow sensor filters out real detail.

## Errors and calibration
- Systematic errors: offset, gain error, non-linearity, hysteresis - correctable by calibration.
- Random errors: noise, vibration, thermal fluctuation - reduced by averaging or filtering.
- Calibration fits the measured output to a known input, usually by least squares; zero and span adjustments are standard.
- Error propagation: if y = f(x1, x2), the uncertainty u_y² = Σ (∂f/∂x_i)² u_i² for independent inputs.
- Environmental effects (temperature, humidity) require compensation.

**Exam tip:** Quoting a result: y ± u with the same units and confidence level - never omit the uncertainty.

## Units and standards
- SI units are used throughout: metre, kilogram, second, newton, pascal, ampere.
- Common conversions: 1 bar = 100 kPa; 1 rpm = 0.1047 rad/s; 1 kgf = 9.81 N.
- Industrial interfaces: 4-20 mA current loop (noise-immune), 0-10 V voltage, and digital buses.
- Sensor datasheets specify all characteristics at a reference temperature and supply.

**Exam tip:** The 4-20 mA loop is popular because a broken wire reads 0 mA - a detectable fault.

## Quick self-check
1. Define sensitivity. - The change in output per unit change in input.
2. What is the difference between accuracy and resolution? - Accuracy is the closeness to the true value; resolution is the smallest detectable change.
3. What does a time constant of 0.5 s mean? - The response reaches 63.2% of its final value in 0.5 s.
