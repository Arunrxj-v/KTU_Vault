# Digital Signal Processing (MR362) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module covers the design of digital filters from specifications: practical frequency-selective characteristics, IIR design from analog prototypes (Butterworth), impulse-invariance and bilinear-transformation methods, and FIR design by windowing and frequency sampling.

## General considerations and causality
Filter design starts from a magnitude specification and a phase requirement.
- Practical specifications: passband edge `ωp`, stopband edge `ωs`, passband ripple `δp`, stopband attenuation `δs`, and transition bandwidth.
- Causality requires `h[n] = 0` for `n < 0`; a causal filter cannot have exactly zero phase (except trivially), so linear phase or a delay is used.
- Practical filters (Butterworth, Chebyshev, elliptic) approximate the ideal brick-wall response with a transition band.
- Ideal filters are non-causal and infinitely long; approximation and truncation are unavoidable.
**Exam tip:** Sketch the tolerance scheme and label `δp`, `δs`, `ωp`, `ωs`; design numericals start from this diagram.

## IIR filter design from analog Butterworth prototypes
The Butterworth lowpass has a maximally flat magnitude: `|H(jΩ)|² = 1/(1 + (Ω/Ωc)^{2N})`.
- Order from attenuation: `N ≥ log10[(10^{As/10} - 1)/(10^{Ap/10} - 1)] / [2 log10(Ωs/Ωp)]`.
- Poles lie on a circle in the left half of the `s`-plane; the cutoff is at `-3 dB`.
- Design steps: determine `N` and `Ωc`, find analog poles, map to digital domain, realize as cascade of biquads.
- Increasing `N` steepens the transition but increases complexity and phase nonlinearity.
**Exam tip:** The `-3 dB` point at `Ωc` and the monotonic response are the defining Butterworth facts.

## Impulse invariance
This method maps an analog filter to a digital one by sampling its impulse response: `h[n] = T h_a(nT)`.
- The mapping is `z = e^{sT}`; analog poles map as `p_k → e^{p_k T}`.
- The digital frequency relates linearly to analog frequency: `ω = ΩT`, causing aliasing of the analog response.
- It preserves the impulse response shape but is unsuitable for highpass or bandstop designs because of spectrum overlap.
- The cutoff frequencies must be pre-warped by the aliasing relation when specifications are tight.
**Exam tip:** Impulse invariance is fine for lowpass/bandpass, but aliasing makes it a poor choice for highpass.

## Bilinear transformation
The bilinear transform maps the analog `s`-plane to the digital `z`-plane by `s = (2/T)(z-1)/(z+1)`.
- It maps the entire left-half `s`-plane inside the unit circle, so stable analog filters give stable digital filters.
- Frequency warping: `ω = 2 arctan(ΩT/2)`; pre-warp the digital edges before designing the analog prototype.
- It avoids aliasing but compresses the frequency axis, especially near Nyquist.
- The `jΩ` axis maps once around the unit circle, making it suitable for all filter types.
**Exam tip:** Always pre-warp: `Ω = (2/T) tan(ω/2)`.

## IIR design: LPF, HPF, BPF, BRF
Once a normalized lowpass prototype is designed, transformations produce other filter types.
- Analog transformations replace `s` by appropriate functions: `s/Ωp` (lowpass), `Ωp/s` (highpass), bandpass and bandreject forms.
- Each transformation shifts and scales the prototype edges to the desired digital edges after pre-warping.
- The resulting filter order doubles for bandpass/bandreject designs.
- Finally apply the bilinear transform and factor into second-order sections for implementation.
**Exam tip:** Design the lowpass prototype first, then transform; trying to design each type from scratch invites errors.

## Linear phase FIR filter design
FIR filters can be made exactly linear phase by imposing symmetry on `h[n]`.
- The desired amplitude response is approximated; the phase is exactly linear.
- Windowing and frequency sampling are the two common approaches.
- Trade-off: longer filters are needed for sharp transitions compared with IIR.
- Group delay is `(M-1)/2` samples for a symmetric length-`M` filter.
**Exam tip:** The delay of a symmetric FIR is half its length minus one; use it to time-align output.

## Windowing techniques
The ideal impulse response is infinite and non-causal; windows truncate and shape it.
- Rectangular window: main-lobe width `4π/N`, first sidelobe `-13 dB`; sharpest transition but largest ripple.
- Hanning window: `w[n] = 0.5 - 0.5 cos(2πn/(N-1))`; first sidelobe `-31 dB`, wider main lobe.
- Hamming window: `w[n] = 0.54 - 0.46 cos(2πn/(N-1))`; first sidelobe `-41 dB`, good general-purpose choice.
- Window choice trades transition width against stopband attenuation.
**Exam tip:** Hamming is the default for about 50 dB attenuation; use a Blackman-type window for more.

## Frequency sampling technique
The desired frequency response is sampled at `N` equally spaced points and the impulse response is obtained by IDFT.
- The filter exactly matches the desired response at the sample frequencies; between them the response may deviate.
- Transition samples can be optimized to reduce ripple.
- It is simple and flexible for arbitrary responses, including multiband filters.
- The design is essentially an interpolation problem in frequency.

## Quick self-check
1. What is the Butterworth magnitude formula? Answer: `|H(jΩ)|² = 1/(1 + (Ω/Ωc)^{2N})`.
2. What is the bilinear frequency relation? Answer: `ω = 2 arctan(ΩT/2)`.
3. Which window gives about `-41 dB` first sidelobe? Answer: Hamming.
