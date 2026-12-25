# Sensors And Actuators For Robots (RAT292) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers the sensors that let a robot interact with its environment: force, torque, touch, proximity, and range. These exteroceptive measurements are the basis for grasping, assembly, and navigation.

## Strain gauges and force/torque sensing
A strain gauge is a resistive element bonded to a surface; its resistance changes with strain.

- Gauge factor GF = (ΔR/R)/(ΔL/L) ≈ 2 for metal foil gauges.
- A Wheatstone bridge converts the small resistance change to a voltage; a quarter, half, or full bridge gives increasing sensitivity and temperature compensation.
- A six-axis force/torque sensor uses multiple gauge bridges on a compliant structure to measure Fx, Fy, Fz, Mx, My, Mz at the wrist.
- Applications: force-controlled assembly, polishing, human-collaborative safety, and haptic feedback.

**Exam tip:** With a full bridge and equal gauges, V_out = V_exc · GF · ε - the excitation stability directly affects accuracy.

## Tactile and contact sensors
- Contact switches: binary touch detection.
- Piezoresistive tactile arrays: pressure distribution over a pad for grasp control.
- Capacitive tactile sensors: high sensitivity, good for light contact.
- Optical tactile sensors (e.g. camera-based): rich shape information for delicate manipulation.
- Use in grasping: detect slip, control grip force, determine contact location.

**Exam tip:** For fragile objects, close the loop on force or slip rather than position.

## Proximity sensors
Proximity sensors detect nearby objects without contact.

- Inductive: detects only metals, short range (mm), robust in industry.
- Capacitive: detects metals and dielectrics, including liquids and plastics.
- Hall-effect: detects magnetic field, used for rotor position and end stops.
- Photoelectric: through-beam, retro-reflective, or diffuse, long range.
- Ultrasonic: works in air, range up to metres, wide beam.

**Exam tip:** Inductive sensors ignore a plastic part - choose capacitive or photoelectric for non-metals.

## Range and distance sensors
- Ultrasonic: d = v t/2 with v ≈ 343 m/s; affected by temperature and soft surfaces.
- Infrared: triangulation for short range.
- Lidar: laser time-of-flight or phase shift, high resolution and long range; used in mobile robots.
- Stereo camera and structured light: 3D measurement by triangulation.
- Radar: robust to weather, used outdoors.
- Sensor choice depends on range, target material, environment, and update rate.

**Exam tip:** Ultrasonic sensors miss soft or angled surfaces; lidar needs a reflective target for reliable returns.

## Environmental and other sensors
- Temperature: thermocouple, thermistor (NTC resistance falls with temperature), RTD (PT100, precise and linear).
- Pressure: piezoresistive, capacitive, and strain-gauge types.
- Inertial: accelerometer, gyroscope, magnetometer for heading and attitude.
- Vision: cameras for object recognition, visual servoing, and inspection.
- Gas, humidity, and microphone sensors support specialised service robots.

**Exam tip:** Thermistors are cheap and sensitive but non-linear; RTDs are linear and stable but slower and costlier.

## Quick self-check
1. What does a strain gauge measure? - Strain, through a change of resistance.
2. Which proximity sensor detects only metals? - The inductive type.
3. Write the ultrasonic distance formula. - d = v t/2.
