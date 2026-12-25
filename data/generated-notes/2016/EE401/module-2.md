# Electronic Communication (EE401) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers angle modulation - frequency and phase modulation - including narrowband and wideband FM spectra, modulation and demodulation, pre-emphasis and de-emphasis, FM transmitters and receivers, receiver noise and noise figure, and the SNR performance of analog schemes in AWGN.

## Frequency and Phase Modulation
For a carrier Ac cos(θ(t)):
- **Phase modulation (PM):** θ(t) = 2πfct + kp·m(t).
- **Frequency modulation (FM):** instantaneous frequency fi(t) = fc + kf·m(t), so θ(t) = 2πfct + 2πkf∫m(t)dt.
PM and FM are related by differentiation/integration of the message. Both have a constant envelope, which makes them immune to amplitude noise - an important advantage.

## Narrowband and Wideband FM Spectra
- **Narrowband FM (NBFM):** modulation index β = Δf/fm ≪ 1; the spectrum resembles AM with sidebands at fc ± fm but with opposite phase. Bandwidth ≈ 2fm.
- **Wideband FM (WBFM):** β > 1; the spectrum contains the carrier and sidebands at fc ± nfm with amplitudes Jn(β) (Bessel functions of the first kind).
- **Carson's rule:** bandwidth B ≈ 2(Δf + fm) = 2fm(β + 1). The modulation index is β = Δf/fm; Δf = kf·Am.
FM trade-off: wider bandwidth for better noise performance.

## FM Modulation and Demodulation
- **Modulation:** direct methods vary oscillator frequency with a varactor or reactance modulator; indirect methods (Armstrong) generate NBFM and multiply the frequency deviation.
- **Demodulation:** a discriminator converts frequency changes to amplitude changes. Examples: slope detector, Foster-Seeley discriminator, ratio detector, and the phase-locked loop (PLL) demodulator.
- **Pre-emphasis:** at the transmitter, a high-pass filter boosts higher modulating frequencies to equalise the noise spectrum; **de-emphasis:** at the receiver, a complementary low-pass filter restores the signal and attenuates high-frequency noise. This improves FM output SNR.
- **FM transmitter:** audio pre-emphasis → modulator → oscillator → frequency multipliers/amplifier → antenna. **FM receiver:** RF amplifier → mixer → IF → limiter → discriminator → de-emphasis → audio amplifier.

## Noise in Receivers and Noise Figure
- **Thermal noise** has power Pn = kTB (k = Boltzmann constant, T temperature, B bandwidth).
- **Noise figure:** F = SNRin/SNRout = (Sin/Nin)/(Sout/Nout), often expressed in dB. For cascaded stages, Friis's formula: F = F1 + (F2−1)/G1 + (F3−1)/(G1G2) + ...
- Noise temperature: Te = (F−1)T0, with T0 = 290 K.

## Performance in AWGN: SNR and Figure of Merit
For AM with envelope detection, the output SNR is approximately SNRout = (μ²/2)·SNRin (better with coherent detection).
For FM, the output SNR is SNRout = 3β²(β+1)·SNRin (for β ≫ 1), so FM has a large improvement factor - the figure of merit - at the cost of bandwidth. There is a threshold effect: below a certain input SNR, FM performance falls sharply (click noise). **Exam tip:** derive or state the FM figure of merit and explain the threshold effect.

## Quick self-check
1. State Carson's rule. - B ≈ 2(Δf + fm).
2. What does pre-emphasis do? - Boosts high modulating frequencies before transmission to improve noise performance.
3. Define noise figure. - The ratio of input SNR to output SNR of a receiver.

