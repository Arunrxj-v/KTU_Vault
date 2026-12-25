# Analog Electronics(Mc) (EC209) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module explains how negative feedback shapes amplifier performance and how positive feedback, tamed by a frequency-determining network, produces oscillators. It covers feedback topologies, the Barkhausen criterion, RC phase-shift, Hartley and Colpitts oscillators, and frequency stability.

## Negative feedback
Definition: Returning a fraction of the output to the input in phase opposition.
- Gain with feedback: Af = A/(1 + A beta), where beta is the feedback factor and (1 + A beta) the desensitivity factor.
- Benefits: less gain sensitivity to device variation, wider bandwidth, lower distortion, changed input and output impedance.
- Costs: reduced overall gain, and possible instability if phase margin is poor.
**Past KTU question:** Differentiate between negative and positive feedback concepts.

## Feedback topologies
Definition: The four ways a feedback network connects around an amplifier.
- Voltage-series (voltage sampling, series mixing): raises input resistance, lowers output resistance.
- Voltage-shunt: lowers both input and output resistance.
- Current-series: raises both.
- Current-shunt: raises output resistance and lowers input resistance.
- Identify the topology by what is sampled at the output (voltage or current) and how it is mixed at the input (series or shunt).
**Past KTU question:** Explain any two feedback topologies with appropriate block diagrams.

## Oscillator criteria
Definition: Conditions for a circuit to sustain self-generated oscillations.
- Barkhausen criterion: loop gain A beta = 1 with 0 degrees (or 360 degrees) total phase shift at the oscillation frequency.
- At start-up A beta is slightly greater than 1; saturation or automatic gain control reduces it to exactly 1.
- The frequency-determining network supplies the phase shift: 180 degrees from an inverting amplifier plus 180 degrees from the network.
- Amplitude stability needs a nonlinear gain-limiting mechanism.
**Past KTU question:** Explain the criteria for the oscillator circuit.

## RC phase-shift oscillator
Definition: An oscillator using three cascaded RC sections to produce 180 degrees of phase shift.
- Each section contributes about 60 degrees at f0, giving 180 degrees, plus 180 degrees from the CE amplifier.
- f0 = 1/(2 pi RC sqrt(6)) for three identical sections, and the amplifier gain must be at least 29.
- Advantage: good waveform at low frequencies. Drawback: component spread and high required gain.
**Past KTU question:** Derive the frequency of oscillation for the RC phase-shift oscillator with a neat circuit diagram.

## LC oscillators: Hartley and Colpitts
Definition: Oscillators using an LC tank as the frequency-determining network.
- The tank resonates at f0 = 1/(2 pi sqrt(LC)); Q determines selectivity.
- Hartley: tapped inductor (L1, L2) with one capacitor; feedback from the inductive divider; f0 = 1/(2 pi sqrt((L1 + L2) C)).
- Colpitts: two capacitors in series with one inductor; feedback from the capacitive divider; f0 = 1/(2 pi sqrt(L C1 C2/(C1 + C2))).
- Colpitts has better high-frequency stability because capacitors are less temperature-dependent; Hartley needs a tapped coil.
**Past KTU question:** Elaborate on the tank circuit of Hartley and Colpitts oscillators; derive the frequency of oscillation of the Colpitts oscillator with a diagram.

## Frequency stability and crystal oscillators
Definition: The ability of an oscillator to maintain a constant frequency.
- It depends on tank Q, component temperature coefficients and active-device parasitics.
- Quartz crystals have extremely high Q (10^4 to 10^6), giving stability of 1 in 10^6 or better.
- AT-cut crystals have low temperature drift and are used in clocks and radios.

## Quick self-check
1. State the Barkhausen criterion.
   Answer: Loop gain A beta = 1 with a total loop phase shift of 0 or 360 degrees at the oscillation frequency.
2. What phase shift does each RC section give at f0 in a three-section RC oscillator?
   Answer: About 60 degrees, for 180 degrees total.
3. Why does the Colpitts oscillator have better frequency stability than Hartley?
   Answer: It relies on capacitors, which are more stable than inductors, and the coil is not tapped.
