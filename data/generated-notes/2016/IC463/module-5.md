# Aerospace Engineering And Navigation Instrumentation (IC463) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Spacecraft and launch vehicles face navigation problems different from aircraft: no atmosphere for pressure sensing, very high dynamics, long ranges and no ground-based aids nearby. This module covers the sensors and systems used for space navigation, plus the telemetry and avionics architecture that delivers data to the ground.

## Launch vehicle navigation
- An inertial measurement unit (IMU) with gyros and accelerometers provides the primary navigation during ascent.
- Guidance computes required velocity-to-go and steering commands to reach the target orbit.
- Closed-loop guidance updates the trajectory using onboard computations, often aided by GNSS.
- Redundancy: multiple IMUs with voting protect against sensor failure.

**Exam tip:** Ascent navigation is essentially integrating specific force in an inertial frame - the same principle as Module 2, at far higher dynamics.

## Spacecraft attitude and orbit determination
- Star trackers compare camera images of star fields with a catalogue to give high-accuracy attitude.
- Sun sensors give coarse attitude reference and safe-mode pointing.
- Earth sensors (horizon sensors) determine nadir direction in low orbit.
- Reaction wheels, momentum wheels, magnetorquers and thrusters are actuators for attitude control.
- Ground-based ranging (Doppler, ranging tones) and GNSS give orbit determination; deep-space missions use the Deep Space Network.
- Kalman filters combine these measurements for the best estimate.

**Exam tip:** Distinguish attitude determination (orientation) from orbit determination (position and velocity).

## Telemetry, tracking and command
- Telemetry encodes sensor and housekeeping data into frames, then modulates a downlink carrier.
- Command links carry uplink instructions, often protected by authentication and error codes.
- Tracking provides range and range-rate through coherent transponders.
- Ground stations demodulate, decode, and distribute data to mission operations.

## Avionics architectures and buses
- Spacecraft avionics are built around fault-tolerant computers, often with radiation-hardened processors and triple redundancy.
- Data buses include MIL-STD-1553, SpaceWire, CAN and Ethernet variants.
- Time-tagged data, watchdog timers and safe modes protect the vehicle when communications are lost.
- Electrical power, thermal control and attitude control computers are tightly integrated.

**Exam tip:** Remember the "three segments" of a space system: space segment, ground segment and user segment - the same structure used in satellite navigation.

## Quick self-check
1. What does a star tracker measure? - Attitude by matching observed star patterns to a catalogue.
2. What actuator replaces propellant for routine attitude control? - Reaction/momentum wheels.
3. What is TT&C? - Telemetry, tracking and command, the communications link with the spacecraft.
