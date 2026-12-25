# Digital Image Processing & Machine Vision (MRT304) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Enhancement improves an image so that a human or a later algorithm can interpret it better, without requiring a model of how the image was degraded. Techniques are grouped into spatial-domain methods, which operate on pixel neighbourhoods, and frequency-domain methods, which modify the Fourier transform.

## Spatial enhancement and the basic concept of spatial filtering

Spatial filtering computes a new pixel from a weighted neighbourhood:

`g(x,y) = Σs Σt w(s,t) f(x-s, y-t)`,

the 2-D convolution of the image `f` with a mask `w`. The mask is the "filter kernel".

- **Smoothing (low-pass)** filters average neighbours, reducing noise and blurring edges. Examples: 3x3 box filter (all weights 1/9) and Gaussian mask.
- **Sharpening (high-pass)** filters emphasise differences. The Laplacian mask `[[0,1,0],[1,-4,1],[0,1,0]]` detects edges; it is added back to the original: `g = f + c∇²f`.

**Smoothing versus sharpening:** smoothing is integration (averaging, suppresses high frequencies), sharpening is differentiation (accentuates high frequencies and noise). They are opposite operations and cannot both be applied without trade-off.

**Past KTU question:** Compare smoothing and sharpening in image enhancement. Discuss the types of smoothing filters in the spatial domain and the basic concept used in spatial filtering.

## Histogram processing

The histogram `h(rk) = nk` counts pixels at each grey level. **Histogram equalisation** redistributes intensities using the cumulative distribution:

`sk = (L-1) * Σ(j=0..k) nj / N`.

It produces an approximately uniform histogram and increases global contrast. The process is: compute the histogram, compute the cumulative sum, normalise, and map each pixel through the cumulative value. For a small example with levels 0-7 and counts `[2,3,1,4,2,0,1,1]`, the first level maps to `round(7*2/14) = 1`, and so on; the mapped histogram is more spread out than the original.

**Past KTU question:** Perform histogram equalization on a given set of pixel values and plot the original and processed histograms.

## Frequency-domain enhancement

The basic block diagram is: image -> transform (DFT) -> filter `H(u,v)` -> inverse transform -> enhanced image. The filter multiplies the spectrum: `G(u,v) = H(u,v) F(u,v)`.

- **Low-pass** (ideal, Butterworth, Gaussian) smooths.
- **High-pass** sharpens.
- **Notch filters** remove periodic noise.

An **ideal** low-pass has ringing (Gibbs phenomenon); a Gaussian filter has no ringing but a softer cut-off; a Butterworth filter is in between.

**Past KTU question:** Describe basic frequency domain enhancement with a block diagram.

## Homomorphic filtering

Illumination varies slowly and dominates low frequencies, while reflectance carries object detail at high frequencies. The image is modelled as `f = i * r`. The procedure is:

1. Take the logarithm: `z = ln f = ln i + ln r`.
2. Apply the DFT: `Z(u,v)`.
3. Filter with `H(u,v)` that attenuates low frequencies and boosts high frequencies.
4. Inverse transform and exponentiate: `g = exp(F^-1[H Z])`.

A common filter is

`H(u,v) = (γH - γL)[1 - exp(-c(D²/D0²))] + γL`.

With `γL < 1` and `γH > 1` it simultaneously compresses the dynamic range (removes low-frequency illumination) and enhances contrast (boosts high-frequency detail).

**Past KTU question:** What is a homomorphic filter? Explain its procedure with a neat block diagram and necessary equations. Also discuss the statement that homomorphic filtering can remove both low- and high-frequency components, with proof.

## Quick self-check

1. What is the difference between smoothing and sharpening?
Answer: Smoothing averages (low-pass, blurs edges, removes noise); sharpening differentiates (high-pass, enhances edges and noise).
2. Write the histogram equalisation mapping.
Answer: `sk = (L-1) Σ_{j=0..k} nj / N`.
3. Why is a Gaussian low-pass filter preferred over an ideal one?
Answer: It avoids ringing artefacts (no sharp cut-off, so no Gibbs phenomenon).
