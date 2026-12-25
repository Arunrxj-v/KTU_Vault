# Advanced Automation Systems (MRT401) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers the two support systems that surround processing: material handling and inspection. It explains material handling functions and objectives, coordinate measuring machines, contact versus non-contact inspection, and the machine-vision pipeline from image acquisition to interpretation.

## Material handling functions
Material handling moves, stores, protects and controls materials through the plant.

Functions:
- **Loading and unloading** machines.
- **Transport** between stations.
- **Storage** of raw material, work-in-process and finished goods.
- **Sorting and accumulation**.
- **Packaging and palletizing**.

**Past KTU question:** Elaborate the material handling functions in a manufacturing system.

**Past KTU question:** Explain the material handling system.

## Objectives of material handling
- Reduce handling cost and labour.
- Minimize damage and improve safety.
- Reduce inventory and lead time.
- Improve space utilization.
- Provide reliable, timely material flow.

**Past KTU question:** Describe the objectives of material handling systems.

**Exam tip:** mention the ten principles of material handling (unit load, shortest distance, gravity, mechanization, etc.) if asked for principles.

## Coordinate measuring machines
A CMM measures part geometry with a probe moved along X, Y and Z axes; the computer records coordinates and computes dimensions, form and position tolerances.

Benefits: high accuracy, repeatability, complex geometries, automated inspection programs.

**Past KTU question:** What are the benefits and applications of coordinate measuring machine?

**Past KTU question:** List any four CMM softwares.

Software functions typically include: probe calibration, geometric feature construction, GD&T evaluation, part alignment, SPC reporting, and CAD import (e.g., PC-DMIS, CALYPSO, PolyWorks, CMM-Manager). Applications: first-article inspection, tool and die checking, reverse engineering, production sampling.

## Contact versus non-contact inspection
**Contact inspection** uses a probe or gauge that physically touches the part (CMM touch probes, micrometers, dial gauges, go/no-go gauges).
- Advantages: accurate, robust to surface finish, well understood.
- Limitations: slower, risk of part deflection, probe wear.

**Non-contact inspection** uses optics, lasers, ultrasound or vision without touching the part.
- Advantages: fast, full-field, no part damage, good for soft or hot parts.
- Limitations: sensitive to surface reflectivity, lighting and calibration.

**Past KTU question:** Differentiate between contact and non-contact inspection techniques with the help of examples.

**Past KTU question:** Explain contact and non-contact inspection techniques with an appropriate technique.

**Exam tip:** answer with a two-column table plus one concrete example per column.

## Machine vision
Machine vision captures an image, processes it and makes a decision - used for inspection, guidance and identification.

Functions of machine vision:
- Presence/absence checking.
- Dimensional gauging.
- Surface defect detection.
- OCR/OCV reading.
- Robot guidance and part location.

**Past KTU question:** Elaborate the functions of Machine Vision.

**Past KTU question:** Explain the importance of machine vision in manufacturing.

**Past KTU question:** What are the applications of machine vision?

Applications: PCB inspection, automotive assembly verification, pharmaceutical packaging, food sorting, weld inspection, bin picking.

## Image acquisition, processing and interpretation
Pipeline:
1. **Image acquisition:** camera (CCD/CMOS), lens, lighting; digitization into pixels with intensity or colour values.
2. **Preprocessing:** filtering, contrast enhancement, noise removal.
3. **Segmentation:** thresholding, edge detection, region growing to isolate objects.
4. **Feature extraction:** area, perimeter, centroid, texture, moments.
5. **Analysis and interpretation:** classification (rule-based or machine learning) and decision output to the controller.

**Past KTU question:** Describe about image acquisition and digitalization, image processing and analysis and interpretation.

Key points:
- Lighting design is often the most important factor in vision success.
- Resolution and field of view determine measurement accuracy.
- Real-time vision must meet the cycle time of the line.

## Quick self-check
1. Name two objectives of material handling. Answer: reduce handling cost and reduce inventory/lead time.
2. Give one advantage of non-contact inspection. Answer: fast, no part damage, full-field measurement.
3. What is the last stage of the machine vision pipeline? Answer: analysis and interpretation (decision making).
