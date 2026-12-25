# Robotics Engineering (MR302) - Module 3
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Actuators move the joints, and sensors give the robot knowledge of its state and environment. This module covers electric, hydraulic and pneumatic drives, common sensors, and vision.

## Actuators
- DC servo motor: a permanent-magnet motor with a commutator; speed is controlled by armature voltage, and torque by current. It needs gearing to give torque at low speed.
- Brushless DC and AC servo motors: electronic commutation, higher reliability and precision.
- Stepper motor: open-loop incremental positioning, useful for light-duty axes.
- Hydraulic actuators: high force/torque, stiff, used in heavy robots.
- Pneumatic actuators: fast, cheap, compliant, but hard to position precisely.

Gearboxes (harmonic drive, cycloidal, planetary) reduce speed and multiply torque. Backlash and compliance affect accuracy.

## Sensors
- Position: incremental and absolute encoders, resolvers (analogue rotary transformer), potentiometers.
- Velocity: tachometers.
- Force/torque: strain-gauge load cells, six-axis force sensors at the wrist.
- Proximity and tactile: inductive, capacitive, optical, ultrasonic; whisker and tactile arrays.
- Range: laser scanners, ultrasonic, infrared, stereo vision.
- Inertial: accelerometers and gyroscopes (IMU).
- Vision: CCD/CMOS cameras, lighting, frame grabbers, and image processing for inspection, bin picking and guidance.

## Encoders
An incremental encoder has two channels A and B in quadrature plus an index; resolution depends on the number of slots, and direction is found from the phase order. An absolute encoder outputs a unique code for each position, so position is known at power-up. Resolvers give absolute analogue angle via sin/cos windings.

## Signals and interfacing
Sensors connect via analogue (0-10 V, 4-20 mA), digital (I/O), serial (RS-232/485) or fieldbus (CAN, EtherCAT, Profibus). Signal conditioning includes amplification, filtering and isolation; noise, grounding and shielding matter in an industrial environment.

## Vision systems
The chain is illumination - camera - frame grabber - preprocessing - segmentation - feature extraction - classification/pose estimation. Lighting design is often the most important practical factor.

## Quick self-check
1. Which encoder knows position at power-up? - The absolute encoder.
2. What does a resolver output? - Sin/cos analogue signals giving absolute angle.
3. Which actuator gives the highest stiffness? - Hydraulic.

## Selection criteria
Choose actuators by payload, speed, accuracy, stiffness, duty cycle, cost and environment. Sensors are chosen by range, resolution, bandwidth, robustness and cost.
