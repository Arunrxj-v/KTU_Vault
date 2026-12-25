# Digital Communication (ECT284) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Standard PCM sends every quantised sample as an independent word, which wastes bandwidth when successive samples are correlated. This module covers differential coding (DPCM, delta modulation) that exploits that correlation, and the line codes used to put bits on a channel.

## Differential PCM (DPCM)
DPCM encodes the difference between the current sample and a prediction from previous samples:

d(k) = m(k) − m̂(k)

where m̂(k) is the prediction (typically m(k−1)). The difference has a smaller variance than the signal, so fewer bits per sample are needed for the same SQNR. The receiver reconstructs m(k) = d̂(k) + m̂(k). A quantiser inside the feedback loop limits propagation of errors.

**Exam tip:** Compare DPCM and PCM: DPCM reduces bit rate for correlated sources but is more sensitive to channel errors.

## Delta modulation (DM)
DM is the 1-bit special case of DPCM: each sample is encoded by whether the signal increased or decreased, and the receiver integrates the ±Δ steps.

m̂(k) = m̂(k−1) ± Δ

It is very simple but suffers two distortions:
- **Slope overload:** when the signal slope exceeds Δ·fs, the modulator cannot follow it.
- **Granular noise:** when the signal is nearly constant, the output toggles around it with amplitude Δ.

To avoid slope overload: Δ·fs ≥ 2π fm Am (max slope). Increasing Δ reduces slope overload but increases granular noise, so the SNR is bounded for sinusoidal inputs (roughly 30 dB at best for a simple DM).

**Exam tip:** Adaptive delta modulation (ADM) varies Δ with the signal slope, greatly improving the dynamic range.

## Comparison of waveform coders
- **PCM:** n bits/sample, fixed quality, needs word synchronisation.
- **DPCM:** n bits/sample but lower rate for the same quality on correlated signals.
- **DM:** 1 bit/sample, simplest hardware, limited dynamic range.

Speech at 64 kbit/s with PCM is "toll quality"; DPCM at 32 kbit/s and ADM at 16-32 kbit/s can approach it.

## Line codes
A line code maps binary digits to pulses matched to the channel.

- **Unipolar NRZ:** 0/1 as 0/V; has a DC component.
- **Polar NRZ:** ±V; no DC but no synchronisation for long runs.
- **NRZ and RZ:** return-to-zero has a transition in every 1, aiding clock recovery.
- **Manchester (split-phase):** a transition per bit (1 high-to-low, 0 low-to-high); self-clocking, used in Ethernet.
- **AMI (alternate mark inversion):** successive 1s alternate polarity; DC-free, but long runs of 0s lose timing.
- **Bipolar with 8-zero substitution (HDB3) and B8ZS:** insert violations to maintain timing in long zero runs.

**Exam tip:** Properties to quote: DC level, self-clocking ability, error detection, bandwidth, and transparency to long runs.

## Spectral properties and clock recovery
NRZ pulses of duration Tb have a sinc spectrum with first null at 1/Tb; RZ pulses are wider in bandwidth. Shaping with a raised-cosine filter limits bandwidth while controlling intersymbol interference (see Module 4). Clock recovery uses a non-linear circuit (e.g. squaring) that creates a spectral line at the bit rate, followed by a PLL.

## Quick self-check
1. What is slope overload in delta modulation?
   A: The integrator output cannot follow fast signal changes because the maximum step per sample Δ is too small.
2. Why does AMI have no DC component?
   A: Successive marks alternate in polarity, so the average is zero.
3. What is the bit rate of DPCM with 4 bits/sample at 8 kHz sampling?
   A: 32 kbit/s.
