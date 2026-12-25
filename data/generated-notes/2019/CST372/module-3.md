# Data And Computer Communication (CST372) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module studies the four data-to-signal conversions: digital data to digital signal (line coding), analog data to digital signal (PCM and delta modulation), digital data to analog signal (ASK/FSK/PSK), and analog data to analog signal (AM/FM/PM).

## Digital Data to Digital Signal (Line Coding)
Line coding maps bits onto voltage levels inside the channel.

- **NRZ (Non-Return-to-Zero):** level holds for the whole bit period; level never returns to zero mid-bit. Variants NRZ-L (level encodes bit) and NRZ-I (invert on 1). Simple, but poor synchronization and a DC component.
- **RZ (Return-to-Zero):** signal returns to zero in the middle of each bit, giving a transition for synchronization at the cost of wider bandwidth.
- **Multilevel binary:** more than two levels, e.g. bipolar-AMI (alternate mark inversion) where 1s alternate + and -, giving no DC for long 0 runs; and pseudoternary.
- **Biphase:** Manchester (transition mid-bit, 0 or 1 by direction) and differential Manchester; self-clocking with transitions every bit, at the price of higher bandwidth.

**Exam tip:** Draw the waveform for a short bit string (e.g. 01101011) in NRZ-L, NRZ-I, Manchester and AMI - this is a common question type.

## Analog Data to Digital Signal
- **Sampling theorem:** a band-limited signal of highest frequency fm can be reconstructed exactly if sampled at fs ≥ 2·fm.
- **PCM (Pulse Code Modulation):** sample, quantize, encode. Bit rate = fs × n where n is bits per sample. Quantization error (noise) falls about 6 dB per extra bit; SNR_dB ≈ 6.02n + 1.76.
- **Delta Modulation (DM):** sends one bit per sample indicating whether the signal rose or fell relative to the previous reconstructed value. Simple but limited by slope overload and granular noise.

**Exam tip:** For a 4 kHz voice channel sampled at 8 kHz with 8 bits per sample, PCM gives 64 kbps - a standard result worth memorizing.

## Digital Data to Analog Signal
Modulation shifts a digital signal onto a carrier.

- **ASK (Amplitude Shift Keying):** carrier amplitude switches between two levels; simple but noise-sensitive.
- **FSK (Frequency Shift Keying):** two (or more) frequencies represent bits; robust to noise, used in modems and Bluetooth.
- **PSK (Phase Shift Keying):** phase encodes bits; BPSK (two phases) and QPSK (four phases, 2 bits/symbol). Higher-order PSK carries more bits but needs higher SNR.
- Constellation diagrams show the signal set; QAM combines amplitude and phase.

## Analog Data to Analog Signal
- **AM (Amplitude Modulation):** carrier amplitude varies with the modulating signal; sidebands at fc ± fm; bandwidth = 2·fm. Susceptible to noise.
- **FM (Frequency Modulation):** carrier frequency varies with the message; constant amplitude gives better noise immunity at the cost of wider bandwidth (Carson's rule: B ≈ 2(Δf + fm)).
- **PM (Phase Modulation):** carrier phase varies with the message; closely related to FM.

**Exam tip:** Explain why FM beats AM on noise immunity, and why that advantage costs bandwidth.

## Quick self-check
1. Minimum sampling rate for a signal band-limited to 10 kHz? - 20 kHz (Nyquist).
2. Bit rate of PCM for 8 kHz sampling at 8 bits? - 64 kbps.
3. Which modulation is most robust to amplitude noise? - FSK, since information is carried in frequency, not amplitude.
