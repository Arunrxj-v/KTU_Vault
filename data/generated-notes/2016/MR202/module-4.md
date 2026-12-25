# Sensors And Actuators(Mc) (MR202) - Module 4
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Sensors detect position, pressure, flow and other quantities and feed them back to the controller. This module covers pneumatic proximity sensors, special sensors, and the electrical and pneumatic signal standards used in process control.

## Sensor fundamentals
A sensor converts a physical quantity into a usable signal. Terms: range, sensitivity, resolution, accuracy, repeatability, hysteresis and response time. Sensors can be contact or non-contact, analogue or digital, and active or passive.

## Pneumatic proximity sensors
- Backpressure sensor: air escapes through a nozzle; as an object approaches, the gap closes and the back pressure rises. This pressure change is detected by a pressure switch. Range is small (a few millimetres).
- Cone-jet proximity sensor: an air jet from a conical nozzle spreads out; an object near the jet deflects the flow and changes the pressure at a sensing port. It is a non-contact detector with a somewhat larger range.
- Interruptible jet sensor: a supply jet is aimed at a receiver port. Normally the receiver senses pressure; if an object interrupts the jet, the received pressure drops. It can detect objects several centimetres away and is insensitive to the object material.

**Past KTU question:** Investigate backpressure sensor; investigate cone jet proximity sensor; explain the working of the interruptible jet sensor.

## Special sensors
- Inductosyn: an inductive position measuring device with a scale winding and a slider winding. A high-frequency excitation produces an output whose phase (or amplitude) varies with linear position. It gives very high resolution and is used in machine tools and aerospace.
- Electric tachometer: measures speed from an electrical generator or pulse train.
- Thermocouples and RTDs measure temperature in process control.

**Past KTU question:** Explain about Inductosyn.

## Signals and standards
- Pneumatic analogue: 3-15 psi (0.2-1 bar), with a 3 psi offset for a live zero.
- Electrical analogue: 4-20 mA current loop (live zero at 4 mA), 0-10 V, 1-5 V.
- Digital: discrete 24 V DC signals, fieldbus and HART for smart instruments.
Current loops are preferred over voltage because they are immune to voltage drops along long cables.

**Past KTU question:** Write a short note on signals and standards used in process control pneumatics.

## Position, speed and force sensing
Limit switches and reed switches detect end positions. Proximity sensors (inductive, capacitive, optical, pneumatic) detect presence. Linear potentiometers and LVDTs measure displacement; load cells measure force; flow meters measure discharge. In a closed loop, the controller compares the measured value with the setpoint and drives a valve to reduce the error.

## Quick self-check
1. What happens to back pressure as an object approaches the nozzle? - It rises.
2. Why is 4-20 mA preferred over voltage signals? - Current loops are immune to cable voltage drops.
3. What does an Inductosyn measure? - Linear or angular position with high resolution.
