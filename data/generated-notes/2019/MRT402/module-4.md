# Autotronics (MRT402) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Vehicle intelligence equips a car with perception, computation and actuation so that it can understand its surroundings and assist or replace the driver. This module covers the basic structure, vision-based autonomous road vehicles, dynamic vision architecture, mobile robot vision in vehicle information systems, object detection, collision warning/avoidance and tyre pressure warning.

## Introduction and Basic Structure
- An intelligent vehicle is a mobile robot: sensors - perception - decision - actuation.
- Automation levels range from driver assistance to full automation.
- Core blocks: sensor suite (camera, radar, lidar, ultrasonic, GPS/IMU), computing platform, drive-by-wire actuators and human-machine interface.

## Vision-Based Autonomous Road Vehicles
- Cameras give rich colour and texture data at low cost; multiple cameras provide surround coverage.
- Lane detection uses edge extraction with Hough transform or polynomial fitting.
- Stereo or depth estimation gives obstacle distance; monocular depth relies on geometric cues.
- Challenges: illumination changes, weather, shadows and motion blur.

## Architecture for a Dynamic Vision System
- Pipeline: image acquisition - pre-processing - feature extraction - segmentation - recognition - scene interpretation - decision.
- It must operate in real time; frame rate and latency budgets drive hardware choice (GPU/DSP).
- Feedback from vehicle state (speed, steering) stabilises estimates across frames.

## Applications of Mobile Robot Vision to a Vehicle Information System
- Read road signs and lane markings, map surroundings, monitor driver state.
- Mobile-robot techniques - SLAM, occupancy grids, tracking - transfer directly to vehicle perception.
- Vehicle information systems present hazards and navigation data to the driver.

## Object Detection
- Classical: Haar/HOG features with classifiers; modern: CNN detectors such as YOLO and SSD.
- Outputs are bounding boxes, class labels and confidence.
- Metrics: precision, recall, IoU, mean average precision.
- **Formula:** IoU = area of overlap / area of union.

## Collision Warning and Avoidance System
- Sensors measure relative distance and closing speed; **time to collision** TTC = distance / relative speed.
- Warning stages (visual, audible, haptic) then automatic braking or steering.
- Avoidance needs reliable tracking plus a model of vehicle dynamics.

## Low Tyre Pressure Warning System
- **Direct:** pressure sensors in each tyre transmit by RF.
- **Indirect:** compares ABS wheel speeds - a deflated tyre has a smaller radius and rotates faster.
- Warns the driver and can integrate with stability control.

**Exam tip:** Draw the perception-decision-actuation block diagram - it applies to every intelligent-vehicle question.

## Quick self-check
1. What is the time-to-collision formula? - TTC = distance to obstacle / relative closing speed.
2. How does an indirect TPMS spot a soft tyre? - The deflated tyre rolls faster, so its ABS wheel speed differs.
3. Name the stages of the dynamic vision pipeline. - Acquisition, pre-processing, feature extraction, segmentation, recognition, interpretation, decision.
