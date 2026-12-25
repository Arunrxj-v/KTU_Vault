# Analog Communication (ECT283) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module reviews the building blocks of any analog communication system and the mathematical tools used to describe signals and noise. It introduces Fourier analysis, bandwidth, and the main noise sources that limit receiver performance.

## Elements of a communication system
A communication system transfers information from a source to a destination through a channel.
- **Transmitter:** converts the message into a form suitable for the channel (modulation, filtering, amplification).
- **Channel:** the medium (wire, fibre, free space); it attenuates the signal and adds noise and distortion.
- **Receiver:** demodulates and reconstructs the message.
- **Transducer:** converts the message (speech, image) into an electrical signal and back.

The message is usually a low-frequency baseband signal. Modulation shifts it to a higher-frequency band so that it can be radiated efficiently, share the medium with other users, and be separated at the receiver.

**Exam tip:** Draw the generic block diagram and label source, transducer, modulator, channel, demodulator, destination.

## Signals and spectra
Any practical signal can be decomposed into sinusoids using the Fourier series (periodic signals) or the Fourier transform (energy signals).

For a periodic signal x(t) with period T:

x(t) = a0 + Σ [an cos(2πnf0t) + bn sin(2πnf0t)]

where f0 = 1/T. The coefficients describe the amplitude of each harmonic. For a random signal, the **power spectral density** S(f) describes how power is distributed in frequency, and total power is ∫S(f) df.

**Bandwidth** is the range of frequencies occupied by the signal. Common definitions are the half-power (3 dB) bandwidth, the null-to-null bandwidth, and the 90% or 99% power bandwidth.

**Exam tip:** For a rectangular pulse of width τ, the spectrum is a sinc (τ sinc fτ) with first null at 1/τ.

## Types of signals and transmission
- **Analog signal:** continuous in amplitude and time (e.g. speech waveform).
- **Digital signal:** discrete levels, often carrying analog information after sampling and quantisation.
- **Baseband transmission:** the signal is sent directly over the medium (e.g. audio over a pair of wires).
- **Passive bandpass transmission:** the message is modulated onto a carrier (e.g. AM radio).

A linear time-invariant channel is characterised by its impulse response h(t) or transfer function H(f); the output is y(t) = x(t) * h(t). Distortion occurs when |H(f)| is not flat or its phase is not linear over the signal band.

## Noise in communication systems
Noise is any unwanted disturbance that obscures the message.
- **Thermal noise** arises from random motion of electrons in conductors; it is modelled as additive white Gaussian noise (AWGN) with power spectral density N0/2 per hertz and available power kTB.
- **Shot noise** arises from the discrete nature of charge carriers in devices.
- **Flicker (1/f) noise** dominates at low frequencies.
- **Interference** comes from other transmitters or man-made sources.

Signal-to-noise ratio (SNR) is the ratio of signal power to noise power measured at the same point:

SNR = Ps / Pn

For a channel with bandwidth B and noise figure F, the noise power at the receiver input is Pn = kTB·F, where k = 1.38×10^-23 J/K and T is in kelvin.

**Exam tip:** Noise figure F = (SNR_in)/(SNR_out), and in decibels NF = 10 log10 F. For cascaded stages, Friis' formula applies: F = F1 + (F2-1)/G1 + …

## Quick self-check
1. What is the function of a modulator?
   A: It shifts the baseband message onto a carrier so it can be transmitted efficiently and separated from other signals.
2. Define power spectral density.
   A: The distribution of a signal's power over frequency; total power is its integral over all frequencies.
3. What is the available thermal noise power in a 1 MHz bandwidth at 290 K?
   A: P = kTB ≈ 1.38×10^-23 × 290 × 10^6 ≈ 4×10^-15 W (−144 dBm).
