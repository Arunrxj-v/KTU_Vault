# Electronic Communication (EE401) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers digital baseband communication: the elements of a digital system, sampling and reconstruction under the Nyquist theorem, pulse amplitude modulation and its use in time-division multiplexing, and pulse code modulation with A-law and µ-law companding.

## Elements of Digital Communication Systems
A digital communication system consists of:
- **Source:** generates the message, with source coding to remove redundancy.
- **Transmitter:** channel encoder (error protection), modulator, pulse shaping.
- **Channel:** the medium, adding noise, distortion, fading and interference.
- **Receiver:** demodulator, channel decoder, and destination.
Key performance measures are bit rate, bandwidth efficiency, power efficiency (bit error probability versus Eb/N0) and latency.

## Sampling and Reconstruction
The **Nyquist sampling theorem** states that a band-limited signal with maximum frequency fm can be perfectly reconstructed from samples taken at fs ≥ 2fm. The minimum rate 2fm is the Nyquist rate; undersampling (fs < 2fm) causes aliasing.
- An anti-aliasing low-pass filter precedes the sampler.
- **Ideal reconstruction filter:** an ideal low-pass filter with cutoff fs/2 reconstructs the signal from the sample impulses (sinc interpolation).
Practical reconstruction uses a zero-order hold followed by a smoothing filter, giving a staircase approximation.

## Pulse Amplitude Modulation (PAM) and TDM
In PAM, the amplitude of regularly spaced pulses is varied according to the message samples:
s(t) = Σ m(nTs)·p(t − nTs).
PAM is analog in amplitude but discrete in time; it can be transmitted directly (baseband) or used in digital systems after quantization. Natural sampling multiplies by the signal, flat-top sampling uses a sample-and-hold.
**Time-division multiplexing (TDM) with PAM:** several PAM channels are interleaved in time, each occupying its own slot in a frame; guard intervals prevent crosstalk. TDM needs synchronisation.

## Pulse Code Modulation (PCM)
PCM converts an analog signal into a bit stream:
1. Sampling at the Nyquist rate.
2. Quantization into L levels (uniform or non-uniform).
3. Encoding each level with n = log2 L bits.
The bit rate is Rb = n·fs. Quantization introduces error with power Δ²/12 for uniform quantization (Δ = step size), giving the signal-to-quantization-noise ratio SQNR ≈ 6.02n + 1.76 dB for a full-scale sinusoid. Increasing bits improves quality at the cost of bandwidth.
PCM advantages: robustness to noise, regeneration of pulses, digital storage and processing; drawback: larger bandwidth than analog transmission.

## A-law and µ-law Quantization (Companding)
Speech has a wide amplitude range, so uniform quantization wastes bits on small signals. Companding = compressing + expanding:
- **µ-law (North America/Japan):** y = sgn(x)·ln(1+µ|x|)/ln(1+µ), µ = 255 typically.
- **A-law (Europe/India):** piecewise-linear approximation with A = 87.6.
Both give fine resolution for low amplitudes and coarser resolution for large ones, producing a roughly constant SQNR over a wide input range, with 8 bits sufficient for telephony quality (64 kb/s).

## Quick self-check
1. What is the minimum sampling rate for a 4 kHz signal? - 8 kHz.
2. What is the bit rate of an 8 kHz-sampled, 8-bit PCM signal? - 64 kb/s.
3. What is companding used for? - To equalise the SQNR across the signal's dynamic range by non-uniform quantization.
