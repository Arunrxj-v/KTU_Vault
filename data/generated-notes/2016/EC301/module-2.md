# Digital Signal Processing (EC301) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module is about filter design: linear-phase FIR filters using the window method, and IIR filters obtained from analog prototypes (Butterworth) via impulse invariance and the bilinear transformation.

## Symmetric and anti-symmetric FIR filters
- A linear-phase FIR satisfies `h[n] = ±h[N − 1 − n]`; the phase response is then linear: `θ(ω) = −ω(N−1)/2` (plus a constant `π/2` offset for anti-symmetric).
- Four types: **Type I** (symmetric, odd length), **Type II** (symmetric, even length), **Type III** (anti-symmetric, odd), **Type IV** (anti-symmetric, even).
- Type II and Type III cannot be high-pass (they have a zero at `ω = π`); Type III and IV have a zero at `ω = 0`.
- **Exam tip:** the type determines which filters (low-pass, high-pass, band-pass) can be designed - a favourite short question.

## FIR design by window methods
- Start from the ideal low-pass impulse response: `hd[n] = sin(ωc (n − α)) / (π (n − α))`, with `α = (N − 1)/2`.
- Truncate and window: `h[n] = hd[n] w[n]`.
- **Rectangular window:** `wR[n] = 1`; main-lobe width `4π/N`, first side lobe about −13 dB → Gibbs ripple.
- **Hanning:** `w[n] = 0.5 − 0.5 cos(2πn/(N−1))`; main lobe `8π/N`, side lobe about −31 dB.
- **Hamming:** `w[n] = 0.54 − 0.46 cos(2πn/(N−1))`; main lobe about `8π/N`, side lobe about −41 dB.
- The transition width `Δω` sets N: e.g. for Hamming `N ≈ 3.3 / (Δω/2π)` (standard rule of thumb).
- **Exam tip:** more window side-lobe attenuation → wider transition band for the same N.

## IIR design from analog filters
- The analog Butterworth magnitude squared: `|Ha(jΩ)|² = 1 / (1 + (Ω/Ωc)^{2N})`; it is maximally flat at Ω = 0.
- Order from specifications: `N ≥ log10((10^{As/10} − 1)/(10^{Ap/10} − 1)) / (2 log10(Ωs/Ωp))`.
- Poles lie on a semicircle of radius `Ωc` in the left half of the s-plane.
- Design: choose `Ωc`, find `Ha(s)`, then map to the digital domain.

## Impulse invariance
- `h[n] = T h a(nT)`, i.e. each analog pole `s = pk` maps to `z = e^{pk T}`.
- The digital frequency is `ω = ΩT`, so it works only for band-limited designs - **aliasing** is the main drawback.
- Partial fractions make the mapping easy: `1/(s − pk) → z/(z − e^{pk T})`.

## Bilinear transformation
- Substitution `s = (2/T)(z − 1)/(z + 1)`, mapping the whole left-half s-plane into the unit circle - **no aliasing**.
- Frequency warping: `Ω = (2/T) tan(ω/2)`, so pre-warp the critical frequencies: `ωp → Ωp = (2/T) tan(ωp/2)`.
- Non-linear compression of the frequency axis distorts magnitude shape; this is the price of avoiding aliasing.

## Frequency transformations in the analog domain
- Low-pass to low-pass/high-pass/band-pass/band-stop by substituting `s → s/Ωlp`, `s → Ωp/s`, or the band-pass forms `s → (s² + Ω0²)/(B s)`.
- Design a normalized low-pass prototype first, then transform - it reuses tables and simplifies work.
- **Exam tip:** state whether the transformation is applied before (analog) or after (digital) the analog-to-digital mapping.

## Quick self-check
1. Which FIR type cannot be a high-pass filter? - Types II and III.
2. What is the main drawback of impulse invariance? - Aliasing, because of spectral overlap.
3. Why pre-warp in the bilinear transformation? - Because `Ω = (2/T) tan(ω/2)` is non-linear; warping makes the critical frequencies land exactly.
