# Aerospace Engineering And Navigation Instrumentation (IC463) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Attitude and heading systems combine sensors to answer "where am I pointing?" and present that answer to the crew and to automatic flight control. This module covers attitude determination, display symbology, autopilot control and the digital avionics that tie everything together.

## Attitude and heading reference
- Attitude is the orientation of the aircraft body axes relative to the local horizontal (pitch, roll); heading is the angle between the nose direction and north.
- AHRS (attitude and heading reference system) fuses gyros, accelerometers, magnetometers and air data, usually with a Kalman filter.
- Magnetic heading comes from a flux valve; true heading adds magnetic variation.
- Redundancy: multiple inertial reference units allow voting and fault isolation.

**Exam tip:** Pitch is about the lateral axis, roll about the longitudinal axis, yaw about the vertical axis.

## Flight displays
- Primary flight display (PFD): attitude indicator, airspeed, altitude, vertical speed, heading, flight director and autopilot mode annunciation.
- Navigation display (ND): route, waypoints, weather radar, TCAS traffic, terrain.
- Engine indication and crew alerting (EICAS) and multifunction displays complete the glass cockpit.
- HUD projects flight data into the pilot's forward field of view.
- Standard symbology: blue sky/brown ground, pitch ladder, flight-path vector.

**Exam tip:** A "blue over brown" attitude display is universal - describe the moving elements (aircraft symbol fixed or moving horizon) correctly.

## Autopilot and flight control
- The autopilot is a feedback control system: sensors → error → controller → actuator.
- Inner loops stabilise pitch rate, roll rate or yaw rate; outer loops control altitude, heading and speed.
- Autopilot modes: heading hold, altitude hold, vertical speed, ILS approach (localiser + glide slope), autoland with redundancy.
- Flight director shows the commands without engaging the servos.
- Fly-by-wire replaces mechanical linkage with computers and electrical signalling, with envelope protection and multiple redundancy.

**Exam tip:** Know the difference between flight director (guidance) and autopilot (guidance plus actuation).

## Avionics data buses
- ARINC 429: unidirectional, point-to-point, 32-bit words, widely used in civil aviation.
- MIL-STD-1553B: bidirectional multiplex bus, command/response, used in military aircraft.
- AFDX/Ethernet in modern airliners provides high bandwidth with deterministic virtual links.
- Displays and sensors exchange data through these buses under configuration control.

## Quick self-check
1. What sensors does an AHRS combine? - Gyros, accelerometers, magnetometer and often air data.
2. Difference between flight director and autopilot? - The director displays commands; the autopilot also actuates the controls.
3. What is ARINC 429? - A point-to-point digital avionics bus carrying 32-bit words.
