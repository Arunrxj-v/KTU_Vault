# POWER ELECTRONICS AND DRIVES (MR404) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers switch-mode DC-AC voltage-source inverters: single-phase half and full bridge, sinusoidal PWM and its modes, three-phase PWM VSI with third-harmonic injection, current-regulated VSI, current-source inverters, and the utility-interface problem with IEEE 519 and active power-factor correction.

## Voltage source inverters (VSI)
In a VSI the DC source is a stiff voltage (capacitor). Devices are switched so that the output alternates.
- **Single-phase half-bridge** - two devices, output is ±Vin/2.
- **Single-phase full-bridge** - four devices, output is ±Vin.

Square-wave operation gives a quasi-square output rich in harmonics; the fundamental magnitude can be controlled by PWM.

## Sinusoidal PWM
A sinusoidal reference is compared with a triangular carrier. The output pulses have a sinusoidal average. **Amplitude modulation index** ma = Vref/Vcarrier controls the fundamental; **frequency modulation index** mf = fcarrier/fref determines which harmonics appear.

- **Linear mode** (ma <= 1): fundamental amplitude proportional to ma.
- **Over-modulation** (ma > 1): fundamental rises more slowly toward the square-wave limit.
- **Square-wave mode**: maximum fundamental, the harmonic spectrum is odd harmonics with decreasing amplitude.

**Bipolar PWM** switches the pair between +Vin and -Vin; **unipolar PWM** switches legs such that output goes between +Vin and 0 and 0 and -Vin, effectively doubling switching frequency in the ripple and reducing harmonics.

Merits: controllable fundamental, reduced low-order harmonics; demerits: switching losses, EMI. **Dead time (blanking time)** prevents shoot-through during leg transitions but introduces distortion.

**Harmonic spectrum**: in linear PWM, significant harmonics cluster around mf and 2mf, with sidebands; the first major harmonic is at mf - 2 or similar.

## Three-phase PWM VSI
Three legs, 120 degrees apart, produce a six-step or PWM output. For linear sinusoidal modulation, the maximum line-to-line fundamental RMS is about 0.612 Vin (sinusoidal), limited by the peak of the modulation. **Third harmonic injection** adds a common-mode zero-sequence component that flattens the reference, extending the linear range by about 15% (to 0.707 Vin line-to-line), without affecting the line-to-line voltage.

## Current-regulated VSI
- **Tolerance-band (hysteresis) current control** - the switch toggles when current exceeds a band around the reference; fast but variable switching frequency.
- **Fixed-frequency operation** - average current control with a PWM comparator; predictable harmonics.

Single-phase current-source inverters (IGBT-based): a DC current source feeds a bridge; output current is impressed, with a capacitor across the load. Comparison: CSI has inherent short-circuit protection and regenerative capability but requires bulky inductor; VSI is more common and has good dynamics.

## Utility interface
Diode rectifiers draw highly non-sinusoidal current - high THD, low power factor, and harmonic injection into the grid. The **IEEE 519** standard limits harmonic distortion at the point of common coupling by total and individual harmonic orders. Mitigation:
- Passive filters.
- **Active shaping of input line current** - the input current is controlled to follow the sine reference.
- **Single-phase front-end boost converter** - a boost converter between the rectifier and DC bus, with a current controller forcing the inductor current to track the rectified sine; the output voltage is regulated while power factor approaches unity. Block diagram: rectifier -> boost inductor -> switch -> DC bus capacitor, with current and voltage loops.

**Exam tip:** Sketch the hysteresis current waveform with the tolerance band and the PWM comparator scheme.

## Quick self-check
1. What does the modulation index control in PWM? - The fundamental output voltage amplitude.
2. Why is dead time needed? - To avoid shoot-through when both devices in a leg are momentarily on.
3. What is the benefit of third-harmonic injection? - It extends the linear modulation range by about 15% without distorting line-to-line voltages.
