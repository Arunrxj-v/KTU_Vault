# Communication Engineering (IC405) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers amplitude modulation, the oldest and simplest analog modulation family. It explains how the message is superimposed on a carrier, how power is distributed among the carrier and sidebands, and how receivers recover the message.

## Amplitude modulation (AM)
In conventional AM the carrier amplitude is varied linearly with the message: s(t) = [A_c + m(t)] cos(2πf_c t).

- With a sinusoidal message m(t) = A_m cos(2πf_m t), the modulation index is μ = A_m / A_c.
- The spectrum consists of the carrier at f_c plus upper and lower sidebands at f_c ± f_m.
- Total power P_t = P_c (1 + μ²/2), where P_c is the unmodulated carrier power.
- Overmodulation (μ > 1) causes envelope distortion and must be avoided.

**Exam tip:** For μ = 1, only one third of the total power carries information - two thirds are wasted in the carrier.

## DSB-SC and SSB modulation
Suppressing the carrier improves efficiency.

- Double-sideband suppressed carrier (DSB-SC) multiplies the message directly by the carrier; it needs coherent detection.
- Single-sideband (SSB) removes one sideband as well, halving the bandwidth of DSB.
- Vestigial sideband (VSB) keeps a partial sideband and is common for television and data.
- SSB is used in HF voice communications because it is bandwidth- and power-efficient.

**Exam tip:** Bandwidth order: AM and DSB = 2f_m, SSB = f_m, VSB slightly more than f_m.

## AM generation and detection
- Generation: a square-law modulator or a balanced modulator (for DSB-SC) uses a nonlinear device followed by a band-pass filter.
- Detection: envelope detection (simple diode detector) works for AM with a carrier; synchronous detection is required for DSB-SC and SSB.

## Superheterodyne receiver
The receiver converts every incoming RF signal to a fixed intermediate frequency (IF) using a local oscillator: f_IF = f_RF − f_LO.

- Stages: RF amplifier → mixer → IF amplifier → detector → audio amplifier.
- Fixed IF filters give good selectivity and gain; image frequency rejection depends on the RF filter.
- Image frequency f_img = f_RF + 2f_IF (for high-side injection).

**Exam tip:** The superheterodyne architecture is a favourite Viva/essay topic - remember the image-frequency problem and its solution.

## Quick self-check
1. Define modulation index of AM. - μ = peak message amplitude / carrier amplitude.
2. Which AM variant has the narrowest bandwidth? - SSB.
3. Why is coherent detection needed for DSB-SC? - The carrier is suppressed, so the envelope carries no reference phase.
