# Mechatronics (ME407) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces mechatronics as the synergistic integration of mechanical, electrical, electronic, control and software systems, and then treats the input side of that loop: sensors, their characteristics, and the signal-conditioning electronics that turn raw sensor outputs into usable digital values.

## Structure of a mechatronic system
A mechatronic system combines a mechanical plant, sensors, actuators, a controller (microcontroller/PLC), signal conditioning and software. In the loop, sensors measure the state, the controller compares it with a reference, and actuators act on the plant - as in a washing machine or a robot arm. **Exam tip:** draw the block diagram (plant - sensors - signal conditioning - controller - actuators) and explain one loop; this block diagram answers many part-A questions.

## Sensor characteristics
Static characteristics describe steady-state behaviour: range, span, accuracy, precision, sensitivity, resolution, linearity, hysteresis, drift and dead band. Dynamic characteristics describe response to changing inputs: time constant, response time, bandwidth, damping and rise time. A good sensor responds to the measurand, not to temperature, vibration or ageing.

## Temperature, flow and pressure sensors
- **Temperature:** RTD (platinum Pt100; resistance rises nearly linearly, R = R₀(1 + αT)), thermocouple (Seebeck emf, V = S(T_hot − T_cold), needs cold-junction compensation), thermistor (large, non-linear NTC/PTC change), bimetallic strip.
- **Flow:** orifice/venturi meters (differential pressure ∝ Q²), turbine, electromagnetic, ultrasonic and mass flow meters.
- **Pressure:** Bourdon tube, diaphragm and bellows, plus strain-gauge, piezoelectric and capacitive types.

## Displacement, position and proximity sensing
- **Magnetic:** Hall-effect sensor and reed switch respond to a magnet.
- **Inductive/eddy-current:** a coil's inductance changes when a metal target approaches; only metals are detected.
- **Capacitive:** detects any material whose dielectric constant differs from air; very short range.
- **Optical:** photodiode/phototransistor interrupted by the target.
- **Ultrasonic:** time of flight d = v t / 2, works for non-contact ranging on any material.
Choose by target material, range and environment.

## Encoders
An **incremental encoder** gives a train of pulses plus an index pulse; two channels A and B 90° apart give direction, and resolution = 360°/pulses per revolution. An **absolute encoder** outputs a unique code for every position, needing no reference run. **Gray code** is used because only one bit changes between adjacent positions, eliminating false readings during transition.

## Piezoelectric and acoustic emission sensors
The piezoelectric effect is the generation of charge by a crystal (quartz, PZT) when it is deformed; conversely, an applied voltage produces strain. Piezo sensors measure force, pressure, acceleration and generate ultrasound. **Acoustic emission (AE)** sensors are wide-band piezo devices that "listen" to high-frequency stress waves released by crack growth, fibre breakage or leakage - used for condition monitoring and structural health monitoring.

## Vibration sensors
All use a seismic mass on a spring-damper: piezoelectric accelerometers (charge ∝ acceleration), piezoresistive and capacitive (MEMS) types, and eddy-current proximity probes for shaft displacement. Mounting and resonance set the usable bandwidth.

## Signal conditioning
Sensors often give small, noisy, high-impedance signals, so conditioning is needed to amplify, filter, linearise, isolate and convert to digital. Common **op-amp configurations** are inverting (V₀ = −(Rf/Ri)Vi), non-inverting (V₀ = (1 + Rf/R1)Vi), buffer (impedance matching), differential and instrumentation amplifiers.

- **Current to voltage:** V = I R (transimpedance amplifier).
- **Resistance to voltage:** voltage divider or Wheatstone bridge.
- **Reactance to voltage:** oscillator/ac bridge for inductive or capacitive sensors.

**Wheatstone bridge:** balanced when R₁/R₂ = R₃/R₄; output V = Vs[(R₁/(R₁+R₂)) − (R₃/(R₃+R₄))]. It may be quarter, half or full bridge, and is standard for strain gauges.

**ADC/DAC:** an n-bit ADC has 2ⁿ levels and quantization error ≈ ±½ LSB; common types are flash, successive approximation and sigma-delta. DACs are often R-2R ladders. The **sampling theorem** requires fs ≥ 2 f_max (Nyquist rate), with an anti-aliasing low-pass filter before sampling.

**Exam tip:** for numericals, remember resolution = full-scale/(2ⁿ − 1) and bridge sensitivity formulas.

## Quick self-check
1. Why is Gray code preferred in absolute encoders? - Only one bit changes per step, so transition errors are avoided.
2. State the sampling theorem. - Sample at least twice the highest signal frequency, fs ≥ 2 f_max.
3. Which proximity sensor detects a plastic target? - Capacitive (inductive detects only metals).
