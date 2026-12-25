# Analog Communication (ECT283) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module treats angle modulation: frequency modulation (FM) and phase modulation (PM). It develops the modulation index, bandwidth estimates, generation and detection circuits, and the noise behaviour that makes FM attractive for high-quality audio.

## FM and PM
In angle modulation the angle of the carrier is varied while its amplitude stays constant:

s(t) = Ac cos[2πfct + φ(t)]

- **PM:** φ(t) = kp m(t); the instantaneous phase follows the message.
- **FM:** the instantaneous frequency is fi(t) = fc + kf m(t), so φ(t) = 2πkf ∫m(τ)dτ.

For a sinusoidal message Am cos(2πfmt), the frequency deviation is Δf = kf Am and the modulation index is:

β = Δf/fm

FM and PM are related: PM is FM of the derivative of the message, and FM is PM of its integral.

**Exam tip:** FM has constant envelope, so a limiter can remove amplitude noise; PM is used in PSK-style digital schemes.

## Bandwidth and spectrum of FM
The FM spectrum consists of a carrier and sidebands spaced fm apart whose amplitudes are Bessel functions Jn(β).

- **Carson's rule:** B ≈ 2(Δf + fm) = 2fm(1 + β).
- For β << 1 (narrowband FM) B ≈ 2fm, like AM.
- For β >> 1 (wideband FM) B ≈ 2Δf, giving a large processing gain.

**Exam tip:** Carson's rule gives the bandwidth containing about 98% of the power; use it unless the problem asks for a Bessel expansion.

## FM generation
- **Direct method:** the carrier frequency of an oscillator is varied by a reactance modulator (varactor diode). It is simple and gives large deviation but poor centre-frequency stability.
- **Indirect method (Armstrong):** narrowband FM is produced by phase modulation, then frequency multipliers increase both deviation and carrier frequency; a mixer shifts the result to the final frequency. It gives excellent stability.

**Exam tip:** In the Armstrong transmitter, deviation and carrier frequency are multiplied together, so the modulation index is unchanged by multiplication but changed by the mixer.

## FM detection
- **Slope detector:** a tuned circuit converts deviation to amplitude variation, followed by an envelope detector.
- **Balanced discriminator (Foster–Seeley):** two tuned circuits produce an S-shaped output centred on fc.
- **Ratio detector:** a discriminator variant with an envelope limiter that is less sensitive to amplitude noise.
- **PLL detector:** the phase-locked loop tracks the FM input and the VCO control voltage is the demodulated output; it has excellent linearity and threshold performance.

**Exam tip:** Pre-emphasis at the transmitter and de-emphasis at the receiver improve FM SNR at high modulating frequencies (the "FM noise triangle" is counteracted).

## Noise in FM
FM output SNR improves with β because the signal power is concentrated while noise is spread over a wider bandwidth. However, below a certain input SNR the demodulator "falls off" into the **threshold effect**, producing impulsive clicks. A PLL detector and a pre-emphasis network lower the threshold. FM is therefore characterised by a threshold and by a capture ratio.

## Quick self-check
1. Define the FM modulation index.
   A: β = Δf/fm, the ratio of peak frequency deviation to modulating frequency.
2. State Carson's rule.
   A: B ≈ 2(Δf + fm) = 2fm(1+β).
3. Why is FM more noise-resistant than AM?
   A: Its constant envelope allows limiters to remove amplitude noise, and wider bandwidth trades for improved SNR above threshold.
