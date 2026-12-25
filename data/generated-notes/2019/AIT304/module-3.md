# Robotics And Intelligent System (AIT304) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers robot sensing and actuation: position and velocity sensors, sensor characteristics, cameras, motor types, PWM control, and hydraulic versus pneumatic actuators.

## Position and velocity sensors
Position sensors: potentiometers, encoders (incremental and absolute), LVDTs, and Hall-effect sensors. Velocity sensors: tachometers and differentiated encoder counts. Why velocity sensors exist: position sensors measure displacement, so velocity and acceleration must be estimated by differentiation, which amplifies noise and lags behind fast dynamics; dedicated velocity sensors give smoother, more direct feedback for control.
**Past KTU question:** Position sensors are not preferred to obtain the velocity and acceleration, reason.

## Sensor characteristics
Important characteristics: dynamic range (ratio of largest to smallest detectable input), linearity (constant sensitivity across the range), resolution (smallest detectable change), sensitivity, accuracy, precision, repeatability, hysteresis, drift, bandwidth and noise. These determine whether a sensor suits a robotic application.
**Past KTU question:** Define the terms Dynamic range, Linearity, and Resolution for a Sensor.
**Past KTU question:** Describe the important characteristics of sensors used in robotics.
**Past KTU question:** Explain the various sensor characteristics to be considered in the choice of the sensor for a robotic application.

## Cameras: CCD vs CMOS
CCD sensors transfer charge through a shared register, giving high uniformity and low noise but higher power consumption and cost, and they cannot integrate circuitry on-chip. CMOS sensors convert charge to voltage per pixel, allowing on-chip processing, lower power, faster readout and cheaper mass production, but historically more noise. Today CMOS dominates robotics.

**Past KTU question:** Compare CCD camera with CMOS Camera.

## Actuators: stepper vs servo motors
Stepper motors move in fixed increments (steps) driven by pulse trains, are cheap, hold position without feedback, but can lose steps under load. Servo motors are closed-loop DC/AC motors with encoders, giving smooth torque, higher speed and accuracy at higher cost.
**Past KTU question:** Differentiate between stepper motors and servo motors.

## Permanent magnet stepper motor
A permanent-magnet stepper has a magnetised rotor and stator phases wound in poles. Energising a phase attracts the rotor's magnetic poles, so switching phases in sequence rotates the rotor by one step. The step angle is 360°/(N × phases × poles arrangement); a common two-phase motor has 1.8° steps. Direction is set by the phase sequence.

**Past KTU question:** Explain with a neat circuit diagram the working principle behind a permanent magnet stepper motor.

## PWM for actuator control
Pulse Width Modulation switches a supply on and off at high frequency; the duty cycle D = ton/T controls the average voltage: Vavg = D · Vs. For DC motors, changing duty changes speed; for servos, pulse width encodes the target angle. PWM reduces power loss in the driver compared with linear regulation.
**Past KTU question:** Describe Pulse Width Modulation (PWM) and its role in actuator control.

## Hydraulic vs pneumatic actuators
Hydraulic actuators use incompressible oil: high force/torque, stiff and precise, high pressure, but heavy, leak-prone and needing pumps. Pneumatic actuators use compressed air: fast, light, cheap and clean, but compressible, springy, less precise and lower force. Choose hydraulics for high load and precision, pneumatics for fast lightweight pick-and-place.
**Past KTU question:** Compare the performance characteristics of a hydraulic and pneumatic actuator.

## Quick self-check
1. Which sensor directly measures angular velocity? - A tachometer.
2. At 50% duty cycle, what is the average voltage from 24 V? - 12 V.
3. Why is CMOS preferred in robotics today? - Lower power, on-chip processing, faster readout and lower cost.
