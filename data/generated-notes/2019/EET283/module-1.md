# Introduction To Power Engineering (EET283) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Power engineering is about producing, moving and using electrical energy safely and economically. This module builds the electrical fundamentals - sinusoidal quantities, AC power, three-phase systems and power factor - that every later module relies on.

## AC fundamentals and phasors
An alternating quantity varies sinusoidally with time: v(t) = Vm sin(ωt + θ), where Vm is the peak value, ω = 2πf the angular frequency and θ the phase angle.
- The RMS (effective) value of a sinusoid is Vm/√2; it produces the same heating as an equivalent DC value.
- A phasor represents a sinusoid as a complex number V = V∠θ, so circuit laws become algebra.
- Impedance Z = R + jX combines resistance and reactance (XL = ωL, XC = −1/ωC).

**Exam tip:** Use RMS values and phasors for steady-state AC analysis; convert back to the time domain only when a waveform is asked for.

## Power in AC circuits
For voltage and current separated by phase angle φ:
- Instantaneous power p(t) = v(t)·i(t) pulsates at twice the supply frequency.
- Active power P = VI cos φ (watts) is the net useful energy transfer.
- Reactive power Q = VI sin φ (vars) oscillates between source and reactive elements.
- Apparent power S = VI (VA), with S² = P² + Q² - the power triangle.

Reactive power does no net work, but it is needed to maintain magnetic fields in motors and transformers.

## Three-phase systems
Three-phase supply uses three equal sinusoids displaced by 120°.
- Balanced star: line voltage VL = √3 Vph, and line current equals phase current.
- Balanced delta: line voltage equals phase voltage, and line current IL = √3 Iph.
- Balanced power: P = √3 VL IL cos φ, Q = √3 VL IL sin φ.
- Three-phase machines produce a rotating magnetic field and nearly constant instantaneous power - the reason generation and industry use it.

A tiny example: a 400 V, 50 Hz motor drawing 20 A at 0.8 power factor takes P = √3 × 400 × 20 × 0.8 ≈ 11.1 kW.

## Power factor
Power factor is cos φ, the ratio of active to apparent power.
- Lagging pf (inductive load) is typical of motors; leading pf means a capacitive load.
- Low pf means a larger current for the same power, so higher I²R line losses, larger voltage drop and bigger equipment ratings.
- Correction: shunt capacitors (or synchronous condensers) supply the reactive power locally.

Example: a 10 kW load at pf 0.5 draws 20 kVA; at pf 0.9 it draws 11.1 kVA - almost half the current.

**Exam tip:** The capacitor rating for power-factor correction from φ1 to φ2 is Qc = P(tan φ1 − tan φ2).

## Quick self-check
1. Relate peak and RMS for a sinusoid. - Vrms = Vm/√2.
2. Line-to-line voltage in a balanced star-connected supply? - √3 times the phase voltage.
3. Why improve power factor? - Lower current means lower losses, less voltage drop and smaller equipment for the same active power.
