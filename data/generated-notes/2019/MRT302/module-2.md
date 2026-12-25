# Robotics and Automation (MRT302) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module covers the sensing and actuation subsystem of robots: sensor classification and characteristics, internal and external sensors, camera technologies, and electric, hydraulic and pneumatic actuators with their drive and control methods.

## Sensor classification
Robot sensors convert physical quantities into signals usable by the controller.
- Classification by function: touch, force, proximity, vision.
- Internal sensors measure the robot's own state; external sensors measure the environment.
- Active sensors emit energy and measure the response (e.g., ultrasonic); passive sensors measure ambient energy (e.g., camera).
- Contact sensors require physical touch; non-contact sensors work at a distance.
**Exam tip:** Classify a given sensor on all axes (internal/external, contact/non-contact, active/passive); exam questions ask exactly that.

## Internal sensors
Internal sensors provide feedback for control.
- Position sensors: potentiometers, encoders (incremental and absolute), resolvers.
- Velocity sensors: tachometers, or velocity estimated from encoder pulses.
- Acceleration sensors: accelerometers based on MEMS masses.
- Force sensors: strain gauges and load cells at joints or the wrist.
**Exam tip:** Encoders measure position, and their pulse rate gives velocity; do not confuse the two.

## External sensors
External sensors perceive the environment and objects.
- Contact type: limit switches, tactile arrays, force-torque sensors at the end effector.
- Non-contact type: ultrasonic and infrared range finders, laser scanners, inductive/capacitive proximity sensors.
- Range sensors give distance; vision sensors give richer information but need more processing.
- Choice depends on range, accuracy, cost, and the material of the target.
**Exam tip:** Ultrasonic works on most materials; infrared reflectivity depends on the surface.

## Cameras and sensor characteristics
Vision sensors capture images for analysis.
- CCD cameras: high sensitivity and low noise, but higher power; CMOS cameras: low power, cheap, on-chip integration.
- Omnidirectional cameras use mirrors or fisheye lenses to see 360°, at the cost of distortion.
- Sensor characteristics: range, sensitivity, resolution, accuracy, precision, linearity, hysteresis, bandwidth and response time.
- Calibration corrects distortions and aligns camera coordinates with robot coordinates.
**Exam tip:** Distinguish accuracy (closeness to truth) from precision (repeatability); exam questions love that pair.

## Actuators: DC motors, H-bridge and PWM
Actuators convert control signals into motion.
- DC motors give continuous rotation proportional to voltage; torque–speed curves define the operating point.
- An H-bridge drives the motor in both directions by switching four transistors.
- Pulse width modulation controls average voltage by varying the duty cycle: `Vavg = D·Vs`.
- Feedback (encoders) closes the loop for speed and position control.
**Exam tip:** Sketch the H-bridge with four switches; avoid shoot-through by never turning on a same-side pair.

## Stepper motors and servos
These actuators offer discrete or closed-loop positioning.
- Stepper motors rotate in fixed steps (e.g., 1.8° per step) by exciting stator phases in sequence; open-loop position control with holding torque.
- Types: permanent magnet, variable reluctance, hybrid.
- Servo motors are DC or AC motors with position feedback and a controller; they respond to commanded angles.
- Steppers may lose steps under overload; servos detect and correct position error.
**Exam tip:** Step angle = `360°/(steps per revolution)`; microstepping reduces the effective step.

## Hydraulic and pneumatic actuators
Fluid power gives high force density.
- Hydraulic actuators use incompressible oil: high force and stiffness, but need pumps, valves, and have leakage and maintenance issues.
- Pneumatic actuators use compressed air: fast, clean and cheap, but compliant and less precise due to air compressibility.
- Control via directional valves, pressure regulators and flow controls; servo valves give proportional control.
- Applications: heavy payloads (hydraulic), pick-and-place and soft gripping (pneumatic).
**Exam tip:** Compare on force density, precision, cost and cleanliness; hydraulic wins force, pneumatic wins speed and simplicity.

## Quick self-check
1. What sensor measures joint position? Answer: An encoder (or potentiometer/resolver).
2. What does an H-bridge do? Answer: It reverses the polarity applied to a DC motor for bidirectional drive.
3. Why are pneumatic actuators less precise? Answer: Air is compressible, so position depends on load.

