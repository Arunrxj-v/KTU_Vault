# Science Of Measurement (MR205) - Module 3
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Instrument behaviour is described by static and dynamic characteristics. This module covers zero-, first- and second-order devices, loading effects, and techniques such as inherent insensitivity, filtering and high-gain feedback.

## Static characteristics
Linearity, sensitivity, range, span, accuracy, precision, resolution, threshold, hysteresis, drift, repeatability, dead band and loading effect.

## Dynamic characteristics
The response of an instrument to a changing input is modelled as a differential equation of order n.
- Zero-order device: output follows input instantly, y = K x. Example: a potentiometer with negligible inertia, an ideal amplifier.
- First-order device: has inertia (thermal mass, RC circuit). Time constant tau and the response to a step is y = K x0 (1 - e^(-t/tau)). It reaches 63.2 per cent of the final value in one tau. Example: thermometer, RC filter.
- Second-order device: has mass and stiffness (spring-mass-damper, galvanometer). Parameters: natural frequency omega_n and damping ratio zeta. Steady-state response depends on frequency; resonance occurs near omega_n when zeta is small. Examples: accelerometer, pressure gauge with diaphragm.

**Past KTU question:** Write a note on zero order, first order and second order measuring devices.

**Exam tip:** For a step input, first order has no overshoot; second order overshoots if zeta < 1, with peak overshoot = exp(-pi zeta/sqrt(1 - zeta2)).

## Loading effects
The measuring instrument draws energy from the measured system and can change the quantity being measured. Input impedance should be high and output impedance low. In electrical measurement, a voltmeter of finite resistance loads a circuit; in mechanical measurement, stiffness of a probe can deform a soft workpiece.

**Past KTU question:** With a neat figure, explain high gain feedback.

## High-gain feedback
A measurement system with forward gain G and feedback H has overall sensitivity approximately 1/H when G is large: y/x = G/(1 + GH) -> 1/H for GH >> 1. Thus the response depends on the stable feedback element, not on variations in G, improving linearity, stability and bandwidth at the cost of reduced gain.

## Inherent insensitivity and signal filtering
Inherent insensitivity means designing the instrument so that it does not respond to an unwanted input, e.g. a balanced bridge insensitive to supply voltage variations, or a Wheatstone bridge temperature compensation. Signal filtering removes noise: low-pass filters remove high-frequency noise, high-pass remove drift, band-pass select a frequency range, and averaging or digital filtering smooth the signal.

**Past KTU question:** Explain the method of inherent insensitivity and signal filtering.

## Calibration and standards
Calibration compares the instrument with a reference standard whose uncertainty is small compared with the instrument's. It establishes the relation between input and output and the correction curve. Standards are primary (defined by physical constants), secondary (reference standards) and working standards.

## Quick self-check
1. What fraction of the final value does a first-order system reach in one time constant? - 63.2 per cent.
2. Which parameters describe a second-order system? - Natural frequency and damping ratio.
3. Why is high input impedance desirable? - It reduces loading of the measured system.
