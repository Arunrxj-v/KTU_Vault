# Image Processing Technique (CST438) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Restoration aims to recover an image degraded by a known or estimated process such as blur or noise. This module distinguishes restoration from enhancement, describes noise models, and explains adaptive filtering.

## Image restoration vs image enhancement
- **Enhancement** is subjective: it makes an image look better for a viewer without a degradation model.
- **Restoration** is objective: it uses a model of the degradation (blur H, noise n) and estimates the original image, judged by an error criterion.

The degradation model is g = Hf + n, where g is the observed image, f the original, H the blur operator, and n the noise.

**Past KTU question:** Differentiate between image restoration and image enhancement techniques.

## Noise models
Noise n(x,y) is a random disturbance. Important probability functions:

- **Gaussian:** p(z) = (1/(σ√(2π))) exp(-(z-μ)²/(2σ²)); from sensors and thermal effects.
- **Rayleigh:** p(z) = (2/β)(z-α) exp(-(z-α)²/β), z ≥ α; range imaging.
- **Gamma (Erlang):** p(z) = aᵇ z^(b-1) e^(-az)/(b-1)!; laser imaging.
- **Exponential:** gamma with b = 1.
- **Uniform:** p(z) = 1/(b-a) on [a,b].
- **Impulse (salt and pepper):** p(z) = Pₐ at z = a and P_b at z = b; faulty switches.

**Past KTU question:** Define the process of image restoration and explain any important noise probability functions.

## Restoration filters
- **Inverse filtering:** estimate F = G/H; unstable where H is small because noise is amplified.
- **Wiener filtering:** minimises mean-square error; F = G·H*/(|H|² + S_n/S_f).
- **Mean/order-statistic filters:** arithmetic, geometric, harmonic, and median filters suit different noise types.

## Adaptive median filter
A standard median filter blurs fine detail when the window is large. The adaptive median filter changes the window size based on local statistics.

Algorithm per pixel:
1. Level A: compute z_min, z_med, z_max in the current window.
2. If z_min < z_med < z_max, go to level B; otherwise enlarge the window (up to S_max) and repeat.
3. Level B: if z_min < z < z_max, output z; else output z_med (the centre is likely noise).

Advantages: removes impulse noise while preserving detail, and grows the window only where noise is dense.

**Past KTU question:** What is meant by adaptive filtering? Explain the algorithm used to implement the adaptive median filter.

## Quick self-check
1. Which noise is best removed by a median filter? - Impulse (salt-and-pepper) noise.
2. What does the Wiener filter minimise? - Mean-square error.
3. Why is inverse filtering unstable? - It amplifies noise where the blur transfer function is small.
