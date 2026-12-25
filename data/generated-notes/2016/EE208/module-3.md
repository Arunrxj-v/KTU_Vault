# Measurements and Instrumentation (EE208) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module deals with instruments that create test signals and instruments that analyse them. It starts with sine, sweep, pulse, square and function generators, then covers wave, distortion, spectrum and power analysers, capacitance-voltage meters and oscillator circuits.

## Sine wave generators
A sine generator produces a low-distortion sinusoid, classically using a Wien-bridge or RC phase-shift oscillator.
- Key specifications: frequency range, amplitude range, distortion (THD), output impedance and stability.
- The Wien bridge gives the oscillation condition: Z1/Z2 = ... with f = 1/(2 pi R C) when R1 = R2 = R and C1 = C2 = C.

## Frequency-synthesized and sweep generators
- Frequency-synthesized generator: derives the output from a stable reference (crystal/PLL) using direct or indirect synthesis, giving very high accuracy and resolution with low phase noise.
- Sweep-frequency generator: sweeps the frequency over a band for response testing - used to check frequency response of filters, amplifiers and antennas; the sweep may be linear or logarithmic with markers.
- Function generator: produces sine, square and triangular waves from a common oscillator and shaping network; may include sweep and modulation.

## Pulse and square wave generators
Generate rectangular waveforms with adjustable repetition rate, pulse width, rise/fall time and amplitude. They are used for digital circuit testing, transient response and timing measurements. A square wave is a 50% duty-cycle pulse.

## Signal analysers
- AF/HF wave analyzer: tunes to a single frequency and measures its amplitude - used to inspect the spectral content of audio or RF signals.
- Harmonic distortion analyzer: measures total harmonic distortion (THD), the RMS of harmonics relative to the fundamental.
- Heterodyne wave analyzer: mixes the input with a local oscillator to a fixed IF where a narrow filter measures each component - high selectivity.
- Spectrum analyzer: displays amplitude versus frequency over a wide band; swept-tuned or FFT types.
- Power analyzer: measures active, reactive and apparent power, power factor and harmonics in electrical systems.
**Exam tip:** Distinguish a wave analyzer (single component) from a spectrum analyzer (full display).

## Capacitance-voltage meters and oscillators
- C-V meters measure capacitance versus voltage, used to characterise semiconductor junctions, MOS devices and dielectric films.
- Oscillators are the frequency-determining core of generators: RC (Wien, phase shift), LC (Hartley, Colpitts), crystal, and negative-resistance types; Barkhausen criterion: loop gain magnitude 1 and phase shift 360 degrees.

## Quick self-check
1. State the Barkhausen criterion. - Loop gain magnitude equals 1 with 360 degrees (0 degree) phase shift at the oscillation frequency.
2. What does a spectrum analyzer display? - Amplitude versus frequency.
3. What is THD? - Total harmonic distortion: RMS harmonic content relative to the fundamental.
