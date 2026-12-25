# Electronic Circuits (ECT281) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Negative feedback trades gain for stability, bandwidth, and impedance control. Positive feedback with a frequency-selective network produces oscillators. This module covers both.

## Negative feedback
With open-loop gain A and feedback factor β: A_f = A/(1 + Aβ); the loop gain is Aβ.

Four topologies: voltage-series, voltage-shunt, current-series, current-shunt.

Effects (for Aβ >> 1):
- Gain is desensitised (reduced by 1 + Aβ).
- Bandwidth increases by the same factor.
- Harmonic distortion is reduced.
- Input and output impedances change up or down depending on topology.

**Exam tip:** Identify the topology from how the feedback is sensed (voltage/current) and mixed (series/shunt) before deriving A_f.

## Oscillators
Barkhausen criterion: for sustained oscillation, the loop-gain magnitude is 1 and the total phase shift is 0 (or 2πn) at the oscillation frequency.

- **RC phase-shift oscillator:** three RC sections give 180°, plus 180° from the amplifier; f = 1/(2π√6 RC).
- **Wien bridge:** lead-lag network with a non-inverting amplifier; f = 1/(2πRC); needs gain ≈ 3.
- **LC oscillators:** Hartley (tapped inductor) and Colpitts (tapped capacitor); f = 1/(2π√(LC)).
- **Crystal oscillator:** quartz has extremely high Q, giving very stable frequency.

## Practical oscillator issues
Amplitude is set by non-linearity or automatic gain control; oscillation requires loop gain slightly greater than 1 at startup; noise and parasitic capacitance shift frequency.

## Feedback in practice
- Series mixing raises input resistance; shunt mixing lowers it. Voltage sensing lowers output resistance; current sensing raises it.
- Stability: loop gain must not reach 1 with an extra 180° of phase. Gain and phase margins measure the distance from instability, and compensation capacitors prevent oscillation.
- Example: A = 100 and β = 0.1 give A_f = 100/11 ≈ 9.1, with an 11-fold bandwidth increase.
- Feedback also reduces sensitivity to component tolerances.

In multistage amplifiers, feedback is applied around the whole chain, so the loop gain includes every stage and the compensation must account for all of them.

## Quick self-check
1. State Barkhausen's criterion. - Loop-gain magnitude 1 and total phase shift 0 (mod 2π).
2. What is the frequency of a Wien bridge oscillator with equal R and C? - f = 1/(2πRC).
3. Which oscillator is the most frequency-stable? - Crystal.
