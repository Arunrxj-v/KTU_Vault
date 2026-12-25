# Data And Computer Communication (CST372) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces data communication fundamentals: transmission modes, the nature of analog and digital signals, transmission impairments, and the theoretical limits on data rate.

## Communication Model and Transmission Modes
A communication system has a source, transmitter, transmission medium, receiver and destination, with noise affecting the channel along the way.
- **Simplex:** one direction only (keyboard to computer, TV broadcast).
- **Half duplex:** both directions, but one at a time (walkie-talkie).
- **Full duplex:** both directions simultaneously (telephone).
**Exam tip:** Be able to classify a given example and explain why half duplex is not simultaneous.

## Periodic Analog Signals
A sine wave is the basic periodic analog signal: s(t) = A sin(2πft + φ).
- **Amplitude (A):** peak value, measured in volts/decibels.
- **Frequency (f):** cycles per second (Hz), f = 1/T.
- **Phase (φ):** position of the wave relative to time zero (degrees).
- **Wavelength (λ):** distance one cycle occupies, λ = c/f (c = propagation speed).
- **Time and frequency domain:** the time-domain plot shows amplitude against time; the frequency-domain plot shows amplitude (and phase) against frequency. Any composite signal is a sum of sine waves (Fourier).
- **Bandwidth:** the width of the frequency range a signal or channel occupies, B = f_high - f_low.

## Analog and Digital Data and Signals
- **Analog data** - continuous values (voice, temperature); **digital data** - discrete values (text, integers).
- **Analog signal** - continuously varying; **digital signal** - discrete levels.
Data and signals combine four ways: digital data to digital signal (line coding), analog data to digital signal (PCM), digital data to analog signal (modulation, e.g. ASK), analog data to analog signal (AM/FM).
- Bit rate = bits per second; baud rate = signal elements per second. Each signal element can carry several bits.

## Transmission Impairments
- **Attenuation:** loss of energy with distance; measured in decibels (dB = 10 log₁₀ P₂/P₁). Amplifiers repeat signals; equalizers correct unequal attenuation across frequencies.
- **Delay distortion:** different frequency components travel at different speeds, smearing the signal - especially in guided media.
- **Noise:** thermal noise, induced noise, crosstalk and impulse noise. The signal-to-noise ratio SNR = average signal power / average noise power, often in dB (10 log₁₀ SNR).
**Exam tip:** Distinguish attenuation (weakening), distortion (shape change) and noise (unwanted addition).

## Data Rate Limits
Two channel models bound the achievable bit rate.
- **Noiseless channel (Nyquist):** BitRate = 2 · B · log₂ L bits/s, where B is bandwidth and L the number of signal levels. More levels raise the rate but cost noise margin.
- **Noisy channel (Shannon):** Capacity C = B · log₂(1 + SNR) bits/s. The capacity is an upper bound that can be approached by coding, regardless of levels.
**Exam tip:** Nyquist says how many levels you can use in a clean channel; Shannon says noise caps the total rate. Typical problem: given B and SNR, compute capacity; given B and L, compute the Nyquist rate.

## Quick self-check
1. Give an example of half-duplex communication. - A walkie-talkie: both sides can talk, but not at once.
2. What is wavelength if f = 100 MHz in free space? - λ = c/f = 3×10⁸/10⁸ = 3 m.
3. State Shannon's capacity formula. - C = B log₂(1 + SNR).
