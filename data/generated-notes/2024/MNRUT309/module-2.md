# Fundamentals of Instrument Technology (MNRUT309) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers transducers and sensors as used in robotics: static and dynamic characteristics, classification of sensors, and the working of proximity, force, piezoelectric and tactile sensors.

## Static and dynamic characteristics
**Static characteristics** describe steady-state behaviour:
- **Sensitivity:** output change per unit input.
- **Linearity:** closeness to a straight-line response.
- **Accuracy/precision:** trueness and repeatability.
- **Resolution:** smallest detectable change.
- **Hysteresis and dead band:** different readings for increasing versus decreasing input.
- **Range, span, drift and offset.**

**Dynamic characteristics** describe the response to changing inputs:
- **Time constant and response time.**
- **Bandwidth and frequency response.**
- **Damping ratio and overshoot.**
- **Settling time.**

**Exam tip:** be ready to define any four characteristics with one-line examples.

## Classification of sensors
Sensors are classified by:
- **Measured quantity:** temperature, pressure, force, position, light.
- **Working principle:** resistive, capacitive, inductive, piezoelectric, photoelectric.
- **Output:** analog or digital.
- **Active/passive:** needs excitation or generates its own signal.
- **Contact/non-contact.**

## Proximity sensors
A proximity sensor detects the presence of an object without touching it.

**Eddy current proximity sensor:** a coil driven by an AC oscillator creates a high-frequency magnetic field; when a conductive target enters the field it induces eddy currents, changing the coil's impedance (energy loss), and the circuit measures that change. It works best with metals (less sensitive to non-ferrous ones), has no moving parts and a fast response, and is used for position detection, speed sensing and counting.

**Inductive proximity sensor:** a high-frequency oscillator feeds a coil on a ferrite core; a metal target entering the field changes the oscillator amplitude, and a Schmitt trigger converts that into a digital output. It detects only metallic targets and is robust in harsh industrial environments.

**Capacitive proximity sensor:** the target forms one plate of a capacitor with the sensor electrode; dielectric changes shift the oscillator frequency/amplitude. It detects metals and non-metals, including liquids and plastics, but is affected by humidity.

**Exam tip:** for each proximity type, state "what changes - oscillator amplitude/impedance/frequency - and what target it detects".

## Force sensor
A force sensor converts force into an electrical signal - load cells use strain gauges in a bridge (ΔR/R = G·ε), and piezoelectric types produce charge under load. Used in weighing, robot grippers for grasp control and haptic feedback. Quarter-bridge output: Vo ≈ Vex·(ΔR/4R).

## Piezoelectric sensor
Certain crystals (quartz, PZT) generate charge when stressed: Q = d·F, where d is the piezoelectric charge constant. They respond to dynamic forces only (charge leaks away under static load), are very stiff and fast, and are used for vibration, impact, ultrasonic transducers and tactile sensing. They need charge amplifiers.

**Exam tip:** the "dynamic only" limitation is a favourite short-answer point.

## Tactile and touch sensors
- **Touch/contact sensor:** binary detection of contact - microswitch, capacitive touch, conductive pad.
- **Tactile sensor:** measures distributed contact pressure across an array - resistive, capacitive, piezoelectric or optical arrays - giving a robot a sense of feel for grasping and surface recognition.

Robotic-skin applications include safe human interaction, slip detection and shape recognition.

## Quick self-check
1. What changes when a metal target approaches an inductive proximity sensor? The oscillator amplitude/coil impedance changes, triggering the output.
2. Why do piezoelectric sensors suit vibration but not static force? Charge decays under constant load.
3. Define sensitivity. Output change per unit input change.
