# Biomedical Instrumentation (IC407) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers instrumentation for the cardiovascular, nervous and muscular systems. It moves from cardiac physiology and the ECG through blood-flow and heart-sound measurement to the EEG and EMG.

## The heart and cardiovascular system
The heart is a four-chambered muscular pump: atria prime the ventricles, which drive blood through the pulmonary and systemic circulations.

- The **right heart** pumps deoxygenated blood to the lungs; the **left heart** pumps oxygenated blood to the body.
- One-way flow is maintained by the tricuspid, pulmonary, mitral and aortic valves.
- Each beat has **systole** and **diastole**; resting output is ~70 beats/min and ~5 L/min, carrying oxygen and nutrients and removing CO₂ and waste.

## Electrical conduction system of the heart
The heartbeat is initiated and coordinated electrically.

- The **sinoatrial (SA) node** is the natural pacemaker (60-100/min).
- The impulse spreads over the atria, is delayed at the **AV node**, then travels via the **bundle of His** and **Purkinje fibres** to the ventricles.
- The AV delay lets the atria empty before ventricular contraction, producing the P, QRS and T waves.

**Exam tip:** Map the conduction pathway to ECG waves: SA node → P, ventricular excitation → QRS, repolarisation → T.

## Electrocardiograph (ECG) - electrodes and leads
The ECG records potential differences between body electrodes, reflecting cardiac electrical activity.

- **Bipolar limb leads:** I = LA - RA, II = LL - RA, III = LL - LA.
- **Augmented unipolar leads:** aVR, aVL, aVF.
- **Precordial (chest) leads:** V1-V6, for localising ventricular activity.

## Einthoven triangle
Einthoven modelled the heart as a dipole inside an equilateral triangle formed by the right arm, left arm and left leg electrodes.

- **Lead I + Lead III = Lead II** (Einthoven's law): only two limb leads are independent, and the third can always be derived.
- Wrong electrode placement mixes the leads and makes the 12-lead tracing uninterpretable.
- The dipole model assumes a homogeneous conductor, an idealisation of the body.

**Exam tip:** Numerical problems give two leads and ask for the third - apply Einthoven's law with the correct sign convention.

## ECG machine - block diagram and readout
Signal chain: **electrodes → lead selector → protection circuit → preamplifier → isolation circuit → driver amplifier → filters → display/recorder**.

- The preamplifier is a high-gain **differential amplifier** with high CMRR to reject 50 Hz and motion noise.
- **Isolation** protects the patient from mains faults; **right-leg drive** improves common-mode rejection.
- Typical diagnostic bandwidth is 0.05-100 Hz with a 50 Hz notch filter; readout is via oscilloscope, thermal pen recorder, chart printer or digital monitor.

## Measurement of blood flow and cardiac output
- **Cardiac output:** CO = stroke volume × heart rate (~5 L/min); the Fick principle gives **CO = VO₂ / (CaO₂ - CvO₂)**.
- **Ultrasonic (Doppler)** flowmeters use the frequency shift from moving blood cells; **electromagnetic** flowmeters use the potential induced in a conductive liquid moving in a magnetic field (Faraday's law).
- **Indicator-dilution** and **thermodilution** (Swan-Ganz catheter) derive CO from the concentration-time curve.

## Phonocardiography
Phonocardiography records heart sounds graphically with a microphone and filter-amplifier system.

- **S1** ("lub") is AV valve closure at the start of systole; **S2** ("dub") is semilunar valve closure at the end.
- Murmurs are abnormal sounds from turbulent flow across stenotic or leaking valves.
- It is usually displayed with the ECG to time events; the useful bandwidth is roughly 20-600 Hz, so filtering matters.

## EEG measurement
The EEG records cortical activity from scalp electrodes.

- The **10-20 system** is standard placement, with a common or averaged reference.
- Signals are 10-100 µV, needing very high gain (~10⁶) and careful artefact rejection.
- Rhythms: delta (<4 Hz, deep sleep), theta (4-8, drowsiness), alpha (8-13, relaxed, eyes closed), beta (13-30, alert); uses include seizure detection, sleep staging and brain-death assessment.

**Exam tip:** High gain and CMRR are needed because the EEG is in µV amid 50 Hz and muscle artefacts.

## EMG
Electromyography records skeletal muscle activity.

- Needle (intramuscular) electrodes diagnose nerve/muscle disorders clinically; surface electrodes serve kinesiology and prosthetic control.
- The signal is a broadband (20 Hz to several kHz) interference pattern whose amplitude rises with force.
- Applications: neuromuscular diagnosis, fatigue assessment and myoelectric prostheses; skin preparation and relaxation reduce noise.
## Quick self-check
1. **State Einthoven's law.** Lead II = Lead I + Lead III; only two limb leads are independent.
2. **Which heart sound is closure of the semilunar valves?** S2, at the end of systole.
3. **Why is the ECG preamplifier differential?** To amplify the small cardiac signal while rejecting common-mode interference through high CMRR.
