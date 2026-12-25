# Analysis Of Power Electronic Circuits (EET396) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
AC-AC converters change the magnitude - and sometimes the frequency - of an AC supply, either directly or through a DC link. This module covers AC voltage controllers, cycloconverters and matrix concepts, then consolidates the waveform-analysis tools used across power electronics.

## AC voltage controllers
- Anti-parallel thyristor pairs connect the supply to the load.
- Resistive load: phase control gives continuous voltage adjustment.
- Inductive load: the firing angle must exceed the load angle for reliable control.
- For a resistive load: Vrms = Vm√[(π − α)/2π + sin 2α/(4π)].
- Applications: lamp dimmers, fan regulators, soft starters and heater controls.

## Cycloconverters
- Convert AC of one frequency directly to AC of a lower frequency by switching among segments of the input waveform.
- Phase-controlled and naturally commutated; used in very large low-speed drives (cement mills, ship propulsion).
- Output frequency is limited to a fraction (about one-third to one-half) of the input; the output has rich harmonics.

## Matrix converters and others
- Matrix converter: bidirectional switches connect input phases to output phases directly, with no DC link.
- PWM AC chopper: variable output voltage from a fixed input at high switching frequency.
- Solid-state transfer switches and static VAR compensators belong to the same family of AC controllers.

## Waveform analysis techniques
- Average and RMS by integration over a period: Vavg = (1/T)∫v dt; Vrms = √[(1/T)∫v² dt].
- Fourier series: v(t) = a0 + Σ(an cos nωt + bn sin nωt); harmonic magnitude cn = √(an² + bn²).
- Performance indices: ripple factor, form factor, THD and power factor (including distortion factor).
- Simulation (SPICE, Simulink) and measurement (oscilloscope, power analyser) verify analytical predictions.

**Exam tip:** For piecewise waveforms, integrate over each interval and add - never average the interval averages.

## Quick self-check
1. Why does an inductive load need α > load angle in an AC controller? - Otherwise the thyristor current continues and control becomes erratic.
2. What limits cycloconverter output frequency? - The input frequency and acceptable harmonic quality - typically about one-third to one-half.
3. Define THD. - The RMS of the harmonic components divided by the fundamental RMS.
