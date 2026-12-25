# Basics Of Robotics (RAT281) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers the sensing side of robotics: what sensors measure, how they are characterised, and which sensor types are used for position, range, force, and vision. Sensors close the loop between the robot and its environment.

## Sensor classification and characteristics
Sensors convert a physical quantity into a usable signal.

- Proprioceptive sensors measure internal state (joint angle, velocity, current); exteroceptive sensors measure the environment (range, vision, force).
- Static characteristics: range, sensitivity, resolution, accuracy, linearity, hysteresis, repeatability, and offset.
- Dynamic characteristics: response time, bandwidth, and damping.
- Passive sensors (e.g. encoders) draw no energy from the measured object; active sensors (e.g. ultrasonic, lidar) emit energy.
- Signal conditioning (amplification, filtering, ADC) is usually required.

**Exam tip:** Accuracy and repeatability are different: a robot can be repeatable but inaccurate if consistently offset.

## Position, velocity and displacement sensors
- Potentiometer: simple analogue voltage proportional to angle, but resistive wear and limited accuracy.
- Optical incremental encoder: two channels A and B in quadrature give counts and direction; resolution = 360°/(lines per rev × 4) with quadrature decoding; an index channel gives absolute reference.
- Absolute encoder: Gray-coded discs give position without homing.
- Resolver: robust analogue electromagnetic sensor giving sine/cosine of the shaft angle, decoded by a resolver-to-digital converter.
- Tachometer: voltage proportional to speed for velocity feedback.
- LVDT: linear variable differential transformer for small-range linear displacement with high resolution.

**Exam tip:** Quadrature counts four edges per line, so resolution is four times the line count.

## Range, proximity and force sensors
- Ultrasonic: time of flight t gives distance d = v t/2, with v ≈ 343 m/s in air; cheap but wide-beam.
- Infrared proximity: reflective intensity, short range.
- Lidar: laser scanning for precise maps.
- Strain-gauge force/torque sensor: Wheatstone bridge converts strain to voltage; a 6-axis sensor measures forces and moments at the wrist.
- Tactile sensors: arrays for contact location and pressure in grasping.
- Current sensing in motors estimates force without a force sensor.

**Exam tip:** Time-of-flight always needs the factor 2, because the wave travels to the object and back.

## Robot vision
Vision systems add rich exteroceptive information.

- Components: camera, illumination, frame grabber, and processing.
- Image formation: perspective projection with the pinhole model; intrinsic parameters (focal length, principal point) and extrinsic parameters (camera pose) are obtained by calibration.
- 2D techniques: thresholding, edge detection, blob analysis, template matching.
- 3D techniques: stereo vision, structured light, time-of-flight cameras.
- Applications: inspection, bin picking, visual servoing, and navigation.

**Exam tip:** Calibration converts pixels into millimetres - without it, measurements are only relative.

## Sensor selection and fusion
- Select by task: range, accuracy, bandwidth, robustness, cost, and environment.
- Redundant or complementary sensors are fused with Kalman filters or weighted averaging.
- Encoders give accurate short-term motion; vision gives absolute but slower information - fusing them gives both.
- Noise, drift, and failure detection must be handled.

**Exam tip:** A Kalman filter predicts with the motion model and updates with the measurement - the classic encoder-vision fusion tool.

## Quick self-check
1. What is the difference between accuracy and repeatability? - Accuracy is closeness to the true value; repeatability is closeness of repeated measurements.
2. How is ultrasonic distance computed? - d = v t/2.
3. What does quadrature decoding provide? - Direction and four counts per encoder line.
