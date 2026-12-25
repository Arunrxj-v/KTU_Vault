# Discrete Time Signal Processing (IC304) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

FIR filters are always stable and can have exactly linear phase, which makes them attractive for many applications. This module covers linear phase, windowing design, frequency sampling, comparison with IIR, and representative DSP applications.

## Linear phase FIR filters

A causal FIR filter of length M (order M-1) has linear phase if h[n] is symmetric or antisymmetric: h[n] = ±h[M-1-n].

- Group delay is constant: τ = (M-1)/2 samples, so all frequencies are delayed equally - no phase distortion.
- Four types: symmetric/antisymmetric × odd/even length. Symmetric odd length can realise all filter types; symmetric even length cannot be high-pass; antisymmetric filters have a zero at ω = π (or 0).
- Applications: data transmission, image processing, and anywhere waveshape must be preserved.

## Windowing method

Ideal low-pass response h_d[n] = sin(ω_c(n-α))/(π(n-α)) is infinite and non-causal; multiply by a finite window w[n]:

h[n] = h_d[n] · w[n]

- **Rectangular:** narrowest main lobe, large sidelobes (-13 dB) → Gibbs ripple.
- **Hann/Hamming:** lower sidelobes (-31/-41 dB), slightly wider main lobe.
- **Blackman:** about -57 dB sidelobes, wider transition.
- **Kaiser:** parameterised by β for a chosen trade-off between main-lobe width and sidelobe level - best for meeting specifications.

The transition width is roughly Δω ≈ c/M depending on window; increasing M narrows the transition but does not reduce sidelobe level.

## Frequency sampling method

Specify H[k] at N equally spaced frequencies, then interpolate by the inverse DFT of the samples. Filters with transition samples as free variables meet a desired response; works well for narrowband filters.

## Comparison of IIR and FIR

- IIR: lower order for the same magnitude specification, recursive, nonlinear phase, can be unstable, efficient.
- FIR: always stable, exact linear phase, non-recursive, more multiplications, longer delay.

**Exam tip:** A comparison table (order, phase, stability, cost) is quick and high-yield.

## Applications of DSP

- **Audio:** equalisation, noise reduction, compression (MP3).
- **Speech:** recognition, enhancement, synthesis.
- **Biomedical:** ECG filtering, denoising, pacemaker signal analysis.
- **Communications:** modulation, channel equalisation, echo cancellation.
- **Radar/sonar:** matched filtering, beamforming.
- **Image/video:** compression (JPEG), enhancement, edge detection.

## Quick self-check

1. What is group delay for a symmetric FIR of length 21? - 10 samples.
2. Which window has the lowest sidelobes? - Blackman (Kaiser adjustable).
3. Why are FIR filters preferred for linear phase? - Symmetry gives exact constant delay.
