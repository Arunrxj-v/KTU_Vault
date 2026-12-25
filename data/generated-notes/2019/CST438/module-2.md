# Image Processing Technique (CST438) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Enhancement improves an image for human viewing or later processing. This module covers spatial-domain operations (point and neighbourhood), smoothing and sharpening, bit-plane slicing, and frequency-domain filtering.

## Point operations vs neighbourhood operations
- **Point operation:** the output at (x,y) depends only on the input at (x,y) - e.g. contrast stretching, negation, gamma correction.
- **Neighbourhood operation:** the output depends on a window around (x,y) - e.g. averaging, median filtering, convolution.

**Past KTU question:** Differentiate between point operations and neighbourhood processing operations in image enhancement.

**Exam tip:** Give one formula for each and note that neighbourhood operations can smooth or sharpen, while point operations only remap intensity.

## Smoothing filters
A smoothing (low-pass) filter reduces noise and detail. For a 3x3 window:

- **Averaging:** output = (1/9) × sum of the nine values.
- **Weighted averaging:** e.g. (1/16)[[1,2,1],[2,4,2],[1,2,1]].
- **Median:** the middle value after sorting the window.
- **Min filter:** the smallest value (removes salt noise and darkens).

Mini-example on [[10,20,30],[15,25,35],[12,22,32]]: mean ≈ 22.3, median = 22, min = 10.

**Past KTU question:** Explain the calculation of a new pixel value at position (1,1) using 3x3 averaging, weighted averaging, median, and min filters for a given image segment.

## Unsharp masking
Unsharp masking sharpens edges by subtracting a blurred version of the image.

Algorithm:
1. Blur: g_blur = g * h (averaging filter).
2. Mask: m = g - g_blur.
3. Sharpen: g_sharp = g + k·m, with k > 0.

Zero padding is used at borders so the window fits. The method boosts high-frequency detail without much changing overall brightness.

**Past KTU question:** What is the significance of unsharp masking? Perform unsharp masking on an image using a standard 3x3 averaging filter with zero padding.

## Bit-plane slicing
An 8-bit image decomposes into eight binary planes, one per bit.

- Plane 0 (LSB) holds fine detail and noise; plane 7 (MSB) holds the coarse structure.
- Significance: compression (keep high planes), structural analysis, and watermarking (hide data in low planes).

**Past KTU question:** What is bit plane slicing? What is its significance in image processing? Explain with an example.

## Frequency-domain filtering
The Fourier transform moves the image to the frequency domain, where a filter multiplies the spectrum.

- **Ideal low pass (ILPF):** H = 1 inside radius D₀, 0 outside. The sharp cutoff causes ringing (Gibbs phenomenon).
- **Butterworth low pass (BLPF):** H = 1/(1 + (D/D₀)^(2n)). Smooth transition with order n; less ringing than ideal.
- **Gaussian low pass:** H = exp(-D²/(2D₀²)); no ringing.

High-pass filters (Gaussian, Butterworth) are complements, 1 - low-pass. They enhance edges but also amplify noise.

**Past KTU questions:** Differentiate between Ideal low pass filter and Butterworth low pass filter. Explain Gaussian high pass and Butterworth high pass filters in the frequency domain.

## Quick self-check
1. Which filter removes salt-and-pepper noise better, mean or median? - Median, because it ignores outliers.
2. What causes ringing in ideal filters? - The sharp frequency cutoff (Gibbs phenomenon).
3. What does bit-plane 7 (MSB) contain? - The coarse structure of the image.
