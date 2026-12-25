# Fundamentals of Instrument Technology (MNRUT309) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module treats temperature, motion and range sensing in robotics: thermistors and thermocouples, encoders, LVDT, accelerometer, gyroscope and PIR sensor, plus range methods using RF beacons, ultrasonic ranging and reflective beacons.

## Thermistors
A thermistor is a temperature-sensitive resistor made of semiconductor oxide. **NTC** resistance decreases with temperature; **PTC** increases. The relation R(T) = R0·exp[B(1/T - 1/T0)] is exponential, so it is nonlinear but very sensitive. It is cheap, small and fast, used in thermostats, motor protection and battery packs. Self-heating limits accuracy unless the current is kept small.

**Exam tip:** NTC versus PTC and the divider measurement circuit are standard questions.

## Thermocouples
A thermocouple is two dissimilar metals joined at a measuring junction. The **Seebeck effect** produces an EMF proportional to the temperature difference between the measuring and reference junctions: E = S·(T - Tref), with S the Seebeck coefficient (µV/°C). Types K, J, T and E cover different ranges. They are wide-range, rugged and fast, but produce small signals and need cold-junction compensation and amplification. Used in furnaces, engines and industrial process control.

## Encoder sensors
Encoders convert angular or linear motion into digital pulses. **Incremental encoders** output A/B quadrature pulses (direction from phase order) plus an index; resolution is set by counts per revolution. **Absolute encoders** output a unique code (Gray code) per position, so position is known at power-up. Optical encoders use a slotted disc and a photo-detector; magnetic encoders use a magnetised disc and Hall sensors. Used for joint feedback and motor speed/position control.

## LVDT
A linear variable differential transformer has one primary and two secondary windings around a movable core. The secondaries are connected in opposition, so at the null (centre) position the output is zero; displacement produces a differential AC output proportional to displacement, with phase indicating direction. Advantages: contactless, high resolution, rugged and linear over a range. Used for small displacements, valve position and robot joints.

**Exam tip:** sketch the primary-secondary arrangement and explain the null position - a frequent 9-mark part.

## Accelerometer and gyroscope
- **Accelerometer:** measures proper acceleration - a proof mass deflects under acceleration and the deflection is sensed (capacitive, piezoelectric or piezoresistive). MEMS accelerometers are in phones and drones.
- **Gyroscope:** measures angular rate. MEMS types use vibrating structures whose Coriolis-induced motion is proportional to rotation rate. Combined with accelerometers in an IMU, they give orientation and motion estimates (with drift that needs fusion with other sensors).

## PIR sensor
A passive infrared sensor detects moving warm bodies: two pyroelectric elements behind a Fresnel lens see a difference in infrared when a person moves, generating a small voltage change. It is passive (emits nothing), detects motion rather than distance, and is used in security, lighting and occupancy sensing.

## Range sensors
- **Ultrasonic ranging:** send a chirp, measure the echo time; d = v·t/2 (v ≈ 343 m/s). Cheap, works in darkness, affected by surface angle and temperature.
- **RF beacons:** radio transmitters at known positions; the robot estimates distance from RSSI or time-of-flight, giving coarse localisation and range.
- **Reflective beacons:** landmarks (retro-reflective strips) detected by a rotating laser or camera; trilateration from known beacon positions gives precise robot position - the principle of beacon-based navigation.

**Exam tip:** distinguish active (ultrasonic, RF) from passive (PIR) sensing and mention trilateration for beacons.

## Quick self-check
1. What physical effect does a thermocouple use? The Seebeck effect.
2. How does an incremental encoder indicate direction? Through the phase order of the A/B quadrature channels.
3. Give the ultrasonic range formula. d = v·t/2.
