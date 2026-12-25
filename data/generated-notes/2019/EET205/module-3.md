# ANALOG ELECTRONICS (EET205) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces the operational amplifier: its ideal properties, differential amplifier input stage and key specifications. It then applies the op-amp to linear circuits (amplifiers, summers, instrumentation amplifiers, differentiators and integrators) and to nonlinear circuits (comparators and Schmitt triggers).

## Operational Amplifier Overview
The op-amp is a high-gain differential amplifier with a non-inverting input (+) and an inverting input (-).
- Ideal properties: infinite open-loop gain, infinite input impedance, zero output impedance and infinite bandwidth.
- With negative feedback the inputs are at the same potential (virtual short) and no current flows into them.
The two "golden rules" of an ideal op-amp with negative feedback are therefore: zero current into either input, and zero voltage difference between the inputs. They make hand analysis of most circuits straightforward.
- Real devices have finite gain, finite input impedance, non-zero output impedance and finite bandwidth.

## Differential Amplifiers and Specifications
The input stage is a differential pair that amplifies \(V_+-V_-\) while rejecting common-mode signals.
- Differential gain \(A_d\), common-mode gain \(A_{cm}\).
- CMRR \(=A_d/A_{cm}\), often expressed in dB as \(20\log(A_d/A_{cm})\).
- Slew rate \(=dV_o/dt|_{max}\), in V/µs, limits how fast the output can change.
**Exam tip:** Large CMRR means good rejection of noise common to both inputs.

## Op-Amp Circuits
- Inverting amplifier: \(A_v=-R_f/R_{in}\), input impedance \(R_{in}\).
- Non-inverting amplifier: \(A_v=1+R_f/R_1\), very high input impedance.
- Summing amplifier: \(V_o=-\left(\frac{R_f}{R_1}V_1+\frac{R_f}{R_2}V_2\right)\).
- Difference amplifier: \(V_o=\frac{R_f}{R_1}(V_2-V_1)\) when the resistor ratios are matched.
- Instrumentation amplifier: three op-amps, high input impedance, high CMRR, gain set by one resistor - used for sensor signals.
- Differentiator: \(V_o=-RC\frac{dV_i}{dt}\); integrator: \(V_o=-\frac{1}{RC}\int V_i\,dt\). Practical versions add a series resistor or a feedback resistor to limit noise and drift.

## Comparators
A comparator uses the op-amp without feedback and drives the output to one rail or the other.
- Zero-crossing detector: output switches when the input crosses 0 V.
- Level detector: output switches when the input crosses a reference voltage.
- Schmitt trigger: positive feedback creates hysteresis with upper and lower thresholds. For an inverting Schmitt trigger with reference \(V_{ref}\): \(V_{UT}=V_{ref}+\frac{R_1}{R_1+R_2}(V_{sat}-V_{ref})\) and \(V_{LT}=V_{ref}-\frac{R_1}{R_1+R_2}(V_{ref}+V_{sat})\). The hysteresis prevents chatter with noisy inputs.

## Quick self-check
1. What is the gain of a non-inverting amplifier?
   *\(1+R_f/R_1\).*
2. What does slew rate limit?
   *The maximum rate of change of the output voltage at high frequency or large amplitude.*
3. What is the purpose of hysteresis in a Schmitt trigger?
   *It prevents repeated switching from noise near the threshold.*
