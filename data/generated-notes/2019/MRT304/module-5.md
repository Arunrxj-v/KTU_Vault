# Digital Image Processing & Machine Vision (MRT304) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Machine vision is the engineering discipline that lets a machine interpret images and make decisions. It combines image acquisition, processing, feature extraction and recognition with lighting and optics. This module defines machine vision, describes its system components, distinguishes levels of vision and lists industrial applications.

## Definition of machine vision

Machine vision is the use of cameras, image processing and pattern recognition to automatically inspect, measure, identify or guide objects in an industrial or robotic context. It differs from computer vision mainly in its focus on real-time, robust, factory-floor operation, where lighting and mechanics are engineered to make the task tractable.

**Past KTU question:** Define machine vision.

## Low-level versus high-level vision

- **Low-level vision** - preprocessing, enhancement, filtering, edge detection, segmentation. It works directly on pixels and produces an image or a map (for example an edge map). It is data-driven and does not use object knowledge.
- **High-level vision** - representation, description, recognition and interpretation. It uses models and knowledge to decide *what* is in the image, often with classification, matching or machine learning.

The comparison: low-level is local and generic, high-level is global and task-specific; low-level output feeds high-level reasoning.

**Past KTU question:** Compare low-level and high-level machine vision.

## Components of a machine vision system

A typical block diagram contains:

1. **Scene and lighting** - backlight, ring light, dome, structured light; good lighting is the single most important factor.
2. **Optics and camera** - lens, sensor (CCD or CMOS), frame grabber or digital interface (GigE, USB3).
3. **Image processing hardware** - PC, embedded board or smart camera.
4. **Software** - preprocessing, segmentation, feature extraction, classification.
5. **Communication and actuation** - digital I/O, PLC, robot interface.
6. **User interface and database** - configuration, results, traceability.

**Past KTU question:** Explain the components of a machine vision system with a neat block diagram.

## 1-D, 2-D and 3-D vision

- **1-D vision** - single-line or profile measurement: a line-scan camera or laser triangulation gives one spatial dimension plus intensity (e.g. barcode, web inspection).
- **2-D vision** - a full image plane; measures area, shape, position and texture, but loses depth.
- **3-D vision** - adds depth using stereo, structured light, laser triangulation or time of flight; used for bin picking, volume measurement and robot guidance.

**Past KTU question:** Define 1D and 3D vision and differentiate between them.

## Applications

Common applications:

1. **Inspection** - presence/absence, surface defects, print verification.
2. **Measurement/gauging** - dimensions and hole positions.
3. **Identification** - barcode, OCR, part traceability.
4. **Robot guidance** - pick-and-place, welding seam tracking.
5. **Assembly verification** - correct part orientation.
6. **Safety and monitoring** - presence detection in hazardous zones.

In industrial automation specifically: inline quality control on a conveyor, automatic sorting by shape/colour, robotic bin picking with 3-D vision, and dimensional inspection of machined parts.

**Past KTU question:** List six applications of machine vision; discuss three applications of vision in industrial automation.

## Design considerations

- **Lighting** controls contrast more than any algorithm.
- **Resolution** must exceed the smallest defect by several pixels; field of view divided by sensor width gives the pixel size.
- **Latency** must fit the production cycle.
- **Robustness** - handle part variation, vibration and illumination drift through calibration and statistical thresholds.
- **Calibration** - camera intrinsics and hand-eye calibration for robot guidance.

## Quick self-check

1. Define machine vision.
Answer: Automatic image-based inspection, measurement and guidance performed by a machine in real time.
2. Give two differences between low-level and high-level vision.
Answer: Low-level works on pixels with generic filtering; high-level uses object models and knowledge for recognition.
3. Name three components of a machine vision system.
Answer: Camera and lens, lighting, and processing unit - also frame grabber/interface, software and I/O.
