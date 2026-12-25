# Digital Image Processing And Machine Vision (MR304) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers segmentation - edge detection, thresholding and region/boundary representations - followed by feature extraction and the machine-vision pipeline from sensing to interpretation.

## Edge detection
An edge is a local discontinuity in intensity. The standard steps are:
1. **Smoothing** to reduce noise (Gaussian).
2. **Gradient computation** - magnitude and direction.
3. **Non-maximum suppression** to thin ridges.
4. **Double thresholding and hysteresis** to keep strong edges and connect weak ones (Canny).

Common operators: **Roberts** (2x2 diagonal differences), **Prewitt** and **Sobel** (3x3 derivative masks; Sobel weights the centre row/column by 2), **Laplacian** (second derivative, sensitive to noise) and **Canny** (optimal-ish gradient operator). The choice trades noise immunity against localisation accuracy.

**Past KTU question:** List edge detection operators.
**Past KTU question:** Analyse the different steps of edge detection.

## Thresholding methods
Thresholding separates objects from background when they have distinguishable intensity. The purpose is to convert a grey image into regions to which shape and region analysis can be applied. Two methods: **Otsu's method**, which chooses T maximizing the between-class variance (equivalently minimizing intra-class variance) from the histogram, and the **iterative mean method**, which starts with a global mean and updates T as the average of the means below and above it until convergence. Local/adaptive thresholding selects T per neighbourhood.

**Past KTU question:** Explain the purpose of thresholding in image processing.
**Past KTU question:** Illustrate any two thresholding methods.

## Representation of segmentation results
**Internal representation** describes regions from the inside: region growing, connected components, label maps and region adjacency graphs. **External representation** describes boundaries from outside: edge chains, contours, polygons and boundary descriptors. Internal representations suit region-based measurements (area, texture); external ones suit shape and contour matching.

**Past KTU question:** Explain about external and internal representation in image segmentation.

## Feature extraction
Feature extraction reduces a segmented image to a compact vector. Methods include:
- **Edge/shape descriptors:** perimeter, area, centroid, circularity, moments (Hu moments).
- **Corners and keypoints:** Harris, SIFT.
- **Texture:** grey-level co-occurrence matrix (contrast, energy, homogeneity), Gabor filters.
- **Colour histograms** and statistical features.

Applications include optical character recognition, industrial defect detection, medical diagnosis, face recognition and robot guidance.

**Past KTU question:** Evaluate the different methods involved in feature extraction. Mention any four applications of feature extraction.

## Machine vision
**Sensing levels** describe the dimensionality of the acquired signal:
- **0-D:** point sensor (single photodiode).
- **1-D:** line sensor (scan a profile).
- **2-D:** area sensor (CCD/CMOS camera).
- **3-D:** range sensor (structured light, stereo, time of flight).

**Low-level machine vision** covers image processing up to enhancement, edges and segmentation - producing useful image descriptions without semantic interpretation. **Range** is the distance from the sensor to a surface point, stored as a depth map (each pixel holds z). A typical process flow chart is:

Acquisition → Preprocessing → Segmentation → Feature extraction → Recognition/classification → Interpretation → Actuation/control

**Past KTU question:** List out the different types of machine vision sensing levels and explain it.
**Past KTU question:** What is low level machine vision?
**Past KTU question:** Explain the term range.
**Past KTU question:** Draw the process flow chart.

## Quick self-check
1. **What does hysteresis do in Canny?** Keeps strong edges and connects weak edges adjacent to them.
2. **What does Otsu's method maximize?** Between-class variance.
3. **What is a range image?** An image where each pixel stores distance to the surface.
