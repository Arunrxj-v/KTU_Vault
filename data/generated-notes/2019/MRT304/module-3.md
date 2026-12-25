# Digital Image Processing & Machine Vision (MRT304) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Restoration attempts to recover an image degraded by a known or estimated process such as blur and noise, using a mathematical model. Segmentation partitions an image into meaningful regions - objects, boundaries or texture areas - and is the bridge from low-level processing to object description.

## The image degradation/restoration model

The observed image is modelled as

`g(x,y) = h(x,y) * f(x,y) + η(x,y)`,

where `h` is the degradation (point spread function), `*` convolution and `η` additive noise. In the frequency domain: `G(u,v) = H(u,v) F(u,v) + N(u,v)`.

The restoration process is: estimate `H` (from knowledge or experiment) and the noise statistics, then apply an inverse filter `F̂ = G/H` and reconstruct `f̂`. A block diagram shows `f -> h -> + noise -> g -> restoration filter -> f̂`.

**Past KTU question:** Draw the block diagram for the image restoration/degradation process and represent the degradation function in both spatial and frequency domains.

## Noise models

Common noise probability density functions (PDFs):

- **Gaussian** - sensor and amplifier noise; `p(z) = (1/√(2πσ²)) exp[-(z-μ)²/2σ²]`.
- **Rayleigh** - range imaging.
- **Gamma (Erlang)** - laser imaging.
- **Exponential** - laser imaging.
- **Uniform** - quantisation.
- **Impulse (salt-and-pepper)** - `p(a) = Pa`, `p(b) = Pb`, zero elsewhere; toggled dead pixels or transmission errors. It is removed by median filtering, not linear averaging.

**Past KTU question:** Discuss the noise models, with the significance and PDF plot of impulse noise.

## Restoration filters

- **Inverse filter:** `F̂ = G/H`. It fails near zeros of `H`, where noise is amplified enormously.
- **Pseudo-inverse filter:** `F̂ = G/H` where `|H| > threshold`, zero otherwise. Its limitation is the arbitrary threshold and loss of information in the zeroed band; ringing remains.
- **Wiener filter (LMS):** `F̂ = [H* / (|H|² + Sη/Sf)] G`, which balances blur removal against noise amplification using the noise-to-signal ratio.
- **Constrained least-squares:** minimise `||∇²f̂||²` subject to `||g - Hf̂||² = ||η||²`, solved iteratively:

`F̂ = [H* / (|H|² + γ|P|²)] G`,

where `P` is the Laplacian in the frequency domain and `γ` is adjusted to satisfy the constraint.

**Past KTU question:** Define the filter function of the pseudo-inverse filter and state its limitation. Discuss image restoration based on constrained least-mean-square filtering.

## Segmentation

Segmentation divides an image into regions with similar properties. Main approaches:

- **Discontinuity-based** - edges and boundaries.
- **Similarity-based** - thresholding, region growing, region splitting/merging.

**Edge detection:** an edge is a local intensity discontinuity. Models: step, ramp and roof (line) edges. Detectors: Roberts, Sobel, Prewitt (first derivative), Laplacian (second derivative) and the Canny detector (smooth, gradient, non-maximum suppression, hysteresis).

**Past KTU question:** What is edge detection? List two types of edge detection models.

**Thresholding:** choose `T`; pixels above `T` are object, below are background. For a bimodal histogram with Gaussian object and background distributions, the optimum threshold minimising total error probability satisfies

`P1 p1(z) = P2 p2(z)`,

which for equal variances gives `T = (μ1 + μ2)/2 + (σ²/(μ2-μ1)) ln(P1/P2)`.

Adaptive (local) thresholding varies `T` across the image to handle uneven illumination.

**Past KTU question:** Describe image segmentation; explain optimum threshold based on error probability in adaptive thresholding. Discuss thresholding in detail.

**Boundary representation:** chain code (Freeman directions), shape number (first difference of the chain code, normalised), boundary length (`number of even steps + √2 * odd steps`), curvature (rate of change of chain direction), directional numbers, polygon approximation, signature and Fourier descriptors (boundary as a complex sequence `s(k) = x(k) + j y(k)`, with invariance properties under translation, rotation and scaling). **Convex deficiency** segments a region by subtracting its convex hull, identifying concavities.

**Past KTU question:** Define the terms used in boundary description: shape number, curvature, length of boundary; explain directional numbers for boundary representation; explain Fourier descriptors and their properties; illustrate boundary segmentation based on convex deficiency.

**Region-based segmentation:** region growing starts from seed pixels and merges similar neighbours; region splitting starts with the whole image and divides regions that are not homogeneous (quadtree), merging as needed. Splitting and merging complement each other.

**Past KTU question:** Distinguish between region growing and region splitting with examples.

## Quick self-check

1. What is the role of the Wiener filter parameter?
Answer: It sets the balance between blur removal and noise amplification using the noise-to-signal power ratio.
2. Why is median filtering effective against impulse noise?
Answer: It replaces a pixel by the median of its neighbourhood, so isolated extreme values are discarded.
3. What is the shape number?
Answer: The first difference of a chain code, rotated to its minimum-magnitude form, giving a boundary descriptor independent of starting point.
