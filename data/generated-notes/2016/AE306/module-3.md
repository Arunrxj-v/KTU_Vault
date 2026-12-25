# Digital Signal Processing (AE306) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module covers the design of IIR and FIR digital filters: the practical specifications that drive design, the implications of causality, analog prototype methods (Butterworth with impulse invariance or bilinear transformation), and FIR methods based on windows and frequency sampling.

## General considerations in digital filter design
Design starts from specifications in the frequency domain: passband limit ω_p with allowable ripple, stopband limit ω_s with minimum attenuation, and the transition band between them. The designer chooses an approximation (Butterworth, Chebyshev, elliptic) and a realisation structure, balancing order, phase distortion, stability and computational cost.

## Causality and its implications
A system is causal if h[n] = 0 for n < 0, i.e. its output depends only on present and past input. Real-time filtering requires causality, which constrains the ROC to the exterior of a circle and forces any ideal zero-phase filter (non-causal, symmetric h[n]) to be delayed by M/2 for implementation. Non-causal zero-phase filtering is still possible offline by processing forward and backward.

## Characteristics of practical frequency-selective filters
Ideal low-pass, high-pass, band-pass and band-reject filters have brick-wall responses, which need infinite, non-causal impulse responses. Practical filters allow passband ripple δ_p, stopband ripple δ_s and a transition band, as shown in the tolerance diagram. Selectivity, order, phase linearity and numerical precision are the main trade-offs.

## IIR filter design: from analog filter (Butterworth)
The Butterworth magnitude is |H(jΩ)|² = 1 / (1 + (Ω/Ω_c)^{2N}), maximally flat at Ω = 0 and monotonically decreasing, with poles on a circle of radius Ω_c in the s-plane. The order needed for given specifications follows from N ≥ log10[(10^{−As/10} − 1)/(10^{−Ap/10} − 1)] / (2 log10(Ω_s/Ω_p)). Analog design is then mapped to the digital domain.

## IIR design by impulse invariance
Choose h[n] = T·h_a(nT): the analog impulse response is sampled. Each pole s_k maps to z_k = e^{s_k T}. The digital frequency response is a sum of shifted analog responses, so aliasing occurs if the analog response is not band-limited; it works best for low-pass filters. Example: 1/(s+a) maps to 1/(1 − e^{−aT} z^{−1}).

## IIR design by bilinear transformation
The substitution s = (2/T)(z − 1)/(z + 1) maps the left half s-plane onto the unit disc and the jΩ axis onto the unit circle, so stable analog filters give stable digital filters without aliasing. It warps frequencies, Ω = (2/T) tan(ω/2), so prewarping the critical frequencies is required. Design steps: derive prewarped analog specs, design the Butterworth prototype, apply the transform, and realise it.

## FIR filter design: linear phase and structures
FIR filters are popular because they can have exact linear phase (symmetric coefficients) and are always stable. Design means choosing the order M, the symmetry type and the coefficients to approximate a desired magnitude. The delay is M/2 samples.

## Filter design using windowing techniques
Start from the ideal impulse response h_d[n] (inverse DTFT of the desired response), then multiply by a finite window: h[n] = h_d[n]·w[n], n = 0..M. Truncation causes Gibbs ripple. The rectangular window has the narrowest main lobe but high sidelobes (~−13 dB); Hanning (~−31 dB) and Hamming (~−41 dB) reduce ripple at the cost of a wider transition band (roughly 3.3π/N for a Hamming design). Larger M narrows the transition band but does not reduce ripple level.

## Frequency sampling technique
Instead of a window, sample the desired frequency response at N equally spaced frequencies H[k], then compute h[n] as the IDFT of H[k]. Transition-band samples are optimised to reduce ripple. It is exact at the sampled frequencies and flexible for arbitrary responses, but ripple between samples can be large unless many samples or an optimised transition are used.

## Quick self-check
1. Why must frequencies be prewarped for the bilinear transform? The mapping Ω = (2/T)tan(ω/2) is nonlinear, so digital critical frequencies must be mapped back to analog ones.
2. What is the main drawback of impulse invariance? Aliasing from the overlapping shifted analog spectra.
3. Which window gives lower sidelobes: rectangular or Hamming? Hamming (~−41 dB) versus rectangular (~−13 dB).
