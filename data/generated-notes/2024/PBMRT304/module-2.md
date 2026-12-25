# Analog Electronics (PBMRT304) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers feedback, oscillators, the 555 timer and the phase-locked loop. It links the Barkhausen criterion to LC and RC oscillator circuits, derives the timing relations of the 555, and explains PLL capture and lock behaviour.

## Feedback: concept
Feedback returns a fraction of the output to the input.
- Positive feedback increases the input and can cause instability - the basis of oscillators.
- Negative feedback opposes the input; it reduces gain but improves bandwidth, reduces distortion, and changes input/output impedance.
- Gain with feedback Af = A/(1 + Aβ); the product Aβ is the loop gain (Aβ > 0 for negative feedback).

## Oscillators and the Barkhausen criterion
An oscillator generates a periodic output without an input. The **Barkhausen criterion** requires loop gain Aβ = 1 with a total phase shift of 0° (or 360°) around the loop - the amplifier plus the feedback network.
- LC oscillators use a resonant tank for frequency; RC oscillators use RC networks and suit audio frequencies.
- Classification: sine-wave (LC, RC, crystal) and non-sine (multivibrators).
- Hartley oscillator: inductive feedback with a tapped coil, f = 1/(2π√(LC)). Colpitts oscillator: capacitive feedback with a split capacitor, f = 1/(2π√(LC_eq)) where C_eq is the series combination of the two capacitors.
- RC phase-shift oscillator: an amplifier with 180° inversion plus three RC sections giving 180° at the oscillation frequency, **f = 1/(2πRC√6)** for identical sections; the amplifier gain must be at least 29.
- An analysis of the RC phase-shift network shows the attenuation of three identical sections is 1/29 at that frequency.

**Exam tip:** State the Barkhausen criterion first, then show the phase shift of each block - this earns most of the credit.

## 555 timer IC
The 555 contains two comparators (thresholds at 2/3 VCC and 1/3 VCC), a flip-flop, a discharge transistor and an output driver.
- Monostable: one trigger produces one output pulse; **T = 1.1 RC**.
- Astable: free-running square wave; charge through R1 + R2, discharge through R2, so **T_high = 0.693(R1 + R2)C**, **T_low = 0.693 R2 C**, total T = 0.693(R1 + 2R2)C, duty cycle = (R1 + R2)/(R1 + 2R2).
- Applications: pulse generation, timers, PWM, LED flashers.
**Exam tip:** Derive the astable time period from the capacitor charging equation Vc = VCC(1 − e^(−t/RC)) between 1/3 and 2/3 VCC.

## PLL
A PLL keeps a VCO locked to an input frequency.
- Blocks: phase detector, low-pass loop filter, VCO, and often a divider in the feedback path.
- IC 565 includes the phase detector, amplifier and VCO; its pin diagram has input pins, VCO output, filter pins and supply.
- VCO analysis: the output frequency changes linearly with control voltage over a range.
- Capture range: the band of input frequencies within which the loop can initially acquire lock. Lock range: the wider band within which it stays locked once locked - capture range is always smaller because the loop filter attenuates slow acquisition.
- Applications: FM demodulation, frequency synthesis, clock recovery, tone detection.
- Relationships for the 565: lock range ≈ ±8 f0/VCC, and capture range depends on the filter time constant.

## Quick self-check
1. State the Barkhausen criterion. - Loop gain of unity with zero (or 360°) total phase shift.
2. Astable 555 with R1 = R2 = 10 kΩ, C = 0.1 μF? - T = 0.693(10 k + 20 k)(0.1 μ) ≈ 2.08 ms.
3. Why is the capture range smaller than the lock range? - The loop filter attenuates the beat signal during acquisition, so locking is harder to start than to maintain.
