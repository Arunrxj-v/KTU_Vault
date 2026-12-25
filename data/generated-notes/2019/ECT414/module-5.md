# Biomedical Engineering (ECT414) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers the acquisition and transmission of EEG and other signals outside the bedside: the 10-20 electrode system, EEG recording modes, and biomedical telemetry for remote patient monitoring.

## EEG and the 10-20 system
The 10-20 system places electrodes at 10% and 20% intervals along lines across the scalp, using landmarks (nasion, inion, preauricular points). Each site is labelled by region and hemisphere:
- **Fp** (frontopolar), **F** (frontal), **C** (central), **P** (parietal), **O** (occipital), **T** (temporal).
- Odd numbers are left-hemisphere, even numbers right, and z is midline (e.g. Fp1 is left frontopolar, Fp2 right, C3 left central, C4 right central).

Electrode impedance must be low and balanced; the montage determines how potentials are displayed.

**Past KTU question:** Explain with illustration the 10-20 electrode placement in EEG measurement.

**Exam tip:** Sketch the head from above with the nasion at the top and label Fp1/Fp2, F3/F4, C3/C4, P3/P4, O1/O2, T3/T4.

## EEG recording modes
- **Referential (monopolar):** each electrode is referred to a common reference (e.g. earlobe, average reference or Cz). Good for locating a focus but sensitive to reference contamination.
- **Bipolar (longitudinal/transverse):** each channel is the difference between two adjacent electrodes (e.g. Fp1-F3). Good for localising with less common-mode artifact; the "double banana" montage is standard.
- **Laplacian:** local average reference; high spatial resolution.

**Past KTU question:** Explain any one EEG recording mode with illustrations.

**Exam tip:** Common-mode rejection, a quiet environment, and artifact rejection (eye blinks, muscle) matter because EEG amplitudes are only microvolts.

## Biomedical telemetry
Telemetry transmits physiological data from a patient to a remote receiver, removing cables and allowing ambulatory monitoring.

A **single-channel telemetry system** consists of:
1. Sensor/electrodes (e.g. ECG or temperature).
2. Amplifier and filter.
3. Modulator (FM or digital PCM).
4. Transmitter and antenna (often a small radio or infrared link; medical implants use MICS bands).
5. Receiver, demodulator, recording/display.
6. Power source (battery; inductive power for implants).

**Past KTU questions:** Explain with illustration the working principle of a single channel telemetry system. Explain the applications of telemetry in medicine.

Applications: ambulatory ECG (Holter), ECG from a moving patient, capsule endoscopy, implantable sensors, remote ICU monitoring, and home health monitoring.

**Exam tip:** Telemetry trades bandwidth and power for mobility and electrical isolation.

## Patient monitoring systems
Bedside monitors combine ECG, SpO2 (pulse oximetry), blood pressure, respiration and temperature, with alarm limits and trend storage. The "man-instrument system" (Module 2) describes the full chain: patient → electrodes/transducers → signal conditioning → processing → display → feedback. Modern systems add networked central stations and electronic health records.

## Quick self-check
1. What does Fp2 mean in the 10-20 system?
   A: Right frontopolar electrode (even = right hemisphere).
2. What is a bipolar EEG montage?
   A: Each channel displays the potential difference between two adjacent electrodes.
3. Name three applications of biomedical telemetry.
   A: Holter ECG, capsule endoscopy, remote/home patient monitoring.
