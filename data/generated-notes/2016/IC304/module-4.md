# Discrete Time Signal Processing (IC304) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

IIR filter design borrows well-understood analog prototypes and maps them into the digital domain. This module covers analog prototypes, the impulse-invariance and bilinear transformation methods, and the effect of warping.

## Analog filter prototypes

- **Butterworth:** maximally flat magnitude; |H(jΩ)|² = 1/(1 + (Ω/Ω_c)^{2N}). The order N fixes the roll-off at -20N dB/decade; the poles lie on a circle in the s-plane.
- **Chebyshev type I:** equiripple passband, sharper cutoff than Butterworth for the same order; type II has equiripple stopband.
- **Elliptic (Cauer):** equiripple in both bands, sharpest transition for a given order.

Given specifications (passband edge, stopband edge, ripple, attenuation), compute the order and the cutoff, then obtain H(s).

## Impulse invariance

Sample the analog impulse response: h[n] = T·h_a(nT).

- Poles map as z = e^{sT}.
- Preserves the shape of the impulse response and the time-domain character.
- Limitation: spectral aliasing - the analog response is not band-limited, so the method works best with low-pass filters and high sampling rates.

## Bilinear transformation

Substitute s = (2/T)(z-1)/(z+1).

- Maps the entire left half s-plane into the unit circle: stable analog filters become stable digital filters.
- Maps the jΩ axis onto the unit circle exactly once - no aliasing.
- Frequency warping: Ω = (2/T) tan(ω/2), so the digital frequency is compressed near ω = π. Pre-warp critical frequencies: ω_c = 2 arctan(Ω_c T/2).

**Exam tip:** Pre-warp the cutoff before computing the analog prototype - skipping this step is the classic exam mistake.

## Design procedure (Butterworth + bilinear)

1. Choose T (often T = 1 or 2 for convenience - it cancels out).
2. Pre-warp the digital passband and stopband edges.
3. Compute N from the attenuation ratio: N ≥ log[(10^{A/10}-1)/(10^{R/10}-1)] / (2 log(Ω_s/Ω_p)).
4. Find the analog cutoff, get H(s), substitute the bilinear expression, simplify to H(z).

## Comparison

- Impulse invariance: good time response, aliasing, only low-pass/band-pass with care.
- Bilinear: no aliasing, preserves magnitude shape, but warps frequency and distorts impulse response.

## Quick self-check

1. What is the s-z mapping in bilinear transform? - s = (2/T)(z-1)/(z+1).
2. Main drawback of impulse invariance? - Aliasing.
3. Butterworth roll-off for N = 4? - -80 dB/decade.
