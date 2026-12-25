# Plc & Data Acquisition Systems (MRT305) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Data acquisition (DAQ) converts physical analog signals into digital data a computer or PLC can process. This module covers sampling theory, aliasing, sample-and-hold, multiplexing, the architecture of a DAQ system, and a practical case study.

## Sampling theorem

A signal band-limited to `fmax` can be reconstructed exactly from samples taken at `fs > 2 fmax`. The frequency `2 fmax` is the Nyquist rate and `fs/2` is the Nyquist frequency.

Example: `x(t) = 3 cos(50πt) + 10 sin(300πt) - cos(100πt)`. The frequencies in Hz are `50π/2π = 25`, `300π/2π = 150`, `100π/2π = 50`. The highest is 150 Hz, so the Nyquist rate is `2 × 150 = 300 samples/s`.

**Past KTU question:** Define the sampling theorem; calculate the Nyquist rate of the given signal.

## Aliasing

If `fs < 2 fmax`, a component of frequency `f` appears at the alias frequency `|f - k fs|`, folding into the baseband and becoming indistinguishable from a real signal. Example: a 90 Hz sine sampled at 100 Hz appears as 10 Hz. Prevention: an analog anti-aliasing low-pass filter before the ADC, followed by adequate sampling. Aliasing cannot be removed afterwards by digital filtering.

**Past KTU question:** Write a short note on aliasing.

## Sample-and-hold (S/H)

The S/H circuit tracks the input during the sampling interval and freezes it during conversion. A typical implementation is a buffer amplifier, an analog switch driven by a control signal, and a hold capacitor, with a second buffer. Key parameters: acquisition time, aperture time, droop rate and feedthrough. Without S/H, the ADC input changes during conversion and the effective error grows with input frequency.

**Past KTU question:** Explain the operation of the basic sample-and-hold circuit.

## Multiplexing

To share one ADC among many channels:

- **Time-division multiplexing (TDM)** - an analog multiplexer connects one channel at a time to the ADC; dominant in DAQ.
- **Frequency-division multiplexing** - modulate channels onto distinct carriers.
- **Space-division** - separate wires per channel.
- **Code-division** - digital spread spectrum, used mainly in communication.

Issues: settling time after switching, charge injection, crosstalk between channels, and low-pass filters per channel. Sampling all channels at the full rate requires `f sample per channel × N channels` of ADC throughput, or reduced per-channel rate.

**Past KTU question:** Discuss the various multiplexing techniques used in DA systems.

## Data acquisition system architecture

A DAQ chain contains:

1. **Transducers** - convert physical variables to electrical signals.
2. **Signal conditioning** - amplification, filtering, isolation, bridge excitation.
3. **Multiplexer** and **sample-and-hold**.
4. **ADC** - successive approximation, sigma-delta, flash or dual-slope; characterised by resolution, conversion time, accuracy and linearity.
5. **Controller/computer** - data storage, processing and display.
6. **Software** - acquisition, scaling and analysis.

**Case study - monitoring a motor test stand:** four channels (torque, speed, temperature, vibration) condition to 0-5 V, are multiplexed into a single 12-bit ADC sampled at 1 kHz, and the samples are streamed to a PC that converts raw counts to engineering units and logs the data. Careful anti-aliasing filters on each channel prevent vibration harmonics from folding onto the torque signal.

**Past KTU question:** Explain with a block diagram and necessary hardware circuits the Data Acquisition system, with a typical case study.

## Specifications and errors

- **Resolution** - LSB size `= FSR/2^N`.
- **Accuracy** - closeness to the true value; affected by offset, gain and linearity errors.
- **Throughput** - samples per second.
- **Dynamic range** - largest to smallest resolvable signal.
- **Noise sources** - quantisation, thermal noise, interference, ground loops.

## Quick self-check

1. State the Nyquist rate of the example signal.
Answer: 300 samples/s (highest component 150 Hz).
2. How is aliasing prevented?
Answer: With an analog anti-aliasing low-pass filter before the ADC and sampling above the Nyquist rate.
3. What is the purpose of sample-and-hold?
Answer: To hold the input constant during ADC conversion, avoiding errors from a changing input.
