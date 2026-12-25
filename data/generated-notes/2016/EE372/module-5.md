# Biomedical Instrumentation (EE372) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

This module covers respiratory instrumentation, electrical safety in hospitals and telemedicine. These topics connect measurement electronics to patient safety and to delivery of care at a distance.

## Spirometer and respiratory parameters

A spirometer measures the volume and flow of air moving in and out of the lungs.

- **Tidal volume (TV):** normal breath volume (≈ 500 mL).
- **Vital capacity (VC):** maximum forced expiration after maximum inspiration.
- **Residual volume (RV):** air left after maximal expiration (measured by helium dilution or plethysmography, not a simple spirometer).
- **FEV1/FVC:** fraction of forced expiration in one second - key for obstructive disease.
- Types: bell/water-seal, dry rolling-seal, turbine, and electronic flow-sensor spirometers (pneumotachograph).

A pneumotachograph measures flow from a small pressure drop across a known resistance; integrating flow gives volume.

**Past KTU question:** With neat diagram write the principle of working of a spirometer; write brief notes on respiratory parameters.

## Electrical safety: microshock

Microshock is electric shock with a very small current (as low as ~10-100 µA) passing directly through the heart or via an intracardiac conductor.

- Occurs when a patient has a conductive path into the heart (catheter, pacemaker lead, saline-filled tube) - the skin's protective resistance is bypassed.
- Even small leakage currents from apparently safe equipment can then cause ventricular fibrillation.
- Protection: patient isolation, low-leakage equipment (class B/BF/CF), equipotential grounding, isolated power systems, and testing of leakage currents.
- Macroshock is the usual shock through intact skin, requiring much more current.

**Past KTU question:** What is microshock? How is it affected to the human body?

**Exam tip:** Emphasise the "current density through the heart" argument - that is why 100 µA can matter in microshock.

## Telemedicine

Telemedicine delivers medical care at a distance using communication technology.

- **Store-and-forward:** images or records sent for later expert review (teleradiology, teledermatology).
- **Real-time:** video consultation, remote monitoring, tele-surgery assistance.
- Components: patient-side instruments, video/audio, secure network, expert centre, record storage.
- Applications: rural and emergency care, home monitoring, specialist consultation, pandemic continuity, remote ICU monitoring.
- Challenges: bandwidth, privacy and data security, licensing and reimbursement, reliability.

**Past KTU question:** Write a short note on Tele-medicine; discuss telemedicine and its biomedical applications.

## Putting it together: a clinical measurement chain

Most instruments in this course share the same chain: physiological source → transducer → signal conditioning (amplifier/filter) → display/record. The differences are in the transducer and in the safety requirements: electrically isolated inputs for cardiac-connected devices, filtered supplies for low-level signals, and alarms for critical parameters.

## Quick self-check

1. Which lung volume cannot be measured by a simple spirometer? - Residual volume.
2. Why is microshock dangerous at low current? - The current path is directly through the heart.
3. Give two telemedicine applications. - Remote monitoring and teleradiology.
