# Transducers & Measurements (PCMRT205) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module works through the main transducer families: resistive, capacitive, piezoelectric, inductive (LVDT), photoelectric, Hall-effect, optical, ionization and digital types. It also covers measuring circuits, calibration and shaft encoders.

## Resistive transducers
Resistance changes with length, resistivity or temperature: R = rho L / A.
- **Potentiometer**: the wiper position gives an output voltage proportional to displacement; simple, but has finite resolution and wear.
- **Strain gauge**: bonded wire or foil changes resistance with strain; the **gauge factor** GF = (dR/R)/(dL/L), about 2 for metal foil; semiconductor gauges are much higher but temperature sensitive.
- **Resistance thermometer (RTD)**: platinum wire with a positive, nearly linear temperature coefficient; stable and accurate.
- **Thermistor**: semiconductor oxide with a large negative (NTC) or positive (PTC) coefficient; very sensitive but nonlinear and limited in range.

## Capacitive transducers
Capacitance C = epsilon A / d changes with plate area A, gap d or dielectric epsilon.
- Non-contact, high sensitivity for small displacement, force and pressure.
- Measuring circuits: AC bridge or charge amplifier.
- Limitations: stray capacitance, nonlinearity for large displacement, need for shielding.

## Piezoelectric transducers
Certain crystals (quartz, PZT ceramics) produce charge proportional to applied force or strain: Q = d x F, where d is the piezoelectric charge constant.
- Very high frequency response and stiffness; used for vibration, shock, ultrasonic and dynamic pressure.
- They cannot hold a truly static output because the charge leaks away; a charge amplifier is needed.
**Exam tip:** Piezoelectric transducers are for dynamic measurements.

## Inductive transducers and the LVDT
Inductive transducers sense a change in self or mutual inductance.
- The **LVDT** has one primary and two secondary windings with a movable core; the secondaries are connected in opposition.
- The output is an AC amplitude proportional to displacement, and its phase indicates direction.
- Characteristics: good linearity over a range, infinite resolution, frictionless operation; it needs AC excitation and demodulation, and shows a residual null voltage.
**Exam tip:** Sketch the LVDT and explain how core position changes secondary coupling.

## Photoelectric, optical and ionization sensors
- **Photoelectric**: photoemissive, photoconductive and photovoltaic types for presence, counting and edge sensing.
- **Optical transducers**: light intensity, interferometry or fibre optics; fast and immune to electromagnetic interference.
- **Ionization transducers**: ionisation chamber or gauge, responding to radiation or gas ionization.

## Hall-effect transducers
A current-carrying conductor in a transverse magnetic field develops a transverse voltage: V_H = K_H I B / t.
- Used for magnetic field, proximity, current and position measurement.
- No moving parts and fast response; semiconductors such as InSb or GaAs improve sensitivity.

## Digital transducers and shaft encoders
Digital transducers give discrete outputs.
- **Shaft encoder**: converts angular position into a digital code.
  - Incremental: A, B and index pulses; quadrature gives direction and resolution.
  - Absolute: a unique code for each position; Gray code reduces transition errors.
- Advantages: noise immunity, direct computer interface and high accuracy.
**Exam tip:** Distinguish incremental from absolute encoders and explain why Gray code is used.

## Measuring circuits and calibration
- Bridges, amplifiers, oscillators and filters condition transducer outputs.
- Calibration establishes the input-output relationship against a reference: static (zero, span, linearity, hysteresis) and dynamic calibration.
- Traceability to standards and a calibration curve with correction factors improve accuracy.

## Quick self-check
1. What is the gauge factor of a metal foil strain gauge? Answer: approximately 2.
2. What does an LVDT measure? Answer: linear displacement, as an AC output.
3. Why is Gray code used in absolute encoders? Answer: only one bit changes between adjacent positions, reducing errors.
