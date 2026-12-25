# ANALOG ELECTRONICS (PBEET304) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Module 3 introduces the operational amplifier, its differential input stage and key specifications, then applies it to linear circuits - amplifiers, summers, instrumentation amplifiers, differentiators and integrators. It closes with comparator circuits, including zero-crossing detectors, level detectors and the Schmitt trigger.

## Introduction to operational amplifiers
- An op-amp is a high-gain differential amplifier IC with inverting (−) and non-inverting (+) inputs and one output.
- Ideal properties: infinite open-loop gain, infinite input impedance, zero output impedance, infinite CMRR and bandwidth.
- Practical devices (e.g. 741-type) have A ≈ 10^5, Ri ≈ 1 MΩ and Ro of a few tens of ohms.
- Linear operation requires negative feedback.

## Differential amplifiers
- The emitter-coupled pair amplifies (v1 − v2) and rejects the common-mode component.
- Differential gain Ad and common-mode gain Ac describe the stage.
- CMRR = |Ad/Ac|, often expressed as 20 log(Ad/Ac) in dB.

## Op-amp specifications - gain, CMRR and slew rate
- Open-loop gain A = vo/(v+ − v−); ideally infinite.
- CMRR should be as large as possible (80-100 dB for good devices).
- Slew rate SR = (dvo/dt)max in V/µs; for a sine output Vm sin(2πft), distortion-free operation needs 2πfVm ≤ SR, i.e. fmax = SR/(2πVm).

**Exam tip:** Slew rate limits large-signal, high-frequency operation; it is distinct from the small-signal bandwidth.

## Inverting amplifier
- Av = −Rf/Rin, input impedance ≈ Rin, and the inverting input is a virtual ground.
- The gain can be less than, equal to, or greater than one.

## Non-inverting amplifier
- Av = 1 + Rf/R1, very high input impedance, no phase inversion.
- With Rf = 0 and R1 removed it becomes a voltage follower (Av = 1).

## Summing and difference amplifiers
- Inverting summer: vo = −Rf(V1/R1 + V2/R2 + V3/R3).
- Difference amplifier: vo = (R2/R1)(v2 − v1) when R2/R1 = R4/R3.
- Mismatched resistors degrade the CMRR.

## Instrumentation amplifiers
- Three op-amps: two input buffers (high Zi) plus a difference stage.
- Gain Av = (1 + 2R/RG)(R3/R2), set by a single resistor RG.
- High CMRR and high input impedance - used with bridges and transducers.

## Differentiator and integrator circuits
- Differentiator: vo = −RC·dvi/dt (capacitor at input, resistor in feedback).
- Integrator: vo = −(1/RC)∫vi dt (resistor at input, capacitor in feedback).
- Practical fixes: a small input resistor and feedback capacitor for the differentiator; a resistor across the integrator capacitor to limit DC drift.

## Comparators - zero crossing and voltage level detectors
- A comparator is an op-amp used without feedback, so the output saturates at ±Vsat.
- Zero-crossing detector: the output switches whenever vi passes 0 V, producing a square wave.
- Voltage level detector: compares vi with a reference Vref and switches at that level.

## Schmitt trigger
- A regenerative comparator with positive feedback, giving hysteresis.
- Trip points: VUT = +Vsat·R1/(R1 + R2) and VLT = −Vsat·R1/(R1 + R2).
- Hysteresis rejects noise and converts slow or noisy signals into clean pulses.

## Quick self-check
1. Why is the inverting input a virtual ground? - Negative feedback forces v− ≈ v+, and v+ is at 0 V.
2. What is the slew-rate limit? - The maximum output slope SR; for a sine it sets fmax = SR/(2πVm).
3. Define CMRR. - CMRR = |Ad/Ac|, the ratio of differential to common-mode gain.
