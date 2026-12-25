# Electronic Communication (EE401) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces communication systems and the need for modulation, then develops amplitude modulation and its variants (AM, DSB-SC and SSB), comparing their spectra, power and efficiency, and ends with practical modulator and demodulator circuits.

## Introduction to Communication Systems
A communication system transfers information from a source to a destination through a channel. Its blocks are the information source, transmitter (modulator, amplifier), channel, receiver (demodulator) and destination, with noise added along the way.
- **Classification of channels:** guided (twisted pair, coaxial, fiber) and unguided (radio, microwave, satellite, optical); also linear/time-varying and memoryless channels.
- **Need for modulation:** to shift the signal to a band suitable for radiation, to allow frequency multiplexing, to reduce antenna size (antenna length ≈ λ/4), and to improve noise immunity.

## Amplitude Modulation (AM)
For a message m(t) and carrier Ac cos(2πfct):
sAM(t) = [Ac + m(t)]·cos(2πfct) = Ac(1 + μ·cos(2πfmt))·cos(2πfct),
where μ = Am/Ac is the modulation index.
- **Spectrum:** carrier at fc plus upper and lower sidebands at fc ± fm - bandwidth B = 2fm.
- **Power:** Ptotal = Pc(1 + μ²/2). Carrier power Pc = Ac²/2.
- **Efficiency:** η = (μ²/2)/(1 + μ²/2); at μ = 1 only one third of the power carries information, so AM is wasteful but simple.
- Overmodulation (μ > 1) causes envelope distortion.

## DSB-SC and SSB Modulation
- **DSB-SC:** s(t) = m(t)·cos(2πfct). The carrier is suppressed, giving sidebands only. It requires coherent detection. Power is saved, but bandwidth remains 2fm.
- **SSB:** one sideband is removed (filter, phase-shift or Weaver method). Bandwidth is halved to fm and power is lowest, but generation and demodulation are more complex and require carrier synchronisation.

## Comparison of AM, DSB-SC and SSB
| Property | AM | DSB-SC | SSB |
| Bandwidth | 2fm | 2fm | fm |
| Carrier | present | suppressed | suppressed |
| Power efficiency | low (≤ 33%) | high | highest |
| Demodulation | envelope (simple) | coherent | coherent |
| Complexity | low | medium | high |
**Exam tip:** this comparison table is a guaranteed short question - learn the bandwidth, power and efficiency formulas.

## Modulator and Demodulator Circuits
- **Balanced modulator (AM generation):** two AM modulators in a bridge, with the carriers fed in opposite phase, so the carrier cancels and only the sidebands appear - it produces DSB-SC. Diode and transistor versions are common.
- **Square-law modulator:** a non-linear device produces sum and difference frequencies, filtered to retain the AM band.
- **Envelope detector (AM demodulation):** a diode rectifier followed by an RC low-pass filter; the time constant must satisfy 1/fm ≪ RC ≪ 1/fc. It is the standard, simple AM receiver detector.
- **Coherent detector:** multiply by a locally generated carrier and low-pass filter - needed for DSB-SC and SSB.

## Quick self-check
1. What is the bandwidth of AM with a 5 kHz message? - 10 kHz.
2. What is the maximum AM power efficiency at μ = 1? - 33.3%.
3. Why is a coherent detector needed for DSB-SC? - The carrier is suppressed, so the receiver must regenerate it to recover the message.
