# Communication Engineering (IC405) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Digital communication converts analog information into bits and transmits those bits over analog waveforms. This module covers sampling and quantisation, pulse-code modulation, digital modulation schemes and the multiplexing techniques that let many signals share a channel.

## Sampling and quantisation
- Sampling theorem: a signal band-limited to f_m can be reconstructed exactly from samples taken at f_s ≥ 2f_m (Nyquist rate).
- An anti-alias low-pass filter must precede the sampler.
- Quantisation rounds each sample to one of L = 2^n levels, producing quantisation noise with power Δ²/12 for step size Δ.
- SQNR for a full-scale sinusoid is approximately 6.02n + 1.76 dB.

Example: 8-bit quantisation gives SQNR ≈ 50 dB.

**Exam tip:** Aliasing occurs when f_s < 2f_m - remember the folded frequency f_s − f.

## Pulse code modulation (PCM)
PCM represents each quantised sample by n bits, so the bit rate is R_b = n f_s.

- Encoding may use uniform or companded (A-law/μ-law) quantisation.
- Bandwidth for a binary PCM channel is roughly R_b / 2 for baseband with ideal filtering.
- PCM is robust but requires synchronisation (bit, word and frame sync).
- Delta modulation and DPCM are differential alternatives that exploit signal correlation.

**Exam tip:** Compare PCM and delta modulation: PCM has better SNR for the same bit rate on most signals but delta modulation is simpler.

## Digital modulation
- ASK: amplitude of the carrier switches.
- FSK: carrier frequency shifts (continuous-phase FSK is common).
- PSK: phase carries the information (BPSK, QPSK).
- QAM: combined amplitude and phase (16-QAM carries 4 bits per symbol).
- Symbol rate R_s and bit rate R_b = R_s log₂ M for M-ary signalling.

**Exam tip:** For the same average energy, higher-order QAM increases data rate but reduces noise margin.

## Multiplexing
- FDM: each user gets a different frequency band (used in AM/FM broadcasting).
- TDM: users share a frequency but take turns in time slots (used in PCM telephone networks).
- CDMA: users share time and frequency with distinct spreading codes.
- WDM is frequency-division multiplexing at optical frequencies.

**Exam tip:** A TDM frame with n channels and p bits per sample at f_s has bit rate n p f_s.

## Quick self-check
1. State the Nyquist sampling criterion. - f_s ≥ 2f_m for a signal band-limited to f_m.
2. How many bits per symbol does 16-QAM carry? - log₂16 = 4 bits.
3. What is the bit rate of a 4-channel PCM system with 8-bit samples at 8 kHz? - 4 × 8 × 8000 = 256 kbit/s.
