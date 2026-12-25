# Measurements and Instrumentation (AET206) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the signal sources and analysing instruments of an electronics laboratory: generators, wave and spectrum analysers, power analysers and oscillators. Together they allow a circuit's excitation and response to be examined in both time and frequency domains.

## Signal generators
- **Sine wave generator:** produces a pure sinusoidal tone, typically by an oscillator followed by a buffer/attenuator; used as a test stimulus.
- **Frequency-synthesized generator:** derives its output from a stable frequency reference using PLL/frequency synthesis, giving high accuracy and low drift.
- **Sweep frequency generator:** varies frequency linearly (or logarithmically) over a band, used with an oscilloscope to trace frequency response.
- **Pulse and square wave generators:** produce rectangular signals with adjustable frequency, duty cycle and rise time; square waves contain odd harmonics.
- **Function generator:** offers sine, square and triangle outputs, often with amplitude/frequency modulation.

## Signal analysers
- **AF wave analyser:** measures the amplitude of components in the audio-frequency range.
- **HF wave analyser:** the same idea at radio frequencies, often using tuned filters or heterodyning.
- **Harmonic distortion:** total harmonic distortion (THD) = RMS of harmonics / RMS of fundamental; the distortion analyser notches out the fundamental and measures the remainder.
- **Heterodyne wave analyser:** mixes the input with a variable local oscillator to translate a selected component to a fixed IF filter - the basis of spectrum analysis.

## Spectrum and power analysers; C-V meters
- **Spectrum analyser:** displays amplitude versus frequency, showing harmonics, modulation sidebands and noise. Its key parameters are resolution bandwidth, span and dynamic range.
- **Power analyser:** measures real power, apparent power, power factor, RMS voltage/current and often harmonics in AC systems.
- **Capacitance-voltage (C-V) meter:** measures capacitance as a function of bias voltage; used for diode and semiconductor characterisation and component testing.
- **Oscillators:** the signal source inside instruments - RC phase-shift, Wien bridge, Hartley, Colpitts and crystal oscillators. The Barkhausen criterion (loop gain ≥ 1 and phase shift 360°) must hold for sustained oscillation.

**Exam tip:** Remember that the Wien bridge oscillator is a standard RC oscillator and that crystal oscillators give the best frequency stability.

## Quick self-check
1. What is THD? - The ratio of the RMS of the harmonics to the RMS of the fundamental.
2. What does a spectrum analyser display? - Amplitude versus frequency.
3. State the Barkhausen criterion. - Loop gain of at least one and total loop phase shift of 360°.
