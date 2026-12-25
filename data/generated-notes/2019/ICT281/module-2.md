# Introduction To Sensors And Transducers (ICT281) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

This module covers the most common passive sensing families: resistive and capacitive transducers. For each device we look at the physical principle, the governing equation, typical applications and the limitations that decide when it is the right choice.

## Potentiometers and resistive displacement sensors

A potentiometer is a resistive track with a sliding wiper; the output voltage is a fraction of the excitation:

V_out = V_s · (x / L)

Key points:
- Measures linear or rotary displacement; simple, cheap and passive.
- Loading error appears if the meter draws current from the wiper; use a high-impedance buffer.
- Wear, friction, finite resolution (wire-wound) and noise limit accuracy.
- Used in volume controls, joysticks and low-cost position feedback.

**Exam tip:** Sketch the circuit and show that V_out/V_s = R_2/(R_1+R_2) = x/L.

## Strain gauges

A strain gauge is a thin metallic or semiconductor foil bonded to a surface. Strain changes its resistance:

ΔR/R = GF · ε,  GF ≈ 2 for metal foil, up to ~100+ for semiconductors

where ε = ΔL/L is strain and GF is the gauge factor.

Key points:
- Usually wired in a Wheatstone bridge (quarter, half or full bridge) to convert small ΔR into a voltage.
- Temperature compensation is done with a dummy gauge or a full bridge.
- Semiconductor gauges are more sensitive but more temperature-dependent and less linear.
- Applications: load cells, pressure diaphragms, torque meters, structural health monitoring.

**Exam tip:** For a full bridge with all four arms active, bridge output is proportional to strain with four times the sensitivity of a quarter bridge.

## RTDs and thermistors

Resistance temperature detectors use the predictable resistance rise of metals:

R_T = R_0(1 + αT)  (platinum RTD, α ≈ 0.00385/°C)

Thermistors use ceramic oxides with an exponential response:

R_T = R_0 · exp[B(1/T - 1/T_0)]

Key points:
- **RTD:** linear, stable, wide range (-200 to +650 °C for Pt100), slower response, higher cost.
- **Thermistor (NTC):** high sensitivity, fast, but strongly nonlinear and limited temperature range; PTC types are also used as switches.
- Both need excitation current kept low to avoid self-heating.
- Signal conditioning uses a bridge or current source plus linearization.

**Exam tip:** Compare RTD and thermistor on sensitivity, linearity, range and cost - a very common short-answer question.

## Capacitive sensors

For a parallel-plate capacitor, C = εA/d. A sensor can vary the area A, the gap d or the permittivity ε.

Key points:
- Displacement, proximity, thickness, level, pressure and humidity can all be sensed capacitively.
- Very small capacitance changes (pF to fF) demand careful shielding, guarding and AC bridge/charge-amplifier circuits.
- Advantages: high resolution, low force (non-contact), low power; drawbacks: stray capacitance and humidity sensitivity.
- MEMS accelerometers and touch screens use capacitive sensing.

**Exam tip:** Write C = εA/d and state which variable changes for a gap-based displacement sensor (d).

## Quick self-check

1. What is the gauge factor? - Fractional resistance change per unit strain, GF = (ΔR/R)/ε.
2. Why is a Wheatstone bridge used with strain gauges? - It converts a tiny resistance change into a measurable voltage and cancels common-mode effects.
3. Which is more linear, an RTD or an NTC thermistor? - The RTD.
