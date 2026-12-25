# Electronic Communication (EE401) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers digital bandpass communication: the concept of a bandpass digital system, the basic modulation schemes ASK, PSK and FSK with their generation and detection methods, signal constellations, and M-ary schemes including QPSK, MSK and QAM.

## Digital Bandpass Communication System
Data are mapped to symbols, shaped into pulses, and modulated onto a carrier:
s(t) = A(t)·cos(2πfct + φ(t)).
The receiver mixes to baseband, filters, samples, and decides the symbol. Performance is measured by bit error rate (BER) versus Eb/N0 and by spectral efficiency (bits/s/Hz). Bandpass transmission fits the signal to the channel band.

## ASK, PSK and FSK
- **Amplitude shift keying (ASK/OOK):** the carrier amplitude switches between levels; for binary ASK, s(t) = 0 or A cos(2πfct). Generation is by mixing a pulse train with the carrier; detection is envelope or coherent. It is simple but sensitive to amplitude noise.
- **Phase shift keying (PSK/BPSK):** the carrier phase flips 0/180°; s(t) = A cos(2πfct + θi). Generation by balanced modulator; coherent detection with a carrier reference. It has a constant envelope and is more power-efficient than ASK.
- **Frequency shift keying (FSK):** the carrier frequency switches between f1 and f2; s(t) = A cos(2πfit). Generation by a voltage-controlled oscillator or switched oscillators; detection by two matched filters, discriminators, or PLL. It has a constant envelope and is robust, with wider bandwidth.
BER approximations in AWGN: BPSK/BFSK coherent = Q(√(2Eb/N0)); orthogonal BFSK non-coherent ≈ ½exp(−Eb/2N0).

## Signal Constellations and M-ary Schemes
A constellation plots the signal points in the I-Q plane; Euclidean distance between points determines error probability for a given energy. Grey coding minimises bit errors between neighbours.
- **M-ary signalling:** each symbol carries log2 M bits, trading power for bandwidth.
- **QPSK:** four points (0°, 90°, 180°, 270°), 2 bits/symbol, same BER as BPSK at equal Eb/N0 but double bandwidth efficiency.
- **MSK (minimum shift keying):** continuous-phase FSK with the minimum frequency spacing 1/2T for orthogonality (modulation index h = 0.5); constant envelope, compact spectrum, used in mobile/Bluetooth.
- **QAM (quadrature amplitude modulation):** combines amplitude and phase; 16-QAM and 64-QAM give high spectral efficiency but need higher SNR. It is common in digital TV, WiFi and modems.

## Generation and Detection Methods
- **Generation:** balanced modulators, quadrature I-Q modulators, VCOs for FSK/MSK.
- **Detection:** coherent detection requires carrier recovery (Costas loop, squaring loop); non-coherent detection uses envelope or energy comparison (useful for ASK/FSK). Matched filters optimise SNR before sampling. **Exam tip:** sketch the I-Q constellation and the modulator/demodulator block diagram for QPSK - a standard long question.

## Quick self-check
1. Which scheme has a constant envelope and is least sensitive to nonlinear amplifiers? - FSK/MSK (also BPSK).
2. How many bits per symbol does 16-QAM carry? - 4 bits.
3. What is the modulation index of MSK? - h = 0.5.
