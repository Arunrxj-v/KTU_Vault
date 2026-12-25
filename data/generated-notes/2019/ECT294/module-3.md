# Stochastic Processes For Communication (ECT294) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module connects random processes to frequency-domain analysis and to linear systems. It introduces power spectral density, the Wiener-Khinchin theorem, and the formulas that let us compute the response of filters and communication subsystems to random inputs.

## Power spectral density
For a WSS process the power spectral density (PSD) shows how power is distributed over frequency and is the Fourier transform of the autocorrelation (Wiener–Khinchin theorem):

SX(f) = ∫ RX(τ) e^(−j2πfτ) dτ,  RX(τ) = ∫ SX(f) e^(j2πfτ) df

Total average power is RX(0) = ∫ SX(f) df. The PSD is real, even and non-negative for real processes. Units are W/Hz.

**Exam tip:** For white noise RX = (N0/2)δ(τ), so SX(f) = N0/2 for all f.

## Cross-spectral density and examples
For two jointly WSS processes, the cross-correlation RXY(τ) = E[X(t+τ)Y(t)] transforms to the cross-spectral density SXY(f). Useful properties: SXY(f) = SYX*(f).

Examples to remember:
- Sinusoid with random phase: RX(τ) = (A²/2)cos(2πf0τ) → SX(f) = (A²/4)[δ(f−f0) + δ(f+f0)].
- Binary NRZ data with independent equiprobable bits: RX(τ) = triangular → sinc² PSD.
- RC-filtered white noise: SX(f) = (N0/2)/(1 + (2πfRC)²).

**Exam tip:** A random binary waveform has a discrete clock line if the mean is non-zero; centre the waveform to remove it.

## Random processes through linear systems
If a WSS process X(t) with PSD SX(f) passes through a stable LTI filter with impulse response h(t) and transfer function H(f), the output Y(t) is also WSS with:

SY(f) = |H(f)|² SX(f)

Mean: μY = μX H(0). Output power: PY = ∫ |H(f)|² SX(f) df.

Cross-spectrum between input and output: SXY(f) = H(f) SX(f) (with appropriate conjugation conventions).

**Exam tip:** Noise whose power is concentrated in a narrow band becomes a narrowband process: Y(t) = Xc(t)cos(2πfct) − Xs(t)sin(2πfct), with slowly varying in-phase and quadrature components.

## Narrowband noise and envelope
Narrowband noise around fc is expressed in envelope/phase form: Y(t) = R(t)cos(2πfct + Θ(t)). For Gaussian narrowband noise, the envelope R is Rayleigh distributed and the phase Θ is uniform. The envelope after a sine wave plus noise becomes Rician.

**Exam tip:** Rayleigh: fR(r) = (r/σ²)exp(−r²/(2σ²)); Rician reduces to Rayleigh when the sine amplitude is zero.

## Applications
- Noise figure of a receiver: output noise PSD from the input noise PSD times |H(f)|².
- Optimum filtering (matched filter) maximises SNR at a known sampling instant: h(t) ∝ s(T−t), giving SNRmax = 2E/N0.
- Spectral estimation: periodogram or Welch averaging estimates SX(f) from samples.

## Quick self-check
1. State the Wiener–Khinchin theorem.
   A: The PSD of a WSS process is the Fourier transform of its autocorrelation.
2. What is the output PSD of an LTI system driven by WSS noise?
   A: SY(f) = |H(f)|² SX(f).
3. What is the distribution of the envelope of narrowband Gaussian noise?
   A: Rayleigh.
