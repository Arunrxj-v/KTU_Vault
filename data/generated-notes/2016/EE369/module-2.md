# High Voltage Engineering (EE369) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module describes how high voltages and currents are measured and how dielectric properties are characterised. It covers spark gaps, electrostatic voltmeters and field sensors, voltage dividers and instrument transformers, RMS/peak/harmonic measurement, dielectric measurements (dissipation factor, capacitance, insulation resistance, conductivity, dielectric response) and partial-discharge measurement.

## Measuring spark gaps
- Sphere-to-sphere gap: uniform field near the sphere surfaces; breakdown voltage is a function of gap spacing and sphere diameter, accurate when the spacing is small compared with the diameter. Used as a primary standard.
- Rod-to-rod gap: highly non-uniform field; gives a lower breakdown voltage for the same spacing and scatters more, but is simple and used for approximate checks.
- Peak voltage is inferred from the breakdown, so the gap is a one-shot peak indicator; environmental conditions (air density, humidity) must be corrected.

## Electrostatic voltmeter and field sensors
An electrostatic voltmeter measures voltage by the force between charged plates; it draws almost no current and is suited to DC and RMS measurements, but has low accuracy and limited range.
Field sensors measure the electric field, from which voltage is inferred:
- Electrically short sensors: dimensions much smaller than the field wavelength; capacitance-based response.
- Electrically long sensors: dimensions comparable to wavelength; distributed response.
- Potential-free probes: sense the field without a metallic connection to the conductor.
- Generator-mode sensors: produce a signal proportional to field change.
- Electro-optical and magneto-optical sensors: use Pockels/Kerr or Faraday effects in crystals and fibres; immune to electromagnetic interference and useful in harsh environments.

## Voltage dividers and instrument transformers
- Voltage dividers: resistive (for DC and low-frequency, with thermal limits), capacitive (for AC and impulses; voltage division by C₁/(C₁+C₂)), and mixed RC dividers for wide-band impulse measurement. The low-voltage arm must match the measuring instrument.
- Instrument transformers: voltage transformers (VTs) and current transformers (CTs) scale high values down to meter ranges; burden, ratio error and phase error matter.
- Measurements of RMS, peak and harmonics: RMS from thermal or true-RMS instruments; peak from impulse voltmeters or digital recorders; harmonic content by spectrum analysers or FFT of recorded waveforms.
- Current measurement: shunts (resistive), Rogowski coils and current transformers.

**Exam tip:** For a capacitive divider, state V₂ = V₁·C₁/(C₁ + C₂) and mention stray capacitance errors.

## Dielectric measurements
- Dissipation factor (tan δ) and capacitance: measured with a Schering bridge; tan δ indicates dielectric losses and contamination.
- Insulation resistance: measured with a megohmmeter at a specified DC voltage; indicates moisture and ageing.
- Conductivity: from leakage current at known field.
- Dielectric system response: polarisation/depolarisation currents (PDC) or frequency-domain spectroscopy (FDS) reveal moisture and ageing.
- Partial discharge (PD): localised breakdown within insulation; measured in picocoulombs (apparent charge).

## Partial discharge measuring technique
Requirements: a detector, a coupling capacitor, a measuring impedance, shielding against interference, and calibration with a known charge injector.
- Systems measure apparent charge via quasi-integrated pulses; instruments include ERA detectors, digital PD analysers and phase-resolved displays.
- PD measurement on HV transformers, cables and gas-insulated substations (GIS) uses specific test arrangements and careful screening; results are judged against discharge limits.

**Exam tip:** Explain calibration with a pulse generator injecting a known charge - examiners expect it before any PD test procedure.

## Quick self-check
1. Why is a sphere gap more accurate than a rod gap? - It has a more uniform field, so breakdown is more repeatable and better defined.
2. What is the voltage division of a capacitive divider (ignoring strays)? - V_low = V_high·C₁/(C₁ + C₂).
3. What quantity does a PD measurement report? - Apparent charge in picocoulombs, calibrated by a known charge injection.
