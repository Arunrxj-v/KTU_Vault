# MECHATRONICS (MET402) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
The last module looks at modern mechatronic systems: MEMS fabrication and devices, mechatronics in automobiles (ECU, ABS, cruise control) and mechatronics in robotics. It connects the sensors, actuators and controllers studied earlier to real systems.

## MEMS fabrication: deposition and lithography
- **Deposition**: CVD, PVD (sputtering, evaporation), thermal oxidation and epitaxy add thin films.
- **Lithography**: spin photoresist, align the mask, expose, develop - then etch or deposit to transfer the pattern.
- Bulk micromachining etches the substrate; surface micromachining builds on sacrificial layers.

## Micromachining: DRIE and LIGA
- **DRIE** (deep reactive ion etching) alternates etching and sidewall passivation (Bosch process) to produce deep, high-aspect-ratio silicon structures.
- **LIGA** combines X-ray lithography, electroplating and moulding to make tall, precise metal or polymer microstructures.
- Wet anisotropic etching (e.g. KOH) is a cheaper alternative for some shapes.

## MEMS pressure sensor, accelerometer and gyroscope
- **Pressure sensor**: a diaphragm with piezoresistors in a Wheatstone bridge, or a capacitive readout.
- **Accelerometer**: a proof mass on a suspension, sensed capacitively or piezoresistively.
- **Gyroscope**: a vibrating structure whose Coriolis force responds to rotation; the tuning-fork design is common for rate sensing.

## MEMS for biomedical applications
- Lab-on-chip microfluidics, pressure and flow sensors, micropumps, implantable sensors and biosensors.
- Advantages: tiny sample volumes, fast response, and low unit cost in volume.
- Examples: microfluidic chips for blood analysis, pressure sensors in catheters, and accelerometers in wearable monitors.

## Mechatronics in automobiles
- **ECU**: engine control unit managing injection and ignition from sensor inputs.
- **ABS**: wheel-speed sensors feed an ECU that modulates brake pressure to prevent wheel lock.
- **Cruise control**: closed-loop speed regulation using a throttle actuator.

## Mechatronics in robotics
- Sensors: encoders, force/torque sensors, vision and proximity.
- Drives: servo motors with gearboxes, sometimes pneumatic or hydraulic for heavy loads.
- The controller executes kinematics and trajectory planning, feeding the end effector.
- Industrial robot arms combine servo drives at each joint with encoders for closed-loop position control, while mobile robots add vision, LiDAR and IMUs for localisation.

## Quick self-check
1. What is the difference between bulk and surface micromachining? - Bulk etches into the substrate; surface builds structures on top using sacrificial layers.
2. Why is DRIE useful? - It gives deep, vertical, high-aspect-ratio features.
3. How does ABS work? - It senses wheel speed and modulates hydraulic pressure to keep wheels from locking.
