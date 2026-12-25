# ELECTRONIC DEVICES & CIRCUITS (CS207) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the operational amplifier: the differential amplifier, op-amp characteristics, ideal versus practical behaviour (IC 741), and applications including arithmetic circuits, integrator/differentiator, Wien bridge oscillator, active filters, and the 555 timer with its astable and monostable modes.

## Differential Amplifier
The input stage of an op-amp is a differential amplifier - usually a long-tailed pair - that amplifies the difference between two inputs while rejecting the common voltage. It has differential-mode gain Ad and common-mode gain Ac; the common-mode rejection ratio CMRR = |Ad/Ac| (often in dB). A good current-source tail raises CMRR. Output may be single-ended or double-ended.

## Op-Amp Characteristics
Key parameters: open-loop gain (very large, ~10⁵-10⁶), input impedance (high), output impedance (low), bandwidth and gain-bandwidth product, slew rate (maximum output change rate, V/μs), CMRR, input offset voltage and current. Slew rate limits large-signal high-frequency behaviour: a sine wave of amplitude Vm requires f ≤ SR/(2πVm).

## Ideal versus Practical Op-Amp (IC 741)
Ideal: infinite open-loop gain, infinite input impedance, zero output impedance, infinite bandwidth, zero offset, infinite CMRR, and no slew limit. The practical 741 has gain ≈2×10⁵, input impedance ≈2 MΩ, output impedance tens of ohms, bandwidth of about 1 MHz, offset voltage a few mV, slew rate ≈0.5 V/μs, and limited CMRR. Negative feedback makes circuits behave close to ideal predictions.

## Scale Changer and Sign Changer
A scale changer multiplies the input by a constant: inverting configuration Vout = −(Rf/Rin)·Vin. A sign changer inverts the sign with Rf = Rin, giving Vout = −Vin. The non-inverting version gives Vout = (1 + Rf/R1)·Vin with gain ≥ 1.

## Adder and Subtractor
The inverting summing amplifier adds weighted inputs: Vout = −Rf·(V1/R1 + V2/R2 + ...). A subtractor (difference amplifier) computes Vout = (Rf/Rin)·(V2 − V1) when the resistor ratios are matched; in the simple case Vout = V2 − V1. These circuits implement analogue arithmetic and are cornerstones of signal conditioning.

## Integrator and Differentiator
With a capacitor in the feedback path, the integrator gives Vout = −(1/RC)·∫Vin dt, producing ramps from steps and triangles from squares; a resistor in series with the capacitor limits drift and DC gain. Swapping capacitor and resistor gives the differentiator: Vout = −RC·dVin/dt, which responds to edges and is prone to high-frequency noise, so a small input resistor and feedback capacitor are added.

## Wien Bridge Oscillator
The Wien bridge oscillator uses a non-inverting amplifier with a Wien network in feedback: a series RC and a parallel RC tuned to f = 1/(2πRC). At resonance the network has gain 1/3, so the amplifier must have gain 3 (1 + Rf/R1 = 3). Amplitude stabilisation (non-linear elements or AGC) is needed for a low-distortion sine wave.

## Active Low-Pass and High-Pass Filters
First-order active filters place RC networks around an op-amp. A low-pass filter passes frequencies below fc = 1/(2πRC) and attenuates above it at −20 dB/decade; a high-pass filter does the reverse. Op-amp buffering removes loading effects, and Sallen-Key topologies give second-order responses with steeper roll-off and adjustable Q.

## Timer IC 555
The 555 timer has two comparators (thresholds 2/3 VCC and 1/3 VCC), an SR flip-flop, a discharge transistor and a resistor divider. It can be wired as an astable multivibrator (free-running oscillator) or a monostable one-shot, with an external RC network setting timing; uses include pulse generation, timing, PWM and oscillators.

## Astable and Monostable Multivibrators Using 555
Astable: output oscillates continuously with T = 0.693(R1 + 2R2)C, duty cycle = (R1 + R2)/(R1 + 2R2); useful for clocks and blinkers. Monostable: a trigger pulse produces one output pulse of width T = 1.1RC, then returns to the stable state; useful for debouncing and timed outputs.

## Quick self-check
1. What is slew rate and why does it matter? The maximum rate of change of the output (V/μs); exceeding it distorts fast, large signals.
2. What resistor condition inverts the sign of an input? Rf = Rin in the inverting configuration gives exactly −1 gain.
3. Give the 555 astable period formula. T = 0.693(R1 + 2R2)C.
