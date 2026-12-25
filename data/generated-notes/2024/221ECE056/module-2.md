# Geoinformatics In Transportation Engineering (221ECE056) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers how spatial transport data is acquired: ground surveying, GNSS positioning, and remote sensing from satellites and aircraft, including digital image processing and feature extraction.

## Surveying and GNSS
- **Total stations** and **levels** provide precise ground coordinates and elevations for road alignment and construction.
- **GNSS** (GPS, GLONASS, Galileo, BeiDou) determines position from satellite ranging: the receiver solves for x, y, z and clock bias from at least four satellites.
- Accuracy classes: standalone ~5-10 m; **DGPS** sub-metre; **RTK** centimetre-level; **SBAS** improves integrity and a few metres of accuracy.
- In transportation GNSS supports vehicle tracking, fleet management, road pricing, travel surveys and machine guidance.
- Errors come from ionosphere/troposphere delays, multipath in urban canyons, and satellite geometry (DOP).

**Exam tip:** Explain why four satellites are needed - three for position plus one for the receiver clock unknown.

## Remote sensing
Remote sensing acquires information about the surface from a distance using electromagnetic radiation.

- **Platforms:** satellites (Landsat, Sentinel, Cartosat), aircraft, UAVs, and mobile LiDAR.
- **Resolutions** matter: spatial (ground sample distance), spectral (bands), radiometric (bit depth), temporal (revisit) and spectral range.
- **Passive** sensors measure reflected sunlight (multispectral, hyperspectral); **active** sensors emit their own energy (radar, LiDAR) and work at night or through cloud.
- Applications: road network extraction, pavement condition, land use, right-of-way mapping, elevation models and traffic monitoring.
- UAV photogrammetry and mobile LiDAR now produce centimetre-level corridor models cheaply, making them standard for highway inventory and construction progress monitoring.

## Digital image processing
1. Pre-processing: radiometric and geometric correction.
2. Enhancement: contrast stretching, filtering.
3. Transformation: indices such as NDVI = (NIR - Red)/(NIR + Red).
4. Classification: supervised (maximum likelihood, random forest) or unsupervised (k-means) to produce land-cover maps.
5. Accuracy assessment with a confusion matrix and kappa coefficient.

**Exam tip:** Learn the NDVI formula and what high values mean (dense healthy vegetation).

## Quick self-check
1. What is RTK-GNSS? - Real-time kinematic positioning using a base station to correct the rover to centimetre accuracy.
2. Distinguish active and passive remote sensing. - Active sensors emit energy (radar, LiDAR); passive sensors record reflected or emitted natural radiation.
3. What does NDVI measure? - Relative greenness/vegetation vigour from the red and near-infrared bands.
