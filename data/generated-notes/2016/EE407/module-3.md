# Digital Signal Processing (EE407) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Digital filter design starts from specifications - passband/stopband edges and ripples - and chooses between IIR design from analog prototypes and FIR design by windows or frequency sampling. Causality and practical constraints shape what is achievable.

## General considerations, causality and practical filters
- **Causality:** h[n] = 0 for n < 0, so the system cannot depend on the future. This makes an ideal brick-wall magnitude response impossible (Paley-Wiener constraint); practical filters specify tolerances instead.
- **Ideal vs practical:** the ideal low-pass has a rectangular frequency response; practical filters have a transition band, passband ripple, stopband attenuation and group delay.
- Specifications use δp, δs, ωp, ωs, or in dB: **αp = −20 log₁₀(1 − δp)**, **αs = −20 log₁₀ δs**.
- **Characteristics:** Butterworth (maximally flat), Chebyshev (equiripple, steeper), elliptic (equiripple in both bands, sharpest), Bessel (best phase).

## IIR filter design from analog prototypes
The analog Butterworth magnitude is **|H(jΩ)|² = 1 / (1 + (Ω/Ωc)^{2N})**. The order needed for given specifications:
**N ≥ log₁₀[(10^{αs/10} − 1)/(10^{αp/10} − 1)] / (2 log₁₀(Ωs/Ωp))**.
The analog design is then mapped to the digital domain.

## Impulse invariance and bilinear transformation
- **Impulse invariance:** h[n] = T·h_a(nT), i.e., sample the analog impulse response. Poles map as z = e^{sT} and the frequency mapping ω = ΩT is linear, but the main drawback is aliasing of the response.
- **Bilinear transformation:** **s = (2/T)(1 − z^{−1})/(1 + z^{−1})**, equivalently z = (1 + sT/2)/(1 − sT/2). The jΩ axis maps onto the unit circle with **Ω = (2/T) tan(ω/2)** - frequency warping but no aliasing. Pre-warp the critical frequencies using this relation.

The bilinear transform maps the stable left half-plane into the unit disc, guaranteeing stability.

## FIR filter design
- **Linear phase FIR:** a symmetric h[n] gives constant group delay (M−1)/2.
- **Windowing:** truncate the ideal response h_d[n] = sin(ωc(n−α)) / (π(n−α)) with a window w[n]: h[n] = h_d[n]·w[n].
 - Rectangular: narrowest main lobe, worst side lobes (−13 dB).
 - Hanning: wider main lobe, side lobes −31 dB.
 - Hamming: side lobes −43 dB, a good general choice.
 Window multiplication is convolution in frequency, causing ripple and transition widening - the Gibbs phenomenon.
- **Frequency sampling:** specify H[k] at N equally spaced frequencies and take the IDFT; the response interpolates between samples, giving direct frequency-domain control.

**Exam tip:** Justify the window from transition width Δω and required attenuation: N ≈ 4π/Δω for rectangular, about 6.6π/Δω for Hamming.

## Quick self-check
1. Which transform avoids aliasing in IIR design? - The bilinear transformation (at the cost of frequency warping).
2. What causes Gibbs ripple in window design? - Truncation, which is convolution with the window's spectrum.
3. What does the Butterworth order formula use? - Passband/stopband attenuations and the frequency ratio.
