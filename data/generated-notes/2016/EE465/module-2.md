# Power Quality (EE465) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Harmonics are sinusoidal components at integer multiples of the fundamental frequency, produced by nonlinear loads. This module explains how they are generated, their sources, their damaging effects on equipment, and how Fourier analysis quantifies them.

## Mechanism of harmonic generation
A linear load draws current proportional to voltage (a sinusoid). A nonlinear load's current is not proportional - a diode bridge conducts only when instantaneous voltage exceeds the DC-link level, giving pulsed current. This periodic but non-sinusoidal current contains harmonics. Fourier decomposition gives fundamental plus harmonics, whose amplitudes depend on firing and commutation angle and on the load.

## Triplen harmonics
Triplen harmonics are odd multiples of the third (3rd, 9th, 15th...). In a balanced three-phase system they are in phase in all three phases (zero-sequence), so they add in the neutral instead of cancelling. Consequences: neutral current up to three times the phase harmonic current, overheated neutrals, and distorted phase-to-neutral voltages.

## Harmonic sources
- **Switching devices:** rectifiers, inverters, SMPS, VFDs - characteristic harmonics (a 6-pulse bridge gives the 5th, 7th, 11th, 13th...).
- **Arcing devices:** arc furnaces, welding, fluorescent lamps - broad harmonic spectrum.
- **Saturable devices:** transformers and reactors near saturation produce odd harmonics, especially the third.

## Effects of harmonics
- **Transformers:** eddy-current and stray losses rise with frequency (roughly h²), causing heating and derating; possible resonance.
- **Capacitor banks:** harmonic currents overload them and stress the dielectric; resonance with supply inductance amplifies harmonics.
- **Motors:** negative-sequence harmonics create counter-rotating fields, torque pulsation and extra losses.
- **Telecommunication systems:** harmonic currents induce noise in nearby telephone lines (why TIF weighting exists).
- **Neutral currents:** triplens sum in the neutral, requiring an oversized neutral.
- **Line and phase voltages:** harmonic voltage drops distort the supply; phase voltage distortion is often worse.

## Harmonic analysis using Fourier series and transforms
For a periodic x(t) with period T:
**x(t) = a₀ + Σ [aₙ cos(nω₀t) + bₙ sin(nω₀t)]**,
aₙ = (2/T) ∫ x(t) cos(nω₀t) dt, bₙ = (2/T) ∫ x(t) sin(nω₀t) dt.

For a pulse of width τ, amplitude A and period T, the nth harmonic magnitude is (2Aτ/T)·|sinc(nπτ/T)| - a standard exam derivation. The Fourier transform extends the analysis to non-periodic signals.

**Exam tip:** For numerical problems, identify the waveform (square, pulse, triangular), compute the coefficients, then evaluate the requested harmonic order.

## Quick self-check
1. Why are triplen harmonics special? - They are zero-sequence in a balanced three-phase system, so they add in the neutral.
2. Characteristic harmonics of a 6-pulse rectifier? - 5th, 7th, 11th, 13th... (h = 6k ± 1).
3. Which harmonics heat a transformer most? - Higher orders generally, since losses grow roughly with h².
