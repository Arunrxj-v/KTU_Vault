# BIO MECHATRONICS (MRT428) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Deals with instruments that record bioelectric activity - the ECG and EEG - covering the requirements of the recording system, lead systems, waveform interpretation and practical machine structure.

## Characteristics of the Recording System
- **High input impedance** to avoid loading the electrode-skin source.
- **High common-mode rejection ratio (CMRR)** to reject 50 Hz interference - CMRR = 20 log(A_d / A_cm).
- **Gain** sufficient to bring millivolt signals to the volt range, with **low noise** and a defined **bandwidth** (ECG about 0.05-150 Hz; EEG about 0.5-70 Hz).
- **Isolation and protection** for patient safety, limiting leakage current.

## Electrocardiogram (ECG)
- Records the electrical activity of the heart: P wave (atrial depolarisation), QRS complex (ventricular depolarisation), T wave (ventricular repolarisation).
- Amplitude about 1 mV; typical durations: PR 120-200 ms, QRS under 120 ms.
- Used for rhythm, ischaemia, infarction and conduction diagnosis.

## Einthoven Triangle and Standard 12 Leads
- Einthoven's triangle treats the heart as a dipole; the lead voltages satisfy **II = I + III**.
- **12-lead configuration:** 3 bipolar limb leads (I, II, III), 3 augmented limb leads (aVR, aVL, aVF) and 6 chest leads (V1-V6).
- Each lead views the heart from a different angle; together they localise abnormalities.

## ECG Machine
- Blocks: electrodes - protection and isolation - instrumentation amplifier - filters (baseline, 50 Hz notch) - amplifier - ADC/display or recorder.
- Modern machines add automatic analysis and rhythm alarms.

## Electroencephalogram (EEG)
- Records brain activity from scalp electrodes; amplitude about 10-100 microvolt.
- **Brain waves:** alpha (8-13 Hz, relaxed, eyes closed), beta (13-30 Hz, alert), theta (4-8 Hz, drowsy), delta (0.5-4 Hz, deep sleep).
- **Evoked potentials:** averaged EEG responses time-locked to a stimulus (visual, auditory, somatosensory) - small responses hidden in background activity.
- **Sleep stages:** N1-N3 and REM, each with characteristic EEG patterns; used in sleep-lab diagnosis.

## 10-20 Electrode Placement System
- Standard anatomical landmarks position the electrodes: frontal, parietal, temporal and occipital sites, with odd numbers on the left, even on the right and z on the midline (e.g. Fp1, C4, O2).
- Ensures reproducible montages across patients and laboratories.

## EEG Machine
- Blocks: electrodes - high-gain, low-noise differential amplifiers - band-pass filters - ADC - display/storage, with impedance checks and montage selection.
- It needs very high CMRR and shielding because the signals are microvolt-level.

**Exam tip:** Sketch the ECG machine block diagram and label the isolation barrier - a frequent question.

## Quick self-check
1. State Einthoven's equation. - Lead II = Lead I + Lead III.
2. Which brain wave dominates relaxed wakefulness with eyes closed? - Alpha (8-13 Hz).
3. Why do EEG amplifiers need high CMRR? - The desired signal is tiny (microvolts) while mains interference is large.
