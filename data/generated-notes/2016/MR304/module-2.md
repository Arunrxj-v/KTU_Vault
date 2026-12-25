# Digital Image Processing And Machine Vision (MR304) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module studies point and histogram-based intensity transformations - contrast stretching, power-law mapping and histogram equalization - and then thresholding, including how uneven illumination breaks a fixed threshold.

## Contrast stretching
Contrast stretching expands the narrow intensity range actually used by an image to the full display range. The simplest form is linear:

s = (r - r_min) x (s_max - s_min) / (r_max - r_min) + s_min

For example, an image whose values lie between 50 and 180 is mapped to 0-255. A piecewise-linear version can stretch a band around a mid-tone while leaving dark and bright regions unchanged.

**Past KTU question:** What is contrast stretching?

## Power-law (gamma) transformation
s = c r^γ

With γ < 1 the curve is concave and dark detail is expanded (useful for underexposed images and for gamma correction of monitors); γ > 1 compresses dark values and enhances bright regions; γ = 1 is identity. The value of c is chosen so the output range matches [0, 255]. The transformation is applied to normalized intensities.

**Past KTU question:** What is power-law transformations?

## Histogram equalization
The **histogram** p(r_k) = n_k / n counts the fraction of pixels at each grey level. **Histogram equalization** seeks a transformation that spreads the intensities evenly and increases dynamic range. Steps for an L-level image:
1. Compute the histogram.
2. Normalize it to probabilities.
3. Compute the cumulative sum s_k = (L - 1) Σ_{j=0..k} p(r_j).
4. Replace each level r_k by round(s_k).

For a simple 3-bit (L = 8) image with levels 0, 1, 2 heavily concentrated, the cumulative mapping pushes them to 0, 5, 7 - widening the gaps. Equalization is automatic and global but it can over-enhance noise and is not suited to batches of images with very different content.

**Past KTU question:** Define the term histogram equalization with suitable example.
**Past KTU question:** Define histogram and discuss the steps for histogram equalization.

## Thresholding: single and multi-level
**Single thresholding** produces a binary image:

g(x, y) = 255 if f(x, y) > T, else 0

**Multi-level thresholding** uses several thresholds T1, T2, ... to partition pixels into three or more classes (for example background, intermediate tissue and bright object). Multi-level thresholding is more informative but needs more thresholds to choose, and it is sensitive to noise and illumination.

**Past KTU question:** Differentiate between single thresholding and multi-level thresholding.

## Effect of illumination on thresholding
Model the image as f(x, y) = i(x, y) r(x, y). A single threshold T assumes reflectance is the only varying factor. If illumination i falls off towards the edges, an object of constant reflectance may fall below T on one side and above it on the other, so parts of it are classified as background. The simple model shows that thresholding works only when illumination is fairly uniform or known. Remedies are shading correction (divide by a smoothed illumination estimate), local/adaptive thresholds, and hysteresis or region-based methods.

**Past KTU question:** Illustrate the effect of illumination on thresholding using simple model.

## Quick self-check
1. **For γ < 1, what happens to dark regions?** They are expanded (brightened).
2. **What is the last step of histogram equalization?** Mapping each level through the scaled cumulative distribution.
3. **Why can a fixed threshold fail?** Non-uniform illumination changes the observed intensity independently of reflectance.
