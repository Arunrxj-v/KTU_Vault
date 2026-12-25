# Measurements and Instrumentation (EE208) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers transducers - devices that convert one physical quantity into another - and the cathode-ray oscilloscope, the most versatile measurement instrument. It classifies transducers, describes the common sensing principles, and explains CRT construction, deflection systems, probes and specialised oscilloscopes.

## Transducers: classification
A transducer converts a non-electrical quantity into an electrical signal (a sensor is the sensing element; a transducer is the complete converter).
- Active (self-generating): thermocouple, piezoelectric, photovoltaic.
- Passive (external power needed): RTD, strain gauge, LVDT, capacitive.
- Also classified as analog/digital and primary/secondary.
- Selection criteria: range, sensitivity, accuracy, linearity, dynamic response, environment and cost.

## Strain gauges
A bonded foil or semiconductor gauge changes resistance with strain: delta R/R = G * epsilon, where G is the gauge factor (about 2 for metal foil, much higher for semiconductor). Gauges form quarter, half or full Wheatstone bridges to convert small resistance changes into voltage output, and are used for force, torque and pressure measurement.

## Force and displacement transducers
- Force: load cells using strain gauges or piezoelectric crystals (charge proportional to force).
- Displacement: potentiometric, capacitive, inductive (LVDT - linear variable differential transformer, an AC output proportional to core displacement, with good linearity and no contact), and strain-gauge types.

## RTD, LVDT, thermocouple, hot-wire anemometer, piezoelectric
- RTD: metal resistance rises with temperature, R = R0 (1 + alpha T). Platinum RTDs are stable and accurate but slow.
- Thermocouple: two dissimilar metals generate an emf proportional to the junction temperature difference (Seebeck effect) - rugged, wide range, low output needing cold-junction compensation.
- Hot-wire anemometer: a heated wire's cooling rate depends on fluid velocity; used for gas flow.
- Piezoelectric transducer: quartz crystal develops charge under force - high-frequency dynamic measurements.

## Oscilloscope: CRT and deflection systems
- CRT: electron gun (heater, cathode, grid, accelerating anodes), vertical and horizontal deflection plates, and a phosphor screen.
- Vertical system: attenuators and amplifiers scale the input.
- Horizontal system: time-base (sweep generator) or external input; triggering synchronises the display.
- Delay lines allow viewing the leading edge of fast signals; probes (1X, 10X) increase input impedance and reduce loading.
**Exam tip:** Know the block diagram and the functions of trigger, time/div and volts/div.

## Specifications and measurement techniques
Specifications include bandwidth, rise time (tr ~ 0.35/bandwidth), sensitivity, input impedance, maximum input voltage and sweep accuracy. Measurements: amplitude, period/frequency, phase difference, rise time and pulse width.

## Special oscilloscopes
- Storage oscilloscope: retains a trace for transients and single events (digital storage types sample and reconstruct).
- Sampling oscilloscope: samples a repetitive signal at successive points over many cycles, allowing bandwidths far beyond the CRT's baseband capability.

## Quick self-check
1. Distinguish active and passive transducers. - Active generate an electrical output directly; passive require external excitation.
2. What is the gauge factor? - The fractional resistance change per unit strain.
3. Why does a thermocouple need cold-junction compensation? - Its emf depends on the temperature difference between junctions, so the reference junction must be known.
