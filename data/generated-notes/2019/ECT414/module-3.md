# Biomedical Engineering (ECT414) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers instruments that measure the cardiovascular and respiratory systems: the ECG chain, blood pressure, blood flow, respiratory volume, and therapeutic devices such as pacemakers, heart-lung machines and dialysis units.

## The heart and ECG
Conduction: SA node (pacemaker) → AV node (delay) → bundle of His → bundle branches → Purkinje fibres → ventricular muscle. This sequence produces the ECG waves:
- **P wave:** atrial depolarisation.
- **QRS complex:** ventricular depolarisation (large, fast).
- **T wave:** ventricular repolarisation.

**Past KTU question:** Explain the biopotential conduction system of the heart and correlate it with a typical ECG waveform. What is Einthoven's triangle? Mention its significance.

Einthoven's triangle is formed by the three limb leads (RA, LA, LL), with the heart at the centre: lead I = LA−RA, lead II = LL−RA, lead III = LL−LA, and lead II = lead I + lead III (Einthoven's law). It lets a single electrical vector be resolved from three projections. Unipolar limb leads (aVR, aVL, aVF) use a Wilson central terminal as reference; aVR is the augmented unipolar lead at the right arm.

**Past KTU question:** Explain unipolar limb lead configuration with illustrations.

## ECG machine
Block diagram: electrodes/lead selector → patient-isolated preamplifier (high input impedance, CMRR) → isolation amplifier → bandpass filter (0.05-100 Hz) and 50 Hz notch → gain/level control → ADC → display/recorder, with a calibration source and driven-right-leg feedback.

**Past KTU question:** Explain the block diagram of an ECG machine with necessary illustrations.

**Exam tip:** Calibration 1 mV = 1 cm; paper speed 25 mm/s.

## Blood pressure
- **Auscultatory method:** a cuff is inflated above systolic pressure and deflated slowly; a stethoscope over the brachial artery hears Korotkoff sounds. First sound = systole (contraction), disappearance = diastole (relaxation); normal 120/80 mmHg.
- **Oscillometric method:** a pressure transducer detects cuff oscillations; used in monitors.
- **Direct:** catheter with a strain-gauge sensor.

**Past KTU question:** Explain the auscultatory method of blood pressure measurement with necessary illustrations. What are systole and diastole? Mention normal values.

## Blood flowmeters
- **Electromagnetic flowmeter:** a tube through a magnetic field; flowing blood (conductor) produces an emf perpendicular to field and flow: e = B·l·v (Faraday's law). It needs no zero-flow calibration and measures mean flow, but requires a conductive fluid and a stable magnetic field.
- **Ultrasonic Doppler flowmeter:** ultrasound scattered by moving red cells shifts in frequency; the Doppler shift Δf = 2f0 v cosθ/c gives velocity. Pulsed systems give depth resolution.

**Past KTU questions:** Explain the working of electromagnetic blood flowmeters. What is the principle of operation of ultrasonic blood flow meters?

## Respiratory and other measurements
- **Body plethysmograph:** a sealed chamber where pressure changes measure thoracic gas volume and airway resistance (Boyle's law), used for lung-function testing.

**Past KTU question:** Illustrate and explain the working principle of a body plethysmograph.

## Therapeutic devices
- **Pacemaker:** a pulse generator delivering stimuli when the natural rhythm fails; modes are fixed-rate or demand (VVI, DDD). Block diagram: battery → oscillator/timing → output pulse → electrodes, with sensing amplifier for demand mode.
- **Fibrillation:** uncoordinated contraction of heart muscle (ventricular fibrillation is lethal); corrected by defibrillation, a high-energy DC shock that resynchronises the myocardium.
- **Heart-lung machine:** takes over circulation and oxygenation during surgery: venous cannula → pump → oxygenator → heat exchanger → arterial return.
- **Dialysis:** removes wastes when the kidneys fail; haemodialysis uses a dialyser with a semipermeable membrane, counter-current dialysate, a blood pump and heparinisation.

**Past KTU questions:** What are pacemakers? Explain the working of a pacemaker with a block diagram. What is fibrillation? How can it be corrected? Explain the working of the heart-lung machine with a block diagram. Explain dialysis method.

## Quick self-check
1. Which ECG wave corresponds to ventricular depolarisation?
   A: The QRS complex.
2. State the principle of the electromagnetic blood flowmeter.
   A: Faraday's law: a conductor moving in a magnetic field develops an emf e = B·l·v.
3. What is the role of a pacemaker?
   A: To deliver electrical stimuli that maintain a normal heart rhythm when the natural conduction system fails.
