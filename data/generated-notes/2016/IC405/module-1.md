# Communication Engineering (IC405) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Communication engineering studies how information is represented as electrical signals and transferred from a source to a destination over a channel. This module reviews signal representation, bandwidth, modulation, and the noise that ultimately limits every communication system.

## Signals and their spectra
A communication signal is a time-varying voltage or current that carries information. Periodic signals can be decomposed into sinusoids using the Fourier series, while non-periodic signals have a continuous spectrum described by the Fourier transform.

- A sinusoid A sin(2πft + φ) is characterised by amplitude, frequency and phase.
- Bandwidth is the range of frequencies a signal occupies, and it determines how much channel resource is needed.
- Sharp transitions, such as square pulses, contain high-frequency components, so faster data transmission requires more bandwidth.

Example: a 1 kHz square wave has significant harmonics at 3 kHz, 5 kHz, 7 kHz and so on.

**Exam tip:** Bandwidth and data rate are linked - a channel of bandwidth B can support roughly 2B pulses per second.

## Modulation and its purpose
Modulation varies a carrier parameter (amplitude, frequency or phase) according to the message signal.

- It moves the message spectrum to a band where antennas radiate efficiently.
- It allows many users to share one medium through multiplexing.
- It can trade bandwidth for noise immunity - FM, for example, uses more bandwidth but rejects amplitude noise.
- Analog schemes include AM, FM and PM; digital schemes include ASK, FSK, PSK and QAM.

**Exam tip:** A carrier f_c modulated by a baseband signal of bandwidth W needs a transmission band of about 2W around f_c for double-sideband AM.

## Noise in communication systems
Noise is any unwanted disturbance that corrupts the received signal.

- Thermal noise arises from random electron motion: N = kTB, where k = 1.38 × 10⁻²³ J/K, T is absolute temperature and B is bandwidth.
- Shot noise, flicker noise and interference are other common sources.
- Signal-to-noise ratio (SNR) is signal power divided by noise power; noise figure F = SNR_in / SNR_out.
- Shannon's capacity theorem gives C = B log₂(1 + SNR) bit/s.

Example: a 1 MHz channel with SNR = 15 (about 12 dB) can carry at most 10⁶ log₂16 = 4 Mbit/s.

**Exam tip:** Thermal noise density at 290 K is about −174 dBm/Hz; add 10 log B to get total noise power.

## Quick self-check
1. Why is bandwidth important in communication? - It limits the achievable data rate and sets how much noise enters the receiver.
2. State the Shannon capacity formula. - C = B log₂(1 + SNR).
3. What is the noise figure? - The ratio of input SNR to output SNR of a device.
