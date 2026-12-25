# Electronic Circuits (ECT281) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Diodes are the simplest non-linear electronic device and the basis of rectification and regulation. This module covers PN junction behaviour and its main circuit applications.

## PN junction diode
A PN junction conducts when forward biased (p positive) and blocks when reverse biased.

- V-I characteristic: exponential in forward bias, a small saturation current in reverse, and breakdown at a large reverse voltage.
- Silicon forward drop ≈ 0.7 V; germanium ≈ 0.3 V.
- Ideal approximation: a switch - short when forward, open when reverse.

Shockley equation: I = I_s (e^(V/(nV_T)) - 1), with V_T ≈ 26 mV at room temperature.

## Rectifiers
Rectifiers convert AC to DC.

- **Half-wave:** one diode; output is the positive half-cycles. Ripple factor 1.21, efficiency ≈ 40.6%.
- **Full-wave centre-tap:** two diodes. Ripple factor 0.48, efficiency ≈ 81.2%.
- **Bridge:** four diodes; same performance as full-wave with no centre tap.

Formulas: V_dc = 2V_m/π for full-wave; V_rms = V_m/√2; ripple factor r = √((V_rms/V_dc)² - 1).

**Exam tip:** Derive efficiency η = P_dc/P_ac and compare the three rectifiers in a table.

## Filters and regulators
- **Capacitor filter:** charges at peaks and discharges through the load; ripple ≈ V_m/(2fRC) for full-wave. Larger C or R reduces ripple.
- **Zener regulator:** the Zener operates in reverse breakdown, holding V_Z roughly constant; the series resistor drops the excess.
  Design: R_S = (V_in - V_Z)/(I_Z + I_L).
- **IC regulators** (e.g. 78xx) are the modern alternative.

## Clipping and clamping
- **Clipper:** limits a waveform at a level (series or shunt diode with bias).
- **Clamper:** shifts the DC level using a diode and capacitor; restores a peak to a reference.

Example: an ideal clipper with a 3 V battery passes the positive part only above 3 V, flattening the rest.

## Special diodes
LED (light emission, ≈ 2 V drop), photodiode (light to current), varactor (voltage-controlled capacitance), tunnel diode (negative resistance), and Schottky diode (fast, low drop).

## Quick self-check
1. What is the ripple factor of a bridge rectifier? - 0.48.
2. Why does a Zener diode regulate voltage? - It maintains an almost constant reverse-breakdown voltage.
3. What is the main advantage of a bridge over a centre-tap rectifier? - It needs no centre-tapped transformer.
