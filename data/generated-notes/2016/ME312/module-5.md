# Metrology and Instrumentation (ME312) - Module 5
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module introduces mechanical measurement systems, instruments for motion and dimension measurement, and the measurement of strain and stress.

## Introduction to mechanical measurement
A measurement system consists of a sensing element (transducer), a signal-conditioning element, a processing element and a display/recording element. Mechanical measurements are characterised by **range**, **sensitivity**, **linearity**, **hysteresis**, **resolution**, **accuracy** and **bandwidth**. The choice of instrument depends on the quantity, magnitude, frequency content and environment.

## Motion and dimension measurement
- **Potentiometer:** a resistive track with a sliding contact; output voltage is proportional to displacement. Simple and cheap, but has wear, finite resolution and loading errors.
- **LVDT (Linear Variable Differential Transformer):** a primary coil and two secondary coils with a movable soft-iron core. The secondaries are connected in opposition, so the output (amplitude and phase) is proportional to core displacement, zero at the centre. Advantages: high sensitivity, frictionless, good linearity, robust. Used for dimensional gauging and position feedback.
- **Capacitance gauge:** displacement changes the capacitance between plates, C = epsilon A/d; used for very small displacements and surface measurement.
- **Photoelectric and optical devices:** measure position or count using light sensors.
- **Velocity/acceleration:** tachometers and piezoelectric accelerometers measure motion derivatives.

## Strain and stress measurement
**Strain gauges** convert strain into a resistance change:
delta R / R = G * epsilon
where G is the gauge factor (about 2 for metal foil gauges, up to 100+ for semiconductor gauges).
A bonded foil gauge is cemented to the surface; as the part deforms, the grid stretches and its resistance changes. Gauges are arranged in **Wheatstone bridge** circuits with a dummy gauge for temperature compensation and for quarter-, half- or full-bridge configurations, which multiply sensitivity and compensate for temperature.
**Stress** is obtained from strain using Hooke's law: sigma = E * epsilon for uniaxial loading; for plane stress with unknown directions, **strain rosettes** (three gauges at 0, 45 and 90 degrees) are used with the generalised equations to find principal strains and stresses.
Applications: stress analysis of structures, machine parts, load cells, fatigue testing and residual stress measurement.

## Quick self-check
1. Why is an LVDT preferred over a potentiometer?
   - It is frictionless with no wear, has higher sensitivity and better resolution.
2. Define gauge factor.
   - The ratio of fractional resistance change to strain, G = (delta R/R)/epsilon.
3. Why is a Wheatstone bridge used with strain gauges?
   - To convert small resistance changes into measurable voltage and to compensate temperature effects.
