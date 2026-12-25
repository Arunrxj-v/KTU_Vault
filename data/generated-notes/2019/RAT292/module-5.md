# Sensors And Actuators For Robots (RAT292) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module ties sensors and actuators together: signal conditioning, data acquisition, real-time control, and integration into complete robotic systems. It ends with the practical issues that decide whether a design works outside the laboratory.

## Signal conditioning
Raw sensor signals rarely suit a controller directly.

- Amplification: bring the signal to the ADC range with a low-noise instrumentation amplifier.
- Filtering: low-pass to remove noise, high-pass to remove drift; an anti-aliasing filter before sampling is mandatory.
- Bridge circuits for resistive sensors; charge amplifiers for piezoelectric sensors.
- Linearisation for non-linear sensors (thermistors, LVDTs) by polynomial or lookup table.
- Isolation protects the controller from ground loops and high voltages.

**Exam tip:** Sample at least twice the highest signal frequency (Nyquist), and in practice 5-10 times for a clean reconstruction.

## Data acquisition and interfacing
- ADC: resolution in bits; LSB = V_ref/2^n; quantisation error ±0.5 LSB.
- Sampling and holding, multiplexing, and conversion time.
- Digital interfaces: GPIO, PWM, I2C, SPI, UART, CAN, EtherCAT for distributed robot axes.
- DAC and PWM for actuator commands; H-bridge and servo drives for power.
- Real-time deadlines: the control loop period must be guaranteed (jitter degrades stability).

**Exam tip:** A 12-bit ADC with 5 V reference has LSB = 1.22 mV - quote this when discussing resolution.

## Sensor fusion
Fusing several sensors gives better estimates than any single one.

- Complementary filters combine fast-but-drifting sensors (gyroscope) with slow-but-absolute ones (accelerometer, magnetometer).
- Kalman filter: predict with the motion model, update with measurements weighted by their uncertainty; used for localisation, attitude, and tracking.
- Encoder plus vision, IMU plus GPS, and force plus position are typical combinations.
- Outlier rejection and fault detection prevent a bad sensor from corrupting the estimate.

**Exam tip:** The Kalman gain trades trust in the model against trust in the measurement.

## Real-time control architecture
- Sense → estimate → plan → actuate, repeated at the control rate.
- Joint servo loops run in the drive at kHz rates; the trajectory layer runs at tens to hundreds of Hz.
- Communication latency and jitter must be bounded; EtherCAT and real-time Ethernet are common in industry.
- Watchdog timers and safety interlocks stop motion on fault.

**Exam tip:** Control bandwidth is limited by the slowest element in the loop - sensors, communication, or actuator dynamics.

## System integration and case study
A pick-and-place cell illustrates integration:

- Sensors: wrist camera for object pose, force sensor for grasp, encoders for joints, safety scanners.
- Actuators: six servo joints, a pneumatic gripper, conveyor motor.
- Controller: vision identifies the part; inverse kinematics plans the path; the servo loops track it; the force sensor verifies the grasp.
- Issues: calibration between camera and robot, latency of vision, object variability, and safety during human approach.
- Evaluation: cycle time, success rate, repeatability, and mean time between failures.

**Exam tip:** Most integration failures are calibration, timing, or wiring problems - not algorithmic ones.

## Quick self-check
1. Why is an anti-aliasing filter needed? - To remove frequencies above the Nyquist limit before sampling.
2. What does a Kalman filter do? - It fuses a motion model with noisy measurements to estimate the state optimally.
3. What is the LSB of a 10-bit ADC with a 5 V reference? - 5/1024 ≈ 4.9 mV.
