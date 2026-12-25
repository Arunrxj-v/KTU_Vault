# Digital Communication (ECT284) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module explains how analog information becomes a digital stream: sampling, quantisation and pulse-code modulation (PCM). It also derives the signal-to-quantisation-noise ratio and discusses companding and the choice of sampling rate.

## Sampling
A band-limited signal of highest frequency fm can be reconstructed exactly from samples taken at fs ≥ 2fm (the Nyquist rate); fs/2 is the Nyquist frequency. Sampling multiplies the signal by an impulse train, so the spectrum is repeated every fs. If fs < 2fm the replicas overlap and the signal suffers **aliasing**, which cannot be removed later.

An anti-aliasing low-pass filter before the sampler is therefore essential. Practical reconstruction uses a hold circuit followed by a low-pass filter (the aperture effect is corrected with a sinc equaliser or by oversampling).

**Exam tip:** For a signal with fm = 4 kHz, fs ≥ 8 kHz; in telephony fs = 8 kHz is used.

## Quantisation
Quantisation rounds each sample to one of L = 2^n levels, introducing error e = q̂ − q bounded by Δ/2 for a uniform mid-riser quantiser (Δ is the step size).

The quantisation noise power for a uniformly distributed error is:

Pq = Δ²/12

For a full-scale sinusoid of amplitude A with L levels, Δ = 2A/L and the signal power is A²/2, so:

(SQNR) ≈ 1.76 + 6.02n dB

Each additional bit improves SQNR by about 6 dB. Uniform quantisation is poor for speech because its amplitude distribution is non-uniform; **companding** (compression before transmission, expansion at the receiver) with μ-law or A-law improves the dynamic range.

**Exam tip:** Memorise SQNR = 6.02n + 1.76 dB for a full-scale sinusoid.

## Pulse-code modulation
PCM consists of sampling → quantising → encoding (binary words) → line coding for transmission. At the receiver the process is reversed: regeneration, decoding, reconstruction filtering.

Bit rate: Rb = n fs (bits/s); for telephony n = 8 and fs = 8 kHz, so Rb = 64 kbit/s per voice channel. PCM is robust to noise because each regenerator makes a fresh decision, but it requires synchronisation and has a wider bandwidth than analog transmission.

**Exam tip:** PCM bandwidth (null-to-null) is approximately n·fs for a rectangular pulse, i.e. n times the Nyquist bandwidth.

## Regenerative repeaters and performance
In a PCM link, the repeater demodulates the bits and re-transmits them; noise does not accumulate as it does in analog links, provided the bit error rate is small. The bit error probability depends on the pulse shape, the signal-to-noise ratio per bit Eb/N0, and the receiver filter.

## Multiplexing
Time-division multiplexing (TDM) interleaves samples from several channels. Framing bits and synchronisation are added so the receiver can identify each channel; the E1 carrier (2.048 Mbit/s, 32 channels) is a classic example.

## Quick self-check
1. State the sampling theorem.
   A: A signal band-limited to fm can be reconstructed exactly from samples at fs ≥ 2fm.
2. How many bits give an SQNR of about 50 dB for a full-scale sinusoid?
   A: n ≈ (50 − 1.76)/6.02 ≈ 8 bits.
3. Why is companding used in speech PCM?
   A: Speech has a wide dynamic range; companding gives more uniform SQNR for weak and strong talkers.
