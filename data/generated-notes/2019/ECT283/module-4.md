# Analog Communication (ECT283) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module looks at the practical transmitter and receiver hardware that ties modulation theory to real radios: filters, mixers, oscillators, IF amplifiers and automatic gain control, using the superheterodyne architecture as the central example.

## AM transmitter
A typical AM broadcast transmitter has:
- **RF oscillator** with a crystal-controlled carrier.
- **Buffer and intermediate power amplifier** stages to isolate the oscillator.
- **Modulator** (Class B or Class C high-level modulation) that varies the final amplifier's supply according to the audio.
- **Audio chain:** microphone preamplifier, compressor, and low-pass filter limiting the audio to fm.
- **Antenna matching network.**

Low-level modulation modulates at low power and then amplifies linearly; high-level modulation modulates the final stage and is more efficient.

**Exam tip:** Class C amplifiers are used for the carrier because they are efficient; the modulator must supply the audio power.

## Superheterodyne receiver
The incoming RF signal from the antenna passes through a preselector (RF filter), is amplified by an RF amplifier, and is mixed with a local oscillator to produce a fixed **intermediate frequency (IF)**.

Block diagram: antenna → preselector/RF amplifier → mixer → IF amplifier/filter → demodulator → audio amplifier → loudspeaker, with the local oscillator feeding the mixer and AGC fed back to the RF/IF stages.

Advantages:
- Fixed-frequency IF filters give high selectivity and stable gain.
- Demodulation is done at a convenient frequency.
- Each stage is optimised separately.

**Exam tip:** The down-conversion is frf = fLO − fIF (high-side injection) or fLO = frf + fIF; the image frequency fimg = frf + 2fIF must be filtered out.

## Mixers, oscillators and AGC
- **Mixer:** a non-linear device (diode ring, dual-gate MOSFET, Gilbert cell) that multiplies RF and LO to produce sum and difference frequencies; the IF filter selects the difference.
- **Local oscillator:** must be stable and tunable; in modern receivers a frequency synthesiser (PLL) is used.
- **AGC (automatic gain control):** rectifies the IF output and feeds a control voltage back to the gain of RF/IF stages, so weak and strong stations produce similar audio levels.

**Exam tip:** AGC time constant must be longer than the lowest modulation frequency to avoid envelope distortion.

## FM receiver
An FM receiver is also superheterodyne but uses a limiter before the discriminator and de-emphasis after it. The IF is typically 10.7 MHz, with a wider IF bandwidth set by Carson's rule. A stereo decoder extracts the left and right channels from the multiplexed signal (L+R baseband, L−R DSB at 38 kHz, and a 19 kHz pilot).

## Comparison and applications
| Property | AM | FM |
|---|---|---|
| Bandwidth | 2fm | 2fm(1+β) |
| Noise | poor | good above threshold |
| Efficiency | up to 33% | constant envelope |
| Use | broadcast, airband | broadcast, two-way radio |

**Exam tip:** FM broadcast uses β ≈ 5 (Δf = 75 kHz, fm up to 15 kHz), giving B ≈ 180 kHz.

## Quick self-check
1. Why is the IF fixed in a superheterodyne receiver?
   A: It allows highly selective, stable filters and gain stages to work on every station regardless of RF frequency.
2. What is the image frequency?
   A: fimg = frf + 2fIF, a frequency that also produces the IF after mixing and must be rejected by the preselector.
3. What does AGC do?
   A: It adjusts RF/IF gain according to the received signal strength to keep the demodulator input roughly constant.
