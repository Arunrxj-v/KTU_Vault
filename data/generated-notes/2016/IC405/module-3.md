# Communication Engineering (IC405) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Angle modulation varies the frequency or phase of the carrier instead of its amplitude. It offers much better noise immunity than AM at the cost of wider bandwidth, and it is the basis of FM broadcasting, PM data links and many radar systems.

## FM and PM fundamentals
- Frequency modulation: instantaneous frequency f_i = f_c + k_f m(t).
- Phase modulation: instantaneous phase φ_i = 2πf_c t + k_p m(t).
- For a sinusoidal message A_m cos(2πf_m t), frequency deviation Δf = k_f A_m and modulation index β = Δf / f_m.
- PM and FM are related: FM is the integral of the modulating signal applied to a PM modulator.

**Exam tip:** β = Δf / f_m is dimensionless; narrowband FM corresponds to β < 1.

## Spectrum and bandwidth
Angle modulation produces an infinite number of sidebands described by Bessel functions J_n(β).

- About 98% of the power lies within the bandwidth given by Carson's rule: B ≈ 2(Δf + f_m) = 2f_m(β + 1).
- Narrowband FM (β ≪ 1) resembles AM with a bandwidth of 2f_m.
- Wideband FM (β ≫ 1) has B ≈ 2Δf.

Example: an FM broadcast signal with Δf = 75 kHz and f_m = 15 kHz needs B ≈ 2(75 + 15) = 180 kHz.

**Exam tip:** Carson's rule is almost always asked; state both the general and the wideband forms.

## Generation and detection
- Direct generation: voltage-controlled oscillator (reactance modulator) varies the oscillator frequency.
- Indirect generation: Armstrong method - narrowband PM followed by frequency multiplication.
- Detection: slope detector, Foster-Seeley discriminator, ratio detector, or a phase-locked loop (PLL).
- Limiters remove amplitude noise before detection.

**Exam tip:** A PLL demodulator is preferred because it tracks the carrier and provides a linear output.

## FM versus AM
- FM: constant envelope, so amplitude noise and fading are largely rejected; wider bandwidth; capture effect.
- AM: narrow bandwidth, simple hardware, but poor noise performance.
- FM improvement comes at the expense of band occupancy, which is why FM is used at VHF and above.

## Quick self-check
1. Define modulation index for FM. - β = Δf / f_m.
2. State Carson's rule. - B ≈ 2(Δf + f_m).
3. Why does FM reject amplitude noise? - The information is in frequency; a limiter strips amplitude variations.
