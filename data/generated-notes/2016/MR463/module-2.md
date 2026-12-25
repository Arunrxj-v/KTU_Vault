# Bio Mechatronics (MR463) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the instruments that record biopotentials: the characteristics demanded of the recording system, the electrocardiogram (Einthoven triangle, 12-lead configurations, ECG machine) and the electroencephalogram (brain waves, evoked potentials, sleep stages, 10-20 electrode placement, EEG machine).

## Characteristics of the recording system
- **High input impedance** (typically >10 MOhm) so the electrode impedance does not attenuate the signal.
- **Differential amplification** with very high **common-mode rejection ratio** (CMRR > 80-100 dB) to reject mains interference; an instrumentation amplifier is standard.
- **Gain** around 1000 for ECG/EEG (µV to mV signals into a volt-range ADC).
- **Bandwidth:** ECG roughly 0.05-150 Hz; EEG roughly 0.5-100 Hz.
- **Low noise, low drift, patient isolation** for electrical safety (opto-isolators or isolation amplifiers).
- **Driven right leg (DRL)** circuit feeds back the common-mode signal to improve rejection.

## Electrocardiogram (ECG)
- **Origin:** SA node -> AV node -> bundle of His -> Purkinje fibres -> ventricular depolarisation.
- **Waves:** P (atrial depolarisation), QRS complex (ventricular depolarisation), T (ventricular repolarisation); amplitudes about 0.1-1 mV, with durations (P ~0.1 s, QRS ~0.1 s, T ~0.2 s).
- **Einthoven triangle:** electrodes on the right arm (RA), left arm (LA) and left leg (LL) form a triangle; lead I = LA-RA, II = LL-RA, III = LL-LA, with **Einthoven's law: II = I + III**.
- **Standard 12-lead:** 3 bipolar limb leads (I, II, III), 3 augmented limb leads (aVR, aVL, aVF), and 6 precordial leads (V1-V6) across the chest.
- **ECG machine:** electrodes -> lead selector -> isolation amplifier -> filters -> ADC/display or chart recorder.

**Exam tip:** Draw the Einthoven triangle and state the law - a very common question.

## Electroencephalogram (EEG): brain waves
- **Delta** (< 4 Hz) - deep sleep, pathology.
- **Theta** (4-8 Hz) - drowsiness, childhood.
- **Alpha** (8-13 Hz) - relaxed wakefulness, occipital, eyes closed.
- **Beta** (13-30 Hz) - active thinking, frontal.
- **Gamma** (> 30 Hz) - higher processing.
- Amplitudes are tens of µV; measurement uses referential or bipolar montages, with filters to remove eye blink and EMG artifacts.

## Evoked potentials and sleep stages
- **Evoked potentials:** the small response time-locked to a stimulus - visual (VEP), auditory (BAEP), somatosensory (SEP) - extracted by signal averaging over many trials.
- **Sleep stages:** wake; N1 (drowsy, theta); N2 (sleep spindles, K-complexes); N3 (slow-wave delta); REM (low-voltage mixed frequency with rapid eye movements and dreaming).

## 10-20 electrode placement and EEG machine
- The **10-20 system** places electrodes at 10% or 20% intervals of the nasion-inion and pre-auricular distances: Fp, F, C, P, O and T sites, with odd numbers on the left, even numbers on the right, and z at the midline.
- **EEG machine:** electrodes -> high-gain differential amplifiers -> band-pass filters -> display/storage; includes calibration and impedance checking.

## Quick self-check
1. State Einthoven's law. - Lead II = Lead I + Lead III.
2. Which EEG band dominates relaxed wakefulness with eyes closed? - Alpha (8-13 Hz), strongest at the occipital region.
3. Why does an ECG amplifier need a high CMRR? - To reject common-mode mains noise and interference while amplifying the small differential biopotential.
