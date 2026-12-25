# Ai And Machine Learning (RAT402) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module applies AI to perception and robotics: how images are processed, how computer vision differs from machine vision, how a robot builds an understanding of its surroundings, and how it locates itself.

## Computer vision versus machine vision
**Computer vision** is the broad AI discipline of extracting meaning from images and video. **Machine vision** is the industrial engineering discipline that combines cameras, optics, lighting and control to make automated decisions in manufacturing.

- Computer vision research spans recognition, segmentation, depth estimation, tracking and generative models.
- Machine vision emphasises reliability, calibration, real-time constraints and integration with actuators on a production line (inspection, gauging, robot guidance).
- Overlap is large - both use the same image-processing and learning techniques - but machine vision is application- and hardware-oriented.

**Past KTU question:** Differentiate between computer vision and machine vision.

## Basic image processing operations
Images are matrices of intensities; operations transform them before higher-level analysis.

- **Point operations:** brightness/contrast adjustment, thresholding, histogram equalisation.
- **Filtering:** smoothing (mean, Gaussian), sharpening, median denoising.
- **Edge detection:** Sobel, Canny.
- **Morphology:** erosion, dilation, opening, closing.
- **Geometric transforms:** rotation, scaling, cropping; colour-space conversion (RGB, HSV, grayscale).

**Past KTU question:** List the basic image processing operations.

**Exam tip:** Group the list (point, filter, edge, morphology, geometry) - organised answers score better than a random list.

## Robotic perception
Robotic perception is the process by which a robot interprets raw sensor data (cameras, LiDAR, sonar, IMU) into a usable model of itself and its environment.

- It answers questions such as *what is around me*, *where is it*, and *how is it moving*.
- Typical pipeline: sensing -> preprocessing -> feature extraction -> detection/segmentation -> object tracking -> world model.
- Perception feeds planning and control; uncertainty must be represented because sensors are noisy.

**Past KTU question:** Define robotic perception.

## Localization in robotics
Localization is the estimation of a robot's position and orientation (pose) within a known map, or of both pose and map simultaneously (SLAM).

- Sensors: wheel odometry, IMU, GPS, LiDAR, cameras.
- Probabilistic methods: Kalman filters, particle filters (Monte Carlo localization), scan matching.
- **SLAM** (Simultaneous Localization and Mapping) solves pose and map jointly; loop closure corrects accumulated drift.
- Accuracy is described by covariance - localization always returns an estimate with uncertainty.

**Past KTU question:** What is localization in Robotics?

**Exam tip:** Distinguish localization (pose in known map), mapping (map with known pose) and SLAM (both unknown).

## Quick self-check
1. Give one practical difference between computer vision and machine vision. - Machine vision is engineered for industrial inspection and control with tight real-time and calibration requirements.
2. Which operation would you use to remove salt-and-pepper noise? - Median filtering.
3. What is SLAM? - Joint estimation of a robot's pose and the map from sensor data.
