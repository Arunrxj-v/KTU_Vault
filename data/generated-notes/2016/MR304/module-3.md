# Digital Image Processing And Machine Vision (MR304) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers noise models, the spatial filters used to suppress each kind of noise (including the harmonic mean and Wiener filters), and grey-scale morphological operations used in preprocessing.

## Noise probability density functions
Common models (r = intensity, z = grey value):
- **Gaussian:** p(z) = (1/σ√(2π)) exp(-(z-μ)²/2σ²) - sensor thermal noise and quantization.
- **Rayleigh:** p(z) = (2/β)(z - a) exp(-(z - a)²/β) for z ≥ a - range imaging.
- **Exponential:** p(z) = a exp(-a z) for z ≥ 0 - laser imaging.
- **Uniform:** constant over [a, b] - quantization.
- **Impulse (salt and pepper):** only a few pixels take extreme values - faulty sensors and transmission errors.

**Past KTU question:** List out any two noise probability density functions used in image processing applications.
**Past KTU question:** Illustrate the different types of noise models in image processing.

## Classifying noise and choosing filters
Gaussian noise is best handled by averaging-type filters (arithmetic mean, Gaussian smoothing) or the Wiener filter. Salt-and-pepper (impulse) noise is best removed by order-statistics filters, especially the median, because it ignores outliers. Periodic noise appears as spikes in the spectrum and is removed with notch filtering. Speckle (multiplicative, e.g. ultrasound) responds to the Lee or homomorphic filters. The justification is statistical: the filter should match the noise model and preserve edges.

**Past KTU question:** Classify the noise and suggest appropriate filters to handle these noise(s). Justify your suggested filters for specific noise type too.

## Harmonic mean filter
The harmonic mean filter is

f̂(x, y) = mn / [ Σ_{s,t∈S} 1 / g(s, t) ]

It is excellent for salt noise and Gaussian-like noise, but it fails badly for pepper noise (a zero pixel makes 1/g infinite, so the result goes to zero). The contra-harmonic mean with Q > 0 favours erasing pepper noise, and with Q < 0 erases salt noise.

**Past KTU question:** Give a brief note on Harmonic Mean Filter.

## Wiener filter
The Wiener filter is the minimum mean-square-error linear estimator for an image degraded by blur and additive noise:

F̂(u, v) = [ H*(u, v) / (|H(u, v)|² + S_n(u, v)/S_f(u, v)) ] G(u, v)

where H is the degradation transfer function and S_n/S_f is the noise-to-signal power ratio (often approximated by a constant K). **Advantages:** it handles both blur and noise, is optimal in the MSE sense and can be tuned. **Drawbacks:** it needs estimates of the power spectra, it is global and linear, and it can ring at sharp edges. **Applications:** deblurring photographs, motion-blur restoration, medical and astronomical imaging.

**Past KTU question:** Define wiener filter.
**Past KTU question:** List the applications/advantages and drawbacks of wiener filter.

## Grey-scale morphology
For a structuring element b, **erosion** is the local minimum (shrinks bright objects), **dilation** the local maximum (expands them). **Opening** = erosion then dilation: it removes small bright details. **Closing** = dilation then erosion: it fills small dark holes. Unlike binary morphology, grey-scale operations work directly on intensities, which makes them useful for shading correction (estimate illumination with a large opening and divide) and for smoothing.

**Past KTU question:** Differentiate between opening and closing operation on gray scale image.
**Past KTU question:** What do you mean by erosion and dilation? What do you mean by image pre-processing?

## Image preprocessing
Preprocessing prepares an image for later stages without adding information: noise filtering, contrast enhancement, geometric correction, shading correction, resizing and colour-space conversion. Typical pipeline: acquisition → grey conversion → denoise → enhance → segment.

## Quick self-check
1. **Which filter removes salt-and-pepper noise best?** Median filter.
2. **Why does the harmonic mean fail on pepper noise?** Division by zero at dark pixels drives the result to zero.
3. **What does closing fill?** Small dark holes/regions in a grey-scale image.
