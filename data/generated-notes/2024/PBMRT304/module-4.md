# Analog Electronics (PBMRT304) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module applies op-amps to oscillators, waveform generators and multivibrators, then turns to data conversion - digital-to-analog and analog-to-digital converters and their specifications.

## Op-amp oscillators
- RC phase-shift oscillator: an inverting amplifier plus three RC sections; oscillation at f = 1/(2πRC√6) when the amplifier gain is at least 29.
- Wien bridge oscillator: a lead-lag network with R-C series and R-C parallel arms; **f = 1/(2πRC)** and the amplifier gain must be 3. A non-linear element (lamp, diode limiter) stabilises the amplitude.

## Waveform generators and multivibrators
- Triangular wave: an astable comparator drives an integrator; the integrator output is triangular.
- Sawtooth wave: an integrator with a slow charge and a fast reset, or a comparator with an RC discharge.
- Astable multivibrator: free-running square wave; period set by the RC feedback of the comparator.
- Monostable multivibrator: one trigger produces one pulse of width 1.1 RC (with the 555) or the equivalent op-amp RC timing.

## DACs
A DAC converts a digital word into a proportional analog voltage.
- Specifications: resolution (bits or LSB), accuracy, linearity, settling time, monotonicity, temperature coefficient.
- Weighted-resistor DAC: an op-amp summer with binary-weighted input resistors; Vout = −Vref (b0/2^n + b1/2^(n−1) + …), simple, but the resistor spread is large for many bits.
- R-2R ladder DAC: only two resistor values; the output is Vref × (binary fraction); better accuracy at higher resolution.
- Settling time matters when the DAC drives a fast loop or a display; glitches occur when bits switch at slightly different instants.

**Exam tip:** For an R-2R ladder, resolve the network from the LSB end as series/parallel combinations to find the output - a standard numerical question.

## ADCs
- Specifications: resolution, conversion time, sampling rate, accuracy, quantisation error (LSB/2).
- Flash ADC: one comparator per level with a resistor ladder; fastest, but comparator count grows as 2^n − 1, so it is used for low resolution.
- Successive approximation ADC: a DAC, a comparator and a register that tests bits from MSB to LSB; n conversions per sample; good speed for medium resolution - the common choice.
- A SAR conversion takes n comparison steps: set a bit, convert with the DAC, compare, keep or clear the bit, then move to the next lower bit.

## Quick self-check
1. Wien-bridge oscillation frequency with R = 10 kΩ, C = 10 nF? - f = 1/(2π×10^4×10^−8) ≈ 1.6 kHz.
2. Number of comparators in a 4-bit flash ADC? - 2^4 − 1 = 15.
3. Which DAC uses only two resistor values? - The R-2R ladder.
