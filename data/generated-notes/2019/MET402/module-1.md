# MECHATRONICS (MET402) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces mechatronics as the integration of mechanical, electrical, electronic and computer systems, and then concentrates on sensing: sensor characteristics, displacement/position/proximity methods, encoders, piezoelectric and vibration sensors. It closes with signal conditioning - op-amp circuits, bridge circuits, ADC/DAC conversion and the sampling theorem.

## Introduction to mechatronics and system structure
- Mechatronics is the synergistic combination of mechanical, electrical/electronic and control/computer engineering.
- Structure: mechanical plant → actuators → sensors → signal conditioning → controller → human-machine interface.
- Examples: robot arm, ABS braking, CNC machine, washing machine.

## Sensors: characteristics and common measurands
- Characteristics: range, sensitivity, linearity, accuracy, precision, resolution, hysteresis, drift, bandwidth and dynamic range.
- Temperature: RTD (Pt100), thermocouple, thermistor.
- Flow: orifice plate with differential pressure, turbine, electromagnetic, ultrasonic.
- Pressure: strain-gauge diaphragm, capacitive, piezoelectric.

## Displacement, position and proximity sensing
- Magnetic (Hall effect, reed switch), optical (photointerrupter, reflective), ultrasonic (distance), inductive (metal targets), capacitive (many materials) and eddy-current (conductive targets).
- Potentiometers and LVDTs give continuous displacement; LVDTs are contactless and robust.
- Choice depends on target material, range, resolution and environment.

## Encoders and piezoelectric/acoustic sensors
- **Incremental encoder**: A/B channels in quadrature give speed and direction; an index pulse marks the datum.
- **Absolute encoder**: a unique code for each position; Gray code changes only one bit per step, preventing false readings.
- **Piezoelectric sensors** produce charge when stressed - used for dynamic force, accelerometers and ultrasonic receivers.
- **Acoustic emission sensors** detect high-frequency elastic waves from cracks or leaks.

## Vibration sensors
- Principle: a seismic mass on a spring moves relative to the housing.
- Types: piezoelectric accelerometer, velocity transducer, proximity probe (displacement) and strain-gauge types.
- Selection depends on frequency range, sensitivity and mounting.

## Signal conditioning and op-amp configurations
- Need: amplification, filtering, impedance matching, linearisation, isolation and conversion.
- Op-amp circuits: inverting, non-inverting, differential, instrumentation amplifier, integrator, differentiator and active filters.

## Bridge circuits and voltage conversion
- Wheatstone bridge output \(V_o = V_s\left(\frac{R_3}{R_1+R_3} - \frac{R_4}{R_2+R_4}\right)\); quarter, half and full-bridge forms are used with strain gauges and RTDs.
- Current-to-voltage: sense resistor \(V = IR\) or transimpedance amplifier.
- Resistance-to-voltage: voltage divider or single-resistor excitation.
- Reactance-to-voltage: AC bridge or divider for capacitance and inductance.

## ADC, DAC and the sampling theorem
- ADC types: successive approximation, flash, sigma-delta; resolution and quantisation error matter.
- DAC types: R-2R ladder and weighted resistor.
- **Sampling theorem**: \(f_s > 2f_{max}\); an anti-aliasing filter must precede the sampler.

## Quick self-check
1. Why is Gray code used in absolute encoders? - Only one bit changes per step, so misreads are avoided at transitions.
2. What is the purpose of signal conditioning? - To amplify, filter, match and convert the sensor signal into a form the controller can read.
3. State the sampling theorem. - A signal must be sampled at more than twice its highest frequency to be reconstructed correctly.
