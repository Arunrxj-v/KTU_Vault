# Autotronics (MR407) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Vehicle intelligence uses sensors, computers and software to perceive the environment and assist or replace the driver. This module covers the concept of vehicle intelligence, machine-vision architectures, object detection and the main intelligent systems in modern automobiles.

## Vehicle intelligence

Vehicle intelligence means the ability of a vehicle to sense its surroundings, interpret them and act - warning the driver, assisting a manoeuvre or taking control. It is often described as levels of driving automation:

- **Level 0:** no automation; warnings only.
- **Level 1-2:** driver assistance (ACC, lane keeping) with the driver supervising.
- **Level 3:** conditional automation in defined situations.
- **Level 4-5:** high and full automation.

Its components are perception (cameras, radar, LiDAR, ultrasonic), fusion and decision-making (ECUs/GPUs), human-machine interfaces and actuation (steering, throttle, brakes). Recent developments include central computing platforms, AI-based perception, over-the-air updates and V2X communication.

**Past KTU question:** Write a short note on vehicle intelligence and explain the recent developments on vehicle intelligence.

## Dynamic vision architecture

A dynamic vision system for a vehicle processes camera images in real time.

- **Sensor layer:** cameras (mono, stereo, fisheye), optionally radar/LiDAR.
- **Image preprocessing:** correction, rectification, exposure control.
- **Feature extraction:** edges, corners, texture, or learned CNN features.
- **Object detection and tracking:** classify and follow vehicles, pedestrians, lanes and signs.
- **Depth estimation:** stereo disparity or time-of-flight gives distance.
- **Decision layer:** risk assessment and actuator commands.
- **Output/HMI:** warning, display or control action.

Vision is challenging because of lighting changes, occlusion, rain and motion blur; redundancy with radar improves robustness.

**Past KTU question:** Explain the architecture for dynamic vision in a vehicle and explain its working.

## Object detection and its importance

Object detection locates and classifies objects in an image, returning bounding boxes with class labels and confidence scores. Classic methods use hand-crafted features (HOG) with classifiers (SVM) or cascade detectors; modern methods use convolutional neural networks such as YOLO or Faster R-CNN.

**Example:** a pedestrian-detection system in a car uses a camera to locate people near the road and triggers an automatic emergency brake or a warning. Its importance is safety: many accidents involve vulnerable road users, and timely detection can prevent collisions. Detection must be fast (real time), accurate (few false negatives) and robust across conditions.

**Past KTU question:** With the help of an example, write the importance of object detection.

## Intelligent systems in modern automobiles

- **Adaptive cruise control (ACC):** keeps a set speed and a safe gap using radar/camera.
- **Automatic emergency braking (AEB):** detects an imminent collision and brakes.
- **Lane departure warning / lane keeping assist:** camera detects lane markings and steers or warns.
- **Blind-spot monitoring:** ultrasonic or radar checks adjacent zones.
- **Park assist / automatic parking:** ultrasonic sensors plus steering control.
- **Driver monitoring:** camera tracks drowsiness or distraction.
- **Traffic-sign recognition:** camera plus classifier.
- **Electronic stability program (ESP):** compares yaw rate with steering input and brakes individual wheels.

Each system illustrates the same pattern: sense, fuse, decide, actuate - with redundancy and fail-safe behaviour.

**Past KTU question:** Discuss the various intelligent systems in modern automobiles and explain any two types with suitable examples.

## Quick self-check

1. **What are the three components of vehicle intelligence?** Perception, decision-making and actuation.
2. **Why is stereo camera vision useful?** It provides depth through disparity, enabling distance estimation.
3. **What is the difference between ACC and AEB?** ACC maintains speed and following distance; AEB brakes to avoid or mitigate a collision.
