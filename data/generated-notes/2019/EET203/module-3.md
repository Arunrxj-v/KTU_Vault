# MEASUREMENTS AND INSTRUMENTATION (EET203) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module describes the instruments that produce and analyse test signals: sine, synthesised, sweep, pulse and function generators, and AF/HF wave analysers, harmonic-distortion, heterodyne, spectrum and power analysers, capacitance-voltage meters and oscillators.

## Signal generators: sine, synthesised and sweep
- **Sine-wave generator:** an oscillator (RC, Wien bridge or LC) followed by an amplifier and attenuator; the oscillator network sets the frequency.
- **Frequency-synthesised generator:** derives frequencies from a stable reference using a phase-locked loop (PLL) or direct digital synthesis (DDS); high stability and resolution.
- **Sweep-frequency generator:** sweeps frequency continuously over a band, used with an oscilloscope to plot the frequency response of a circuit.
**Exam tip:** Distinguish stability (synthesised) from sweep capability (sweep generator) - the application decides the choice.

## Pulse, square and function generators
- **Pulse generator:** produces pulses with adjustable width, repetition rate, amplitude and rise/fall time.
- **Square-wave generator:** a symmetrical pulse source (50% duty cycle), useful for transient testing.
- **Function generator:** produces sine, square and triangle waveforms from one oscillator with waveform shaping, often with frequency and amplitude modulation.
**Exam tip:** A square wave contains odd harmonics - it is the standard test signal for rise time and slew rate.

## Signal analysers: AF and HF wave analysers
- **AF wave analyser:** a tuned filter that measures the amplitude of a frequency component in the audio range.
- **HF wave analyser:** heterodyne type - the input is mixed with a local oscillator to a fixed intermediate frequency, then filtered and detected.
- **Harmonic distortion analyser:** measures harmonic content; THD = √(V2² + V3² + ...)/V1.
**Exam tip:** A wave analyser is a frequency-selective voltmeter - it measures one frequency at a time.

## Heterodyne and spectrum analysers
- **Heterodyne wave analyser:** a mixer and local oscillator translate the selected component to a fixed IF bandpass filter; sweeping the local oscillator scans the spectrum.
- **Spectrum analyser:** displays amplitude versus frequency over a wide range - the frequency-domain counterpart of the oscilloscope.
- It is used for harmonic content, modulation, noise and EMI measurements.
**Exam tip:** Oscilloscope = time domain; spectrum analyser = frequency domain - state this contrast in comparison questions.

## Power analysers, capacitance-voltage meters and oscillators
- **Power analyser:** measures voltage, current, active/reactive/apparent power, power factor and harmonics in AC systems.
- **Capacitance-voltage (C-V) meter:** measures capacitance at a set bias and frequency, used for semiconductors, cables and dielectric tests.
- **Oscillators:** RC phase-shift, Wien bridge and LC oscillators generate the reference signals; the Wien bridge is popular for low-distortion audio sine waves.
**Exam tip:** Keep the oscillator (produces a signal) distinct from the analyser (measures its spectrum).

## Quick self-check
1. What is the advantage of a synthesised signal generator? - High frequency stability and resolution derived from one reference.
2. What does a spectrum analyser display? - Amplitude versus frequency.
3. How is total harmonic distortion defined? - THD = √(V2² + V3² + ...)/V1, the RMS harmonics over the fundamental.
