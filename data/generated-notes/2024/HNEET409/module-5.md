# Analysis Of Power Converters (HNEET409) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
AC-AC conversion controls the magnitude and frequency of an AC supply. This module covers phase-controlled regulators, cycloconverters and matrix converters, and closes with power quality and thermal design.

## AC Voltage Controllers
Back-to-back thyristors vary the RMS voltage applied to a load.
- For a resistive load, V_rms = V sqrt(1 - alpha/pi + sin 2 alpha / (2 pi)) with alpha measured from the zero crossing.
- Inductive loads extend conduction beyond the firing angle, with extinction set by the load impedance angle.
- Applications include lamp dimming, heater control and motor soft starting.
- Harmonic injection is significant at partial conduction, so filters are often required.

## Cycloconverters and Matrix Converters
These convert frequency directly without a DC link.
- A cycloconverter synthesises a low-frequency wave from segments of the input; output frequency is limited to about half the input for good quality.
- The matrix converter connects inputs to outputs through bidirectional switches with no energy storage, giving sinusoidal input current and bidirectional power flow.
- Commutation needs overlap or current-direction sensing.
- Modulation follows a duty-ratio matrix satisfying input and output constraints.

## Harmonics and Power Quality
Nonlinear loads inject harmonics that distort the supply.
- Standard indices are total harmonic distortion, power factor, crest factor and flicker.
- Passive LC filters, active power filters and power-factor correction stages mitigate distortion.
- Standards such as IEEE 519 and IEC 61000 limit harmonic levels.
- Resonance between filters and supply impedance can amplify particular harmonic orders.

## Efficiency and Thermal Design
Losses determine rating and reliability.
- Efficiency is P_o / P_in = P_o / (P_o + P_loss).
- Losses split into conduction, switching, gate-drive and magnetic components.
- Thermal design uses the junction-to-ambient resistance chain and derating curves.
- Soft switching (zero-voltage or zero-current) reduces switching loss at the cost of extra components or control complexity.

## Quick self-check
1. **What limits a cycloconverter's output frequency?** About half the input frequency for acceptable waveform quality.
2. **Why is a matrix converter attractive?** No DC-link energy storage and bidirectional power flow with sinusoidal input current.
3. **How is converter efficiency defined?** Output power divided by input power.
