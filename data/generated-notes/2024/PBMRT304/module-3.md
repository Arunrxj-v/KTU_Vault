# Analog Electronics (PBMRT304) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the operational amplifier - its internal block diagram, ideal and practical parameters, linear and non-linear applications - and active filters built with op-amps.

## Op-amp block diagram and parameters
An op-amp is a high-gain direct-coupled amplifier with a differential input and single-ended output.
- Blocks: input differential amplifier, intermediate gain stage(s) with level shifting, and output stage (usually a push-pull emitter follower).
- Ideal parameters: infinite open-loop gain, infinite input impedance, zero output impedance, infinite bandwidth, zero offset and infinite CMRR.
- Practical op-amp (e.g. 741): large but finite gain (about 2×10^5), input resistance of the order of mega-ohms, finite output resistance (tens of ohms), limited bandwidth, finite slew rate and input offset.
- Frequency response: the gain rolls off at high frequency; the gain-bandwidth product is roughly constant. The voltage transfer curve shows output limiting at the supply rails.
- Slew rate limits how fast the output can change (V/μs), which caps large-signal frequency.

## Linear op-amp applications
- Inverting amplifier: **Av = −Rf/Rin**, input at the virtual ground.
- Non-inverting amplifier: **Av = 1 + Rf/Rin**, input directly at the non-inverting terminal.
- Voltage follower: unity gain, high input and low output impedance - a buffer.
- Integrator: capacitor in the feedback path; output is the integral of the input (square wave → triangle).
- Differentiator: capacitor at the input; output is proportional to dV/dt (triangle → square).
- V-to-I converter: output current proportional to input voltage. I-to-V converter: transimpedance - used with sensors and DACs.
- Instrumentation amplifier: three op-amps with a differential stage and a difference amplifier; high CMRR, high input impedance; gain set by one resistor.

## Non-linear op-amp applications
- Comparator: compares two voltages and saturates at one rail.
- Schmitt trigger: positive feedback gives hysteresis, so noise does not retrigger the output.
- Sample-and-hold: tracks the input and holds it on command, used before ADCs.

## Active filters
Passive filters use R, L and C; active filters use op-amps with RC networks.
- Advantages of active filters: no inductors, gain possible, small at low frequencies; limits: need power supply, bandwidth limited by the op-amp.
- First-order low-pass: **f0 = 1/(2πRC)**, gain −3 dB at f0, rolls off at −20 dB/decade.
- First-order high-pass: same f0, attenuates low frequencies at +20 dB/decade.
- Band-pass: cascades a high-pass and a low-pass (or uses one stage with a defined centre frequency). Band-stop/notch: rejects a narrow band - twin-T network is typical.
- Second-order responses are described by quality factor Q and damping ratio.

## Quick self-check
1. Gain of an inverting amplifier with Rf = 100 kΩ, Rin = 10 kΩ? - −10.
2. Why does an instrumentation amplifier have high CMRR? - Its first stage is symmetric and the difference amplifier rejects common-mode signals.
3. Cut-off frequency of an RC low-pass with R = 10 kΩ, C = 10 nF? - f0 = 1/(2π×10^4×10^−8) ≈ 1.6 kHz.
