# Linear Integrated Circuits And Digital Electronics(Mc) (EC212) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module introduces the operational amplifier as an ideal building block, then examines the non-ideal properties that matter in practice. It covers the classic inverting and non-inverting configurations, frequency response, offset and CMRR, and the isolation amplifier. These basics make the application circuits of the next module easy to understand.

## Ideal op-amp characteristics
Definition: A high-gain differential voltage amplifier with very high input impedance and low output impedance.
- Infinite open-loop gain, infinite input impedance, zero output impedance, infinite bandwidth, zero offset.
- Ideal analysis assumes a virtual short (V+ = V-) whenever negative feedback is present.
- The "golden rules": no current flows into the inputs, and the output drives so that the inputs match.
**Past KTU question:** List out the characteristics of an ideal op-amp.

## Inverting and non-inverting amplifiers
Definition: The two basic closed-loop configurations.
- Inverting: Vout = -(Rf/Rin) Vin; input resistance is Rin; the input node is a virtual ground.
- Non-inverting: Vout = (1 + Rf/R1) Vin; very high input resistance; gain is at least 1.
- Both have low output resistance thanks to negative feedback.
- A voltage follower is the non-inverting case with R1 = infinity and Rf = 0.
**Past KTU question:** Explain inverting and non-inverting amplifier in terms of gain, circuit and waveform.

## Frequency response
Definition: How the open-loop gain falls with frequency.
- The open-loop gain has a dominant pole and rolls off at -20 dB/decade, with a unity-gain bandwidth equal to the gain-bandwidth product (GBW).
- Closed-loop bandwidth is approximately GBW divided by the closed-loop gain.
- Slew rate limits large-signal response: max dVout/dt = 2 pi f Vp, so full-power bandwidth = SR/(2 pi Vp).
- Compensation ensures stability with feedback; phase margin should exceed 45 degrees.
**Past KTU question:** Give a brief description about the frequency response of op amp.

## Practical imperfections
Definition: The deviations of a real op-amp from the ideal model.
- Input offset voltage (a few mV) appears as an output error multiplied by closed-loop gain; trim or use auto-zero parts.
- Input bias and offset currents cause errors through source resistances.
- CMRR = 20 log(Ad/Ac); high CMRR rejects common-mode noise, which is crucial for instrumentation.
- PSRR rejects supply variations; slew rate and settling time matter for fast signals.
**Past KTU question:** Define the following terms and explain their significance in practical circuits: input offset voltage, CMRR.

## Isolation amplifier
Definition: An amplifier that passes a signal while providing galvanic isolation between input and output.
- Isolation barriers: transformer (AC signals, carrier modulation), optical (LED-photodiode) and capacitive.
- It protects patients and low-voltage circuits from high common-mode voltages and breaks ground loops.
- Key specs: isolation voltage (kilovolts), gain accuracy, CMRR and bandwidth.
- Applications: medical instrumentation (ECG front ends), industrial measurement and power electronics.
**Past KTU question:** What is an isolation amplifier? Explain its applications; what is the operating principle of an isolation amplifier?

## Quick self-check
1. What is the gain of an inverting amplifier with Rin = 1 kOhm and Rf = 10 kOhm?
   Answer: -10.
2. Why is CMRR important in an instrumentation amplifier?
   Answer: It quantifies rejection of interference picked up on both inputs, such as 50 Hz hum.
3. What limits an op-amp's full-power bandwidth?
   Answer: Its slew rate, SR = 2 pi f Vp.
