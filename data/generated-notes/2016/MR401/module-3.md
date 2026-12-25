# Advanced Automation Systems (MR401) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers inspection and quality in automated manufacturing: what inspection is, contact and non-contact methods, machine vision, coordinate measuring machines (CMMs), and calibration.

## Inspection and calibration
**Inspection** is the examination of a product, process or service to determine whether it conforms to specified requirements - dimensions, appearance, function or other quality characteristics. Inspection can be off-line (in a lab) or on-line (in the production line), and 100% or sampling-based.

**Calibration** is comparing an instrument's reading against a known standard (traceable to a national standard) and adjusting it if needed. Instruments drift, so calibration maintains accuracy and is essential for any quality decision. **Accuracy** is closeness to the true value; **precision** is repeatability.

**Past KTU question:** What is inspection?
**Past KTU question:** With respect to measuring instruments, what is calibration?

## Contact inspection
Contact methods touch the part:
- **Hand gauges:** vernier calliper, micrometer, dial indicator, plug/snap gauges, surface roughness tester, hardness tester.
- **Coordinate measuring machine (CMM):** a touch probe on a moving bridge/gantry records point coordinates, from which software computes size, form and position.
- **Other:** go/no-go gauges and thread gauges.

Advantages are high accuracy and mature technology; drawbacks are time, the need for access, and possible scratching of soft parts.

**Past KTU question:** Describe about contact inspection methods.
**Past KTU question:** Explain about the contact inspection techniques.

## Non-contact inspection
Non-contact methods sense the part without touching it: machine vision (camera), laser triangulation and scanning, ultrasonic inspection, X-ray/CT, eddy-current, and infrared thermography. They are fast and can inspect fragile, hot or soft parts, often in-process. Limitations include surface/lighting sensitivity, cost and the need for calibration. Advantages include speed, no wear and full-field data.

**Past KTU question:** What is the Non-Contact Inspection? What are the advantages of it?

## Machine vision system
A machine vision system consists of:
1. **Illumination and optics**
2. **Camera/sensor** (CCD/CMOS) capturing the image
3. **Digitizer/frame grabber** converting to digital data
4. **Computer with image-processing software**
5. **Display and decision/actuator interface**

Its functions are image acquisition, preprocessing, segmentation, feature extraction, recognition/classification and decision making. Applications include dimensional gauging, defect detection, presence/absence checks, OCR and robot guidance. Advantages: fast, consistent, non-contact, high information content; limitations: lighting sensitivity, cost and setup effort.

**Past KTU question:** What is the machine vision system? Explain each of its functions with a neat block diagram.
**Past KTU question:** Comment on advantages of machine vision.
**Past KTU question:** Describe about image acquisition and digitalization, image processing and interpretation.

## Coordinate measuring machines (CMM)
A CMM measures X-Y-Z coordinates of points on a workpiece with a probe, then computes geometric features. **Construction:** a rigid granite table (stable, vibration-damped), a moving bridge or gantry carrying a vertical Z-ram, a touch-trigger or scanning probe, precision scales and encoders, and a controller with measurement software. Configurations include bridge, cantilever and gantry types.

**Components:** probe system, mechanical structure, displacement measuring system, drive system, controller and software.

**Benefits:** high accuracy, measures complex 3-D forms, programmable automatic inspection, fast, flexible - one machine replaces many gauges, and software gives GD&T evaluation.

**Past KTU question:** Describe CMM construction with sketch.
**Past KTU question:** List the benefits of CMM.
**Past KTU question:** What are coordinate measuring machines? List out its components.
**Past KTU question:** Explain in detail the construction of CMM with a neat diagram.

## Quick self-check
1. **What is the difference between accuracy and precision?** Accuracy is closeness to true value; precision is repeatability.
2. **Name two non-contact inspection methods.** Machine vision and ultrasonic testing.
3. **What is the role of the granite table in a CMM?** A stable, flat, vibration-damped reference surface.
