# Computer Graphics And Image Processing (CST304) - Module 5

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers enhancement in the spatial domain - point transformations, histogram equalization, smoothing and sharpening filters - and then moves to image segmentation: thresholding, region-based methods, and edge detection with the Sobel and Prewitt operators.

## Basic Gray-Level Transformation Functions
Point operations map each input intensity $r$ to an output intensity $s$:

- **Negative:** $s = L - 1 - r$ (for $L$ levels). Useful for white-on-black detail, e.g. mammograms.
- **Log transformation:** $s = c\log(1 + r)$. Compresses high values, expands low values - good for Fourier spectra.
- **Power-law (gamma):** $s = c\, r^{\gamma}$. $\gamma < 1$ brightens and expands dark detail; $\gamma > 1$ darkens. This is gamma correction for displays.
- **Contrast stretching:** piecewise-linear expansion of an intensity band $(r_1, r_2)$ to the full range.

**Exam tip:** know what each curve looks like and one application of each.

## Histogram Equalization
The histogram counts how many pixels have each intensity. Equalization redistributes intensities so the output histogram is approximately flat, using the cumulative distribution:

$$s_k = (L-1)\sum_{j=0}^{k} \frac{n_j}{N}$$

where $n_j$ is the count at level $j$ and $N$ the total pixel count.

Algorithm: (1) compute histogram, (2) cumulative sum, (3) normalize to the intensity range, (4) map each pixel. Result: more even contrast, especially in dark or washed-out images. It is fully automatic but can over-enhance noise.

## Basics of Spatial Filtering
A mask is convolved with the image (see Module 4).

- **Smoothing (low-pass):** averaging filters blur noise; a Gaussian mask weights the centre more. **Nonlinear smoothing** includes the median filter, which removes salt-and-pepper noise while preserving edges.
- **Sharpening (high-pass):** Laplacian $\nabla^2 f = \frac{\partial^2 f}{\partial x^2} + \frac{\partial^2 f}{\partial y^2}$ with kernel (0,1,0; 1,-4,1; 0,1,0) highlights edges; adding it to the original sharpens: $g = f + c\nabla^2 f$. The **gradient** magnitude $\sqrt{G_x^2+G_y^2}$ also detects edges.

## Fundamentals of Image Segmentation
Segmentation partitions an image into meaningful regions. Approaches: discontinuity-based (edges) and similarity-based (thresholding, region growing, clustering).

## Thresholding
For an image with object and background, choose threshold $T$:

$$g(x,y) = \begin{cases} 1 & f(x,y) \ge T\\ 0 & f(x,y) < T \end{cases}$$

**Global thresholding:** one T for the whole image; can be estimated iteratively - start with the mean, split into two means, set $T$ to their average, repeat until stable. Works when illumination is uniform. **Intensity thresholding** is the basic idea; local/adaptive thresholds handle uneven lighting.

## Region-Based Approach
- **Region growing:** start from seed pixels; add neighbouring pixels whose intensity is sufficiently similar (within a tolerance). Needs seeds and a similarity criterion.
- **Region splitting and merging:** split the image into quadrants while a region is not homogeneous; then merge adjacent regions that are similar. Often organized as a quadtree.

## Edge Detection
An edge is a discontinuity in intensity. Edge operators are discrete gradient approximations:

- **Sobel:** 3×3 masks with weights (1,2,1) giving smoothing perpendicular to the derivative, e.g. $G_x$ = (-1,0,1; -2,0,2; -1,0,1).
- **Prewitt:** same structure with equal weights (-1,0,1; -1,0,1; -1,0,1).

Magnitude $|G| = \sqrt{G_x^2 + G_y^2}$ (or $|G_x|+|G_y|$), direction $\theta = \tan^{-1}(G_y/G_x)$. Sobel weighs the centre row/column more, so it is slightly less noise-sensitive than Prewitt.

**Exam tip:** compute both masks on a small 3×3 patch by hand - a favourite short question.

## Quick self-check
1. **Which transformation would you use to brighten a dark image with $\gamma$?** Power law with $\gamma < 1$.
2. **What does the median filter remove best?** Salt-and-pepper (impulse) noise while keeping edges.
3. **Difference between Sobel and Prewitt?** Sobel uses weights (1,2,1); Prewitt uses equal weights (1,1,1), making Sobel slightly smoother.
