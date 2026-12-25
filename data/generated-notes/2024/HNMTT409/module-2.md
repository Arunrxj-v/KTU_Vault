# Micro Mechatronic Systems (HNMTT409) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Micro sensors convert physical quantities into electrical signals at small scale. This module covers sensing principles and the specifications that describe them.

## Sensor Characteristics
Specifications describe how a sensor behaves.
- Sensitivity is the slope of output versus input; resolution is the smallest detectable change.
- Accuracy is closeness to truth, precision is repeatability, and linearity measures deviation from a straight line.
- Offset and drift require calibration; hysteresis is the loop between increasing and decreasing inputs.
- Bandwidth and noise set the achievable resolution.
- A figure of merit summarises the trade-off between resolution, bandwidth and power.

## Piezoresistive and Capacitive Sensing
These two transduction principles dominate MEMS.
- Piezoresistive: strain changes resistance through the gauge factor; simple readout but temperature-dependent and power-hungry.
- Capacitive: motion changes capacitance as C = epsilon A / d; high sensitivity and low power but needs shielding and small-signal readout.
- A differential capacitive comb drive rejects common-mode effects.
- Readout electronics often set the overall noise floor.
- Wheatstone bridges convert resistance changes into measurable voltages.

## Inertial Sensors
Accelerometers and gyroscopes use proof masses.
- Accelerometers measure the force m a on a suspended mass, typically via capacitance change.
- Gyroscopes detect the Coriolis force 2 m v x Omega, requiring drive-mode oscillation.
- Noise density and bias instability limit performance; consumer and navigation grades differ by orders of magnitude.
- Applications include phones, drones, automotive safety and stabilisation.
- Temperature compensation is essential because bias and scale factor drift with temperature.

## Pressure, Flow and Bio-sensors
Many physical quantities have micro-scale solutions.
- Pressure sensors use a membrane whose deflection changes capacitance or resistance; absolute and gauge types differ by their reference cavity.
- Microfluidic flow sensors use thermal anemometry or pressure drop.
- Biosensors transduce binding events by electrochemical, optical or cantilever methods.
- Packaging and biocompatibility dominate applicability.
- Selectivity matters as much as sensitivity for biosensors operating in complex fluids.

## Quick self-check
1. **What is the difference between accuracy and precision?** Accuracy is closeness to the true value; precision is repeatability.
2. **What physical effect does a gyroscope detect?** The Coriolis force.
3. **Why is a differential capacitive sensor preferred?** It rejects common-mode disturbances.
