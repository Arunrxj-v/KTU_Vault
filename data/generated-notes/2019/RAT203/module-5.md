# Electronic Devices And Circuits (RAT203) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers operational amplifiers and the waveform generators built from them. The ideal op-amp model, with its virtual short and infinite gain, makes the analysis of linear and non-linear circuits straightforward.

## Ideal op-amp and basic configurations
An op-amp is a high-gain differential amplifier with an inverting (-) and non-inverting (+) input.

- Ideal properties: infinite open-loop gain, infinite input impedance, zero output impedance, infinite bandwidth, and infinite common-mode rejection.
- Practical op-amps: A_OL ≈ 10⁵-10⁶, R_in in MΩ to TΩ, R_out in tens of ohms, finite slew rate, and input offset voltage.
- Virtual short: with negative feedback, V+ ≈ V- and the input current is negligible.
- Inverting amplifier: V_o = -(R_f/R_in) V_in; non-inverting: V_o = (1 + R_f/R1) V_in; voltage follower: V_o = V_in.

**Past KTU question:** List the properties of ideal op-amps; calculate the output voltage of an inverting amplifier with an input of 10 V, R = 10 kΩ, R_f = 10 kΩ, assuming an ideal op-amp.

**Exam tip:** The inverting amplifier has R_in = R_in(actual) and the non-inverting one has very high input impedance - a key difference.

## Summing, adder-subtractor and integrator circuits
- Inverting summing amplifier: V_o = -R_f (V1/R1 + V2/R2 + V3/R3); with equal resistors, V_o = -(V1 + V2 + V3).
- Adder-subtractor with one op-amp: V_o = (1 + R_f/R1)(R3/(R2 + R3)) V2 - (R_f/R1) V1; with matched resistors it becomes V2 - V1.
- Integrator: replace R_f by a capacitor: V_o = -(1/RC) ∫ V_in dt; a square wave input gives a triangular output.
- Differentiator: capacitor at the input: V_o = -RC dV_in/dt.
- The integrator's output is limited by op-amp saturation and by the finite gain-bandwidth product.

**Past KTU question:** Draw an adder-subtractor circuit using a single op-amp and derive the output expression; with the help of a diagram explain a three-input inverting summing amplifier; illustrate an integrator circuit using an op-amp.

**Exam tip:** For an integrator, the RC time constant sets the slope; a 1 V input with RC = 1 ms gives a 1 V/ms ramp.

## Triangular and square-wave generation
- A comparator (Schmitt trigger) with positive feedback produces a square wave, and an integrator converts it to a triangle.
- The triangular-wave generator uses a Schmitt trigger followed by an integrator in a loop; the frequency is f = R1/(4 R R2 C) for the classic configuration, and it can be tuned with R or C.
- Slew rate affects the maximum frequency: the output slope cannot exceed the op-amp's slew rate SR = dV_o/dt(max), so f_max ≈ SR/(4 V_peak) for a triangle and SR/(2π V_peak) for a sine.
- Sine conversion can be done by shaping a triangle or by a Wien bridge oscillator.

**Past KTU question:** Draw and explain the operation of a triangular waveform generator using op-amp and derive the expression for frequency; explain the effect of slew rate on waveform generation.

**Exam tip:** If the triangle's required slope exceeds the slew rate, the output becomes a distorted ramp with flattened peaks.

## Precision rectifiers and comparators
- A diode inside the feedback loop compensates the diode drop, giving a precision rectifier that works with millivolt signals.
- A comparator compares two voltages and saturates at one rail or the other; hysteresis (Schmitt trigger) prevents chatter from noise.
- Zero-crossing detectors, window comparators, and level detectors are common applications.

**Exam tip:** An op-amp comparator is intentionally used without negative feedback - the virtual-short rule does not apply.

## Voltage regulators with op-amps and ICs
- The 78XX series is a fixed regulator with internal reference, error amplifier, and pass transistor; input and output capacitors improve stability.
- The op-amp can be combined with a pass transistor and a reference to make a high-performance series regulator; the load voltage is fed back to the inverting input.
- Protection features: current limiting, thermal shutdown, and safe operating area limiting.

**Past KTU question:** Illustrate the circuit of a 78XX IC-based voltage regulator.

**Exam tip:** The regulator needs V_in - V_out above its dropout voltage (about 2 V) and adequate heatsinking.

## Quick self-check
1. What is the gain of an ideal inverting amplifier? - -R_f/R_in.
2. What input waveform produces a triangle at an integrator output? - A square wave.
3. How does slew rate limit waveform generation? - The output slope cannot exceed SR, distorting fast waveforms.
