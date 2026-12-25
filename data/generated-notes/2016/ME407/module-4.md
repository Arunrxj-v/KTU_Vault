# Mechatronics (ME407) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module looks at modern mechatronic systems: micro-electro-mechanical systems (MEMS) and how they are fabricated, their use as pressure sensors, accelerometers and gyroscopes (including biomedical devices), and mechatronics in automobiles and robotics.

## MEMS fabrication: deposition and lithography
MEMS are microscopic mechanical structures made with integrated-circuit-style processes.
- **Deposition** adds thin films: chemical vapour deposition (CVD), physical vapour deposition (sputtering/evaporation), oxidation and epitaxy. Films may be polysilicon, silicon dioxide, silicon nitride or metals.
- **Lithography** transfers a pattern: coat photoresist, expose through a mask (UV), develop, then etch. Photoresist can be positive (exposed area dissolves) or negative (exposed area remains).

## Micromachining methods
- **Bulk micromachining:** etching the silicon substrate to form cavities and membranes, using anisotropic etchants such as KOH or TMAH (which exploit crystal-plane-dependent etch rates) or isotropic HF-based etches.
- **Surface micromachining:** building structures layer by layer on top of the wafer, with a sacrificial layer (e.g., oxide) later dissolved to release movable parts (e.g., polysilicon).
- **Deep reactive ion etching (DRIE):** highly directional plasma etch alternating with protective polymer deposition (Bosch process) to cut deep, almost vertical trenches - used for high-aspect-ratio structures.
- **LIGA:** Lithographie, Galvanoformung, Abformung - thick X-ray lithography, electroplating and moulding, giving very tall, precise metal or polymer microstructures.

## MEMS pressure sensor, accelerometer and gyroscope
- **Pressure sensor:** a thin silicon diaphragm with piezoresistors in a Wheatstone bridge; pressure bends the diaphragm, changing resistance and producing a bridge voltage.
- **Accelerometer:** a proof mass suspended by springs; acceleration displaces it, and the displacement is sensed capacitively, piezoresistively or piezoelectrically. Used in airbags, phones and vehicle stability systems.
- **Gyroscope:** measures angular rate using a vibrating proof mass and the Coriolis force - drive it to vibrate in one direction, and rotation produces a perpendicular Coriolis deflection that is sensed capacitively.

## MEMS for biomedical applications
Examples include lab-on-a-chip devices, microfluidic pumps and valves, DNA/chemical microarrays, pressure sensors for catheters, implantable sensors, ultrasonic transducers and micro-needles. Advantages: small size, low sample volume, low cost from batch fabrication and high sensitivity.

## Mechatronics in automobiles
A modern car is a network of mechatronic subsystems. Sensors measure speed, wheel speed, steering angle, yaw, throttle, pressure and oxygen; the **ECU** (electronic control unit) processes these and commands actuators. Examples:
- **ABS** - wheel-speed sensors detect locking; the ECU modulates brake pressure to keep slip near the optimum, preserving steering.
- **Cruise control** - closed-loop speed control that adjusts throttle.

## Mechatronics in robotics
Robots combine mechanical structure, actuators (servo motors, steppers, hydraulic drives), sensors (encoders, force/torque, vision, proximity) and a controller. Drives include electric servo drives for accuracy, hydraulics for heavy payloads and pneumatics for simple pick-and-place. Sensor feedback closes the loop for trajectory, force and vision control.

**Exam tip:** for MEMS questions, always name the process steps in order (deposition - lithography - etch - release) and give the sensing principle of the device.

## Quick self-check
1. What is the role of a sacrificial layer? - It is deposited, structured, then removed to release movable MEMS parts.
2. Which effect does a piezoresistive pressure sensor use? - Change in resistance of the diaphragm gauges with strain, read by a bridge.
3. What does a gyroscope measure? - Angular rate, via the Coriolis force on a vibrating mass.
