# Analysis Of Power Converters (HNEET409) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Inverters convert DC to AC for drives, UPS and grid interfaces. This module covers voltage-source inverters, modulation and harmonic behaviour.

## Single-Phase Voltage Source Inverter
A full bridge of four switches generates a square wave of plus or minus V_dc by alternating diagonally.
- The output Fourier series is (4 V_dc / pi)(sin wt + (1/3) sin 3wt + (1/5) sin 5wt + ...).
- Only odd harmonics appear in the half-wave symmetric case.
- A unipolar scheme doubles the effective switching frequency in the ripple.
- The load low-passes the square wave to a nearly sinusoidal current.

## Three-Phase Inverter
Six switches produce three-phase output from a single DC bus.
- 180-degree conduction gives six-step phase voltages; 120-degree conduction is an alternative.
- Pole voltages are referenced to the mid-point, while line-to-line voltages have fewer levels.
- The fundamental RMS phase voltage in six-step is sqrt 2 / pi times V_dc, about 0.45 V_dc.
- Zero-sequence components do not appear in line-to-line voltages.

## PWM Techniques
Pulse-width modulation shapes the average output over each carrier period.
- Sinusoidal PWM compares a reference with a triangular carrier; modulation index m = V_ref / V_carrier.
- Linear range is m <= 1; overmodulation raises the fundamental at the cost of low-order harmonics.
- Harmonic sidebands appear around the carrier frequency and its multiples, so the carrier should be well above the fundamental.
- Third-harmonic injection raises the linear range by about 15 percent.

## Space Vector Modulation and Harmonic Analysis
SVM selects among eight switching states with dwell times derived from the reference vector.
- Six active vectors and two zero vectors divide the space into six sectors.
- Dwell times solve a two-dimensional average equation; SVM maximises DC bus utilisation.
- THD is computed from the harmonic spectrum: THD = sqrt(sum of squared harmonic voltages) / fundamental.
- Dead time and device drops distort the output at low modulation indices.

## Quick self-check
1. **Which harmonics appear in a half-wave symmetric square wave?** Odd harmonics only.
2. **What does the modulation index control?** The ratio of reference to carrier amplitude, hence the fundamental output.
3. **Why does SVM improve bus utilisation?** It uses the geometry of the six active vectors and achieves about 15 percent more linear range than sine PWM.
