# Electronic Devices And Circuits (RAT203) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module deals with feedback, oscillators, and timer ICs. Feedback determines gain, impedance, and bandwidth; oscillators convert DC to AC using positive feedback; the 555 timer is the standard building block for timing and waveform generation.

## Feedback in amplifiers
Feedback returns a fraction of the output to the input.

- Positive feedback adds to the input and leads to oscillation or regeneration; negative feedback subtracts and stabilises the amplifier.
- Negative feedback effects: reduced gain (A_f = A/(1 + Aβ)), increased bandwidth, reduced distortion, increased input impedance for series mixing, decreased input impedance for shunt mixing, decreased output impedance for voltage sampling, increased output impedance for current sampling.
- Gain-bandwidth product is approximately constant for a voltage amplifier.
- The loop gain Aβ determines stability; Barkhausen criterion for oscillation is |Aβ| = 1 and the phase shift is 0°/360°.

**Past KTU question:** Differentiate between positive and negative feedbacks; analyse the effect of negative feedback on the gain of the amplifier; what are the two feedback arrangements used in electronic circuits?

**Exam tip:** Negative feedback trades gain for linearity and bandwidth - a favourite conceptual question.

## Feedback topologies
The four topologies are voltage-series, voltage-shunt, current-series, and current-shunt.

- Voltage-series (series-shunt): samples output voltage, mixes input voltage; raises R_in, lowers R_out.
- Voltage-shunt (shunt-shunt): samples output voltage, mixes input current; lowers both R_in and R_out.
- Current-series: samples output current, mixes input voltage; raises both impedances.
- Current-shunt: samples output current, mixes input current; lowers R_in, raises R_out.
- For each, derive A_f = A/(1 + Aβ), R_inf = R_in(1 + Aβ), R_of = R_out/(1 + Aβ) (with the appropriate topology form).

**Past KTU question:** Draw a negative voltage shunt feedback topology and derive gain, input impedance and output impedance; draw a negative voltage series feedback topology and derive its output impedance.

**Exam tip:** Identify the sampling (voltage = shunt at output; current = series at output) and mixing (series = voltage; shunt = current) to name the topology.

## Oscillators
An oscillator produces a sustained AC output without an external input, using positive feedback.

- LC oscillators: tuned circuit sets frequency f = 1/(2π√(LC)); the Hartley oscillator uses a tapped inductor, the Colpitts uses a tapped capacitor divider.
- Colpitts: frequency f = 1/(2π√(L C_eq)) with C_eq = C1C2/(C1 + C2); feedback fraction β = C1/C2.
- Wien bridge: f = 1/(2πRC); the lead-lag network gives zero phase shift at that frequency; gain must be 3 (or slightly more with an amplitude-limiting element).
- Crystal oscillator: the piezo-electric quartz crystal has an extremely high Q and stable frequency; its electrical equivalent is a series RLC branch in parallel with C0.
- Phase-shift oscillator: three RC sections give 180°, with an inverting amplifier.

**Past KTU question:** Draw the circuit of a Wien bridge oscillator and derive the frequency of oscillation; with a neat schematic explain the working of Colpitts oscillator and derive its frequency; explain the basic principle of LC oscillators; draw the electrical equivalent circuit of a crystal.

**Exam tip:** For the Wien bridge, the lead-lag network attenuation is exactly 1/3 at resonance, so the amplifier gain must be at least 3.

## IC 555 timer
The 555 contains two comparators (thresholds at 2/3 V_CC and 1/3 V_CC), a flip-flop, a discharge transistor, and an output buffer.

- Astable mode: free-running oscillator; T_high = 0.693(R_A + R_B)C, T_low = 0.693 R_B C, f = 1.44/((R_A + 2R_B)C), duty cycle = (R_A + R_B)/(R_A + 2R_B).
- Monostable mode: one-shot pulse; T = 1.1 RC.
- The control-voltage pin can modulate the thresholds, enabling PWM and VCO functions.
- Duty cycle below 50% needs a diode across R_B.

**Past KTU question:** Examine the working of an astable multivibrator using IC 555 with the help of an internal functional diagram; with a neat circuit diagram and relevant waveforms explain the working of a monostable multivibrator using IC 555.

**Exam tip:** The capacitor charges through R_A + R_B but discharges through R_B only - that asymmetry sets the duty cycle.

## PLL and voltage regulators
- PLL 565: phase detector, low-pass filter, VCO; it locks the VCO frequency to an input frequency and is used for FM demodulation and frequency synthesis. The lock range and capture range are set by external components.
- IC 723: general-purpose adjustable regulator with a reference amplifier, error amplifier, and pass transistor; it can be configured for positive or negative output and with current limiting.
- 78XX series: fixed positive regulators (7805 = 5 V); the dropout voltage limits the minimum input, and a heatsink keeps the junction temperature within limits.

**Past KTU question:** Draw the block schematic of PLL IC 565 and describe the function of each block; draw the internal schematic of IC 723 and explain its working; illustrate the circuit of a 78XX IC-based voltage regulator.

**Exam tip:** Without a capacitor on the bypass pin the ripple rejection of a 78XX regulator drops - a common practical mistake.

## Quick self-check
1. Write the Barkhausen criterion. - |Aβ| = 1 with a total phase shift of 0°/360°.
2. What is the frequency of a Wien bridge oscillator? - f = 1/(2πRC).
3. What duty cycle can the 555 astable give with R_A = 0? - Slightly under 50%, since T_high = 0.693 R_B C and T_low = 0.693 R_B C.
