# Biomedical Engineering (EC482) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers the electronic systems used to acquire physiological signals safely. It focuses on the isolation amplifier, the ECG machine block diagram, blood-pressure measurement by the auscultatory method, and blood-flow measurement techniques. The recurring themes are patient safety and recovery of small signals from large interference.

## Isolation amplifier
Definition: An amplifier that transfers a signal while electrically isolating input from output.
- Barriers: transformer (with carrier modulation), optical optocoupler, or capacitive.
- It protects the patient from leakage currents and breaks ground loops between electrodes and equipment.
- Specifications: isolation voltage (kV), leakage current (microamps), CMRR, bandwidth and linearity.
- It is required in any instrument with direct electrical patient contact.
**Past KTU question:** Explain the working of an isolation amplifier with illustration.

## ECG machine
Definition: An instrument that amplifies and records the heart's electrical activity.
- Signal chain: electrodes -> lead selector -> differential preamplifier -> isolation and driver amplifier -> filters (0.05-150 Hz) -> ADC/display or recorder.
- Key blocks: protection circuit, lead network (12 standard leads), calibrator (1 mV reference) and right-leg drive to reduce common-mode noise.
- Requirements: high input impedance, high CMRR, low noise and patient isolation.
- The record uses a heated stylus or digital printer; the grid is 1 mm = 0.1 mV and 0.04 s.
**Past KTU question:** With the help of a block diagram explain the working of an ECG machine.

## Blood pressure measurement
Definition: Determining arterial pressure, usually indirectly with a cuff.
- Auscultatory method: inflate the cuff above systolic pressure, then deflate slowly while listening with a stethoscope over the brachial artery.
- Korotkoff sounds: phase I (clear tapping) marks systolic; phase V (disappearance) marks diastolic.
- Oscillometric automatic monitors detect cuff-pressure oscillations instead of sounds.
- Direct (invasive) measurement uses a catheter with a pressure transducer; more accurate but riskier.
- Normal adult pressure is about 120/80 mmHg.
**Past KTU question:** Explain the auscultatory method for blood pressure measurement with diagrams.

## Blood flow measurement
Definition: Techniques for quantifying flow in vessels.
- Electromagnetic flowmeter: Faraday's law, E = B l v; the vessel sits between magnet poles and electrodes sense the induced voltage.
- Ultrasonic Doppler: the frequency shift from moving red cells, delta f = 2 f v cos(theta)/c; non-invasive.
- Indicator dilution: inject a known indicator, measure the concentration-time curve, and flow = amount / area under the curve.
- Plethysmography: volume changes of a limb segment give flow.
**Past KTU question:** Demonstrate any two methods used to measure blood flow in blood vessels.

## Quick self-check
1. Why is an isolation amplifier mandatory in ECG machines?
   Answer: It limits leakage current through the patient and breaks ground loops, preventing electric shock.
2. Which Korotkoff phase marks diastolic pressure?
   Answer: Phase V, when the sound disappears.
3. State the principle of the electromagnetic blood flowmeter.
   Answer: Blood moving in a magnetic field induces a voltage proportional to velocity (E = B l v).
