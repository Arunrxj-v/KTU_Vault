# Bio Mechatronics (MR463) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module surveys therapeutic and imaging devices - pacemakers, defibrillators, nerve/muscle stimulators, heart-lung machines, ventilators and the basics of CT, MRI and ultrasound scanners - then covers electrical safety (microshock, macroshock) and centralised patient monitoring.

## Pacemakers
- **Purpose:** deliver controlled electrical stimuli to the heart when natural conduction fails (bradycardia, heart block).
- **Components:** battery (typically lithium-iodine), oscillator/timing circuit, pulse generator and lead(s) to the heart.
- **Modes:** fixed-rate or demand (inhibited when a natural beat is sensed); asynchronous vs synchronous; described by a pacing code (chamber paced, chamber sensed, response).
- Implantable units are hermetic and programmed externally; precautions include electromagnetic interference and MRI compatibility.

## Defibrillators
- **Purpose:** terminate ventricular fibrillation with a strong, brief electric pulse that depolarises the heart so the natural pacemaker can resume.
- **DC defibrillator:** a capacitor stores energy and discharges through paddle electrodes - 5-40 J typical, with monophasic or biphasic waveforms.
- Defibrillation is unsynchronised; **cardioversion** is synchronised to the QRS.
- **ICDs (implantable cardioverter defibrillators)** and public **AEDs** (automated external defibrillators) automate detection and shock delivery.

**Exam tip:** Explain why a defibrillation pulse must be short and why biphasic waveforms use less energy.

## Nerve and muscle stimulators, heart-lung machine, ventilators
- **Nerve and muscle stimulators:** charge-balanced biphasic current pulses; therapeutic uses - TENS for pain, functional electrical stimulation (FES) for paralysed muscle, bladder, cochlear implants.
- **Heart-lung machine:** cardiopulmonary bypass - a pump replaces the heart, an oxygenator replaces the lungs, plus a heat exchanger and tubing; used in open-heart surgery.
- **Ventilators:** deliver breaths to patients who cannot breathe adequately; modes include volume-controlled and pressure-controlled, parameters tidal volume, rate, PEEP, FiO2; positive-pressure vs negative-pressure types.

## Medical imaging basics: CT, MRI, ultrasound
- **CT scanner:** an X-ray tube and detector array rotate around the patient; projections are reconstructed (filtered back projection) into cross-sectional images; Hounsfield units; good bone contrast, ionising radiation.
- **MRI scanner:** nuclear magnetic resonance of protons in a strong superconducting magnet (1.5-3 T); gradient coils encode position; T1/T2 relaxation gives soft-tissue contrast; no ionising radiation.
- **Ultrasonic scanner:** pulse-echo with a piezoelectric transducer; A-mode, B-mode, M-mode and Doppler; real-time, safe, cheap.

## Electrical hazards: microshock and macroshock
- **Macroshock:** external current path through the body; effects scale with current - perception ~1 mA, let-go threshold 10-16 mA, respiratory difficulty, ventricular fibrillation ~100 mA at 60 Hz for a few hundred ms.
- **Microshock:** a tiny current (tens of µA) delivered directly to the heart through a conductive catheter/electrode - can fibrillate at 10-100 µA, far below macroshock levels.
- **Protection:** hospital-grade grounding, equipotential grounding of all conductive surfaces, isolation transformers/isolated circuits, leakage-current limits, double insulation, GFCI, periodic safety testing.

**Exam tip:** Clearly differentiate microshock from macroshock and give the protective measures.

## Centralised patient monitoring system
- Bedside monitors (ECG, SpO2, NIBP, respiration, temperature) networked to a central station.
- Alarm management and limits, trend storage, arrhythmia analysis, telemetry for ambulatory patients.
- Advantages: continuous observation, early detection, multi-bed overview, and data archiving.

## Quick self-check
1. What is the difference between defibrillation and cardioversion? - Defibrillation is unsynchronised; cardioversion is synchronised to the QRS.
2. Why is microshock dangerous at very low currents? - The current path goes directly to the heart, so fibrillation needs only tens of µA.
3. How does MRI differ from CT? - MRI uses magnetic resonance with no ionising radiation and offers soft-tissue contrast; CT uses X-rays and reconstructs cross-sections.
