# DIGITAL SIGNAL PROCESSING (ECT303) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers digital filter design: linear-phase FIR filters by windowing, and IIR filters obtained from analog prototypes - Butterworth design, impulse invariance, bilinear transformation and analog frequency transformations.

## Symmetric and Anti-symmetric FIR Filters
A causal FIR filter of order M has impulse response h[n], n = 0..M. Linear phase requires symmetry or anti-symmetry about the midpoint.
- Symmetric: h[n] = h[M − n] (Types I and II, for even and odd M); anti-symmetric: h[n] = −h[M − n] (Types III and IV).
- Four types: I (even length, symmetric), II (odd length, symmetric), III (even length, anti-symmetric), IV (odd length, anti-symmetric).
- Type I/II give integer-sample delay and are suitable for low-pass/high-pass (I) or low-pass only (II); Type III/IV suit differentiators and Hilbert transformers.
- Linear phase means constant group delay τ = M/2 samples - no phase distortion.
- **Exam tip:** given h[n], test symmetry and identify the type.

## Design of Linear Phase FIR Filters Using Windows
Ideal responses are non-causal and infinite; windowing truncates and multiplies h_d[n] by w[n].
- Rectangular: w[n] = 1, 0 ≤ n ≤ N−1; narrow main lobe but high (−13 dB) sidelobes (Gibbs ripple).
- Hanning: w[n] = 0.5 − 0.5 cos(2πn/(N−1)); wider main lobe, lower sidelobes.
- Hamming: w[n] = 0.54 − 0.46 cos(2πn/(N−1)); lower sidelobes (≈ −41 dB) than rectangular.
- Procedure: choose ideal H_d(e^{jω}) → compute h_d[n] = (1/2π)∫H_d e^{jωn}dω → truncate with window → shift (multiply by z^{−(N−1)/2}) to make causal.
- Trade-off: increasing N narrows the transition band and reduces ripple; the window family sets sidelobe level.
- **Exam tip:** know the ideal low-pass h_d[n] = sin(ω_c(n − α))/(π(n − α)).

## Design of IIR Filters from Analog Filters (Butterworth)
IIR design starts from a rational analog prototype H(s) and maps it to H(z).
- Butterworth magnitude: |H(jΩ)|² = 1/(1 + (Ω/Ω_c)^{2N}); maximally flat passband, monotonic response.
- Order from specs: N ≥ log₁₀[(10^{α_s/10} − 1)/(10^{α_p/10} − 1)] / [2 log₁₀(Ω_s/Ω_p)], where α_p, α_s are in dB.
- Poles lie on a semicircle of radius Ω_c in the left half-plane.
- Then map the analog filter to the digital one (impulse invariance or bilinear).

## IIR Design by Impulse Invariance
- Method: h[n] = T·h_a(nT), i.e. sample the analog impulse response.
- Mapping: poles s = p map to z = e^{pT}, so H(z) = Σ T·A_k/(1 − e^{p_k T} z⁻¹).
- Preserves the analog impulse response shape, but causes spectrum aliasing unless the analog response is band-limited; it is unsuitable for high-pass designs.
- The frequency axis is a linear one-to-one mapping Ω = ω/T.

## IIR Design by Bilinear Transformation
- Substitution: s = (2/T)·(1 − z⁻¹)/(1 + z⁻¹), mapping the entire left-half s-plane inside the unit circle - no aliasing.
- Frequency warping: Ω = (2/T) tan(ω/2); pre-warp the critical frequencies before designing the analog prototype.
- Maps Ω = ∞ to z = −1 (ω = π), so the whole analog axis is compressed into one digital period.
- **Exam tip:** remember to pre-warp ω_p and ω_s; forgetting is the classic mistake.

## Frequency Transformations in the Analog Domain
Convert a normalized low-pass prototype to low-pass, high-pass, band-pass or band-stop by substituting s:
- High-pass: s → Ω_p/s; band-pass: s → (s² + Ω₀²)/(B·s); band-stop: s → B·s/(s² + Ω₀²).
- Design the prototype at the normalized cutoff, transform, then apply the bilinear mapping.
- This keeps one prototype design reusable for all filter classes.

## Quick self-check
1. Why do FIR filters achieve exact linear phase? - Their symmetric/anti-symmetric impulse response makes the phase term exactly linear.
2. State the bilinear warping relation. - Ω = (2/T) tan(ω/2).
3. Which design method avoids aliasing: impulse invariance or bilinear? - Bilinear transformation.
