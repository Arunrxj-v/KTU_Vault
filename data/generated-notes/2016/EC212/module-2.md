# Linear Integrated Circuits And Digital Electronics(Mc) (EC212) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module applies the op-amp to signal shaping and generation: clippers and clampers, active filters, and comparator circuits such as the Schmitt trigger. Active filters are emphasised because they avoid inductors and can provide gain. These circuits are standard exam favourites and widely used in instrumentation.

## Clippers and clampers with op-amps
Definition: Wave-shaping circuits that limit or shift a signal's amplitude.
- A precision clipper places a diode inside the feedback loop, removing the diode drop so the clipping level is set by a reference voltage.
- A positive clipper passes the negative part; a negative clipper passes the positive part; biased versions set arbitrary thresholds.
- A clamper uses a capacitor and diode to shift the DC level; with an op-amp the clamping level is precise and buffered.
- Applications: ADC input protection, waveform generation, TV signal processing.
**Past KTU question:** How can we clamp a signal using the operational amplifier; describe positive and negative clippers with circuit diagrams and waveforms.

## Active filters
Definition: Filters built with op-amps and RC networks rather than inductors.
- First-order low-pass: f0 = 1/(2 pi RC), passband gain = -Rf/R1 in the inverting configuration.
- Second-order (Sallen-Key): two RC sections plus an op-amp, characterised by f0 and Q.
- High-pass swaps R and C; band-pass cascades low and high sections; band-stop sums with a tuned notch.
- Filter types: Butterworth (maximally flat), Chebyshev (ripple but sharper), Bessel (linear phase).
- Design example: for f0 = 2 kHz choose C = 10 nF, then R = 1/(2 pi f0 C) = 7.96 kOhm.
**Past KTU question:** Design a first-order low pass filter of cut-off frequency 2 kHz with a passband gain of ...; elucidate a second order low pass filter; using the frequency response graph explain low-pass, high-pass, wide/narrow band-pass and band-stop filters.

## Schmitt trigger
Definition: A comparator with positive feedback, giving hysteresis.
- Upper and lower threshold voltages VUT and VLT; the hysteresis width is set by the feedback divider.
- The output swings between +Vsat and -Vsat, giving clean switching even with noisy inputs.
- Inverting and non-inverting versions exist; for +/-3 V thresholds with Vs = 10 V, pick the resistor ratio accordingly.
- Applications: noise immunity, square-wave generation and zero-crossing detection with hysteresis.
**Past KTU question:** Design a Schmitt trigger of threshold voltage value +/- 3 V.

## Other linear applications
Definition: Additional op-amp circuits used across electronics.
- Comparators, precision rectifiers, peak detectors and sample-and-hold circuits.
- Instrumentation amplifier (three op-amps): high input impedance, differential gain and high CMRR.
- Integrator and differentiator give 1/s and s responses, with practical resistor and capacitor limits.
- Voltage references and regulators: an op-amp plus a pass transistor.

## Quick self-check
1. What advantage does an active filter have over a passive RC filter?
   Answer: No inductors, gain is possible, and buffering prevents load-impedance effects.
2. What is hysteresis in a Schmitt trigger?
   Answer: Two different thresholds depending on output state, which prevents chatter on noisy inputs.
3. For a first-order low-pass with R = 7.96 kOhm and C = 10 nF, what is f0?
   Answer: Approximately 2 kHz.
