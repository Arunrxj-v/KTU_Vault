# Digital Image Processing (CS463) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
Pre-processing improves an image before segmentation or analysis: it corrects brightness and geometry, suppresses noise, and enhances edges. This module also introduces restoration, where a known or estimated degradation is reversed using filters.

## Pixel brightness transformations
These operate on each pixel independently, $g(x,y) = T[f(x,y)]$.
- **Position-dependent brightness correction** compensates for uneven illumination or sensor shading: $g = f - b(x,y)$ or $g = f / s(x,y)$, where $b$ or $s$ is an estimated background field.
- **Grey-scale transformation** changes contrast globally: negative, identity, log/exp for dynamic range, and piecewise-linear or histogram-equalisation mappings. Histogram equalisation uses the cumulative distribution $s = (L-1)\sum_{k\le r} p(k)$.

**Exam tip:** Histogram equalisation is the standard example; know its formula and one effect (increased global contrast, possible noise amplification).

## Geometric transformations
- **Pixel coordinate transformation:** $(x', y') = T(x,y)$ for translation, rotation, scaling or affine/perspective warps. Forward mapping may leave holes; inverse mapping asks, for each output pixel, where it came from.
- **Brightness interpolation** fills non-integer positions: nearest neighbour (cheap, blocky), bilinear (smooth, uses four neighbours), and bicubic (sharper, uses sixteen).

## Local pre-processing and image smoothing
Local operators use a neighbourhood, usually as convolution with a mask.
- **Averaging / mean filter** reduces random noise but blurs edges.
- **Gaussian smoothing** weights the centre more; the standard deviation controls the scale, and it is separable (rows then columns).
- **Median filter** removes impulse (salt-and-pepper) noise while preserving edges.
- **Scale in image processing:** fine scales show noise and texture, coarse scales show objects; smoothing before differentiation is essential because derivatives amplify noise.

## Edge detection
An edge is a local intensity change. The gradient $[\partial f/\partial x, \partial f/\partial y]$ has magnitude $\sqrt{f_x^2+f_y^2}$ and direction $\arctan(f_y/f_x)$.
- **Edge detectors:** Roberts (2x2), Prewitt, Sobel (3x3 with smoothing in the perpendicular direction).
- **Zero-crossings and the second derivative:** the Laplacian $\nabla^2 f = f_{xx}+f_{yy}$ crosses zero at an edge centre; the zero-crossing sign change marks the edge. It is noise sensitive, so it is combined with Gaussian smoothing (Laplacian of Gaussian, LoG).
- **Canny edge detection** is the classic optimal operator: (1) Gaussian smoothing, (2) gradient magnitude and direction, (3) non-maximum suppression along the direction, (4) hysteresis thresholding with high and low thresholds.
- **Parametric edge models:** an edge is modelled as a step, ramp or line profile, and the best-fitting model locates and classifies it.
- **Multi-spectral edges:** each band gives a gradient; the vectors are combined (e.g. sum of magnitudes) or the direction is treated in a higher-dimensional space.
- **Line detection:** second-derivative operators or masks respond to lines of a given orientation and width.
- **Corner (interest point) detection:** a corner is where the intensity changes in two directions; Harris uses the eigenvalue structure of the local autocorrelation matrix, and other detectors use curvature or templates.

**Exam tip:** For Canny, list the four stages in order; for Sobel, write the two masks.

## Image restoration
Restoration assumes a degradation model, commonly $g = h * f + n$ (blur plus noise).
- **Easy degradations:** noise only (mean, median, or adaptive filters), or a known uniform offset.
- **Inverse filtering:** divide in the frequency domain, $\hat{F} = G/H$. It works only if $H$ is known and noise-free; near zeros of $H$ it amplifies noise badly.
- **Wiener filtering:** minimises mean-square error, $\hat{F} = \frac{H^*}{|H|^2 + S_n/S_f} G$, where $S_n$ and $S_f$ are noise and signal power spectra. It balances deblurring against noise suppression and reduces to inverse filtering when noise is zero.

## Quick self-check
1. **Why is median filtering good for salt-and-pepper noise?** The median ignores extreme outlier values, unlike the mean.
2. **What is the four-step Canny pipeline?** Smooth, compute gradient, non-maximum suppression, hysteresis thresholding.
3. **Why does inverse filtering fail in practice?** Noise amplification when the transfer function is small or has zeros; Wiener filtering handles this.
