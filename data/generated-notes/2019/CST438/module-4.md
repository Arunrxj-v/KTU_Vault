# Image Processing Technique (CST438) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Segmentation partitions an image into meaningful regions using edges, thresholds, or connected components. This module covers edge models, global thresholding with Otsu's method, and region growing.

## Edge models
An edge is a discontinuity in intensity. The three standard models are:

- **Step edge:** abrupt change; the ideal intensity profile is a step.
- **Ramp edge:** gradual change over a few pixels (a blurred step).
- **Roof edge:** a peak or ridge rather than a step.

The intensity profile is the plot of values along a line crossing the edge. Its first derivative peaks at the edge; the second derivative crosses zero.

**Past KTU question:** What are the different types of edge models in image processing? Explain with corresponding intensity profiles.

## Edge detection
Gradient operators approximate the first derivative:

- **Sobel:** Gx = [[-1,0,1],[-2,0,2],[-1,0,1]], Gy its transpose; magnitude = √(Gx² + Gy²).
- **Prewitt and Roberts** are variants.
- The **Laplacian** (second derivative) detects edges but is noise-sensitive.

Thresholding the magnitude gives an edge map; non-maximum suppression and hysteresis (Canny) refine it.

## Global thresholding and Otsu's method
Choose a threshold T to separate foreground and background: g(x,y) = 1 if f(x,y) > T, else 0.

Otsu's method maximises the between-class variance:

1. Compute the normalised histogram p_i.
2. For each threshold t, compute class probabilities ω₀(t), ω₁(t) and means μ₀(t), μ₁(t).
3. Between-class variance: σ_B²(t) = ω₀ ω₁ (μ₀ - μ₁)².
4. Choose t* = argmax σ_B²(t).

Equivalently, it minimises intra-class variance. It is automatic and works well for bimodal histograms.

**Past KTU question:** Write the steps in Otsu's method of global thresholding, giving the necessary equations.

## Region growing
Region growing starts from seed points and adds neighbouring pixels similar to the region.

Algorithm:
1. Choose seed pixels (manually or automatically).
2. Define a similarity criterion (intensity difference, texture, colour distance).
3. Repeatedly add neighbours that satisfy the criterion.
4. Stop when no more pixels qualify.

Issues: seed selection, threshold choice, order dependence, leakage across weak boundaries, and noise. Region splitting and merging, or watershed segmentation, address some of these.

**Past KTU question:** Explain the region growing approach for image segmentation. What are the issues in implementing this approach?

## Quick self-check
1. Which derivative is zero at the centre of a step edge? - The second derivative.
2. What does Otsu's method maximise? - Between-class variance.
3. What is a seed in region growing? - A starting pixel or region from which the region expands.
