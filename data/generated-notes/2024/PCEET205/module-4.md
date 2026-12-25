# Measurements and Instrumentation (PCEET205) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module covers electronic instrumentation systems: sensors and transducers (temperature, flow, strain, speed, light), digital data acquisition and signal conditioning, CRO/DSO/harmonic analyzers, virtual instrumentation, and IoT for industrial processes.
## Instrumentation system and transducers
The block schematic: sensor/transducer → signal conditioning → ADC/data acquisition → processing → display/actuator.
- Sensors respond to the measurand; transducers convert the response into an electrical quantity.
- Signal conditioning amplifies, filters and linearizes it.
## Temperature transducers
- Thermistor: a semiconductor whose resistance falls sharply with rising temperature (negative temperature coefficient); high sensitivity, limited range.
- RTD (resistance temperature detector): a metal (platinum) whose resistance rises with temperature (positive coefficient); accurate and stable, but slower in response.
## Flow transducers
- Electromagnetic flowmeter: induced emf proportional to velocity (Faraday's law), for conductive liquids, with no obstruction.
- Ultrasonic flowmeter: transit-time or Doppler shift of sound in the flowing fluid; non-intrusive.
## Strain gauges
- Working principle: gauge factor relates fractional resistance change to strain, ΔR/R = GF × ε; bonded foil gauges in a Wheatstone bridge convert strain to voltage.
- Types: wire, foil, semiconductor; applications: load cells, torque and pressure measurement, structural monitoring.
## Angular speed and luminous intensity
- Angular speed: tachometer (DC/AC), magnetic or optical encoder pulses, or a stroboscope.
- Luminous intensity: photodiode or photocell output proportional to light, calibrated in candela.
## Digital data acquisition and signal conditioning
- Data acquisition: sampling, quantization and coding of analog signals; the sample rate must satisfy Nyquist (f_s > 2 f_max).
- Signal conditioning: amplification, filtering, isolation, linearization.
- PMU (phasor measurement unit): measures synchronized voltage and current phasors with GPS time stamps for wide-area monitoring (block schematic and description).
## CRO, DSO and harmonic analyzers
- CRO: electron gun, deflection plates and fluorescent screen; displays voltage versus time.
- DSO: digitizes and stores the input, enabling transient capture, measurement and analysis.
- Harmonic analyzer: separates a waveform into frequency components (Fourier analysis) to measure THD.
## Virtual instrumentation and IoT
- Virtual instrumentation: software (e.g. LabVIEW) plus modular hardware replaces a physical front panel; blocks: sensors → DAQ hardware → PC software → display/control.
- IoT and data analytics for industrial processes: sensors feed cloud platforms that monitor and optimize; smart-grid case study: smart meters, PMUs and analytics balance generation and demand, detect faults and integrate renewables.
**Exam tip:** for every transducer, state the measurand, the principle and one application.
## Quick self-check
1. Which temperature sensor has a negative temperature coefficient? Thermistor.
2. What is the Nyquist condition? f_s > 2 f_max.
3. What does a DSO add over a CRO? Digital storage and processing of the captured waveform.
