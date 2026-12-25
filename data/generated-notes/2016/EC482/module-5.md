# Biomedical Engineering (EC482) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module addresses the hazards of electricity in the clinical environment. It distinguishes macroshock from microshock, explains how current affects the body, and describes leakage currents and the protective measures that keep patients and staff safe. It is the safety complement to the instrumentation modules.

## Physiological effects of current
Definition: The body's response to electric current depends on magnitude, path, frequency and duration.
- At 50/60 Hz: perception threshold is about 1 mA, let-go current 10-16 mA, respiratory paralysis at tens of mA, and ventricular fibrillation around 100 mA for macroshock.
- Current density through the heart, not total current, determines fibrillation risk.
- AC at mains frequency is far more dangerous than DC; high frequencies pass without stimulating but can burn.
- Skin resistance drops when wet, dramatically increasing current at a given voltage.

## Macroshock
Definition: Shock in which current flows through the skin and the whole body, usually from one skin contact to another.
- It needs two body-surface contacts, or one contact plus ground; paths are often hand-to-hand or hand-to-foot.
- Prevention: equipotential grounding, isolation transformers, residual-current devices (RCD/GFCI, tripping near 5 mA) and insulation.
- Most hospital incidents involve faulty equipment or wet surroundings.
**Past KTU question:** Describe macro and micro shock hazards.

## Microshock
Definition: Shock where current is applied directly to the heart or accessible internal tissue through a conductor such as a catheter or pacing lead.
- The fibrillation threshold can be as low as about 100 microA, thousands of times lower than for macroshock.
- Risk arises with pacemaker leads, central venous catheters, conductive fluid-filled tubes and intracardiac electrodes.
- Prevention: isolated patient circuitry, strict leakage limits (often under 10 microA for cardiac-connected equipment, and under 50-100 microA for other patient-connected parts), non-conductive catheters, and avoiding multiple ground connections to the patient.
- The classic scenario is a grounded patient plus one faulty device.

## Leakage currents
Definition: Currents that flow to ground through paths other than the intended circuit.
- Sources: capacitive coupling in power supplies and motors, insulation resistance, and patient-connected leads.
- Types: earth leakage (power to ground), enclosure leakage (chassis to ground), patient leakage (through the patient) and patient auxiliary current.
- Measured with leakage-current testers during inspection; limits are set by IEC 60601-1 and NFPA 99.

## Protective measures and standards
Definition: Engineering and administrative controls for electrical safety.
- Class I (earthed) versus Class II (double-insulated) equipment; applied parts of Type B, BF, CF, where CF is required for cardiac connections.
- Equipotential grounding of the patient environment; isolated power systems with line-isolation monitors in critical areas.
- RCDs, preventive maintenance, inspection and staff training.
- Standards: the IEC 60601 family, NFPA 99 and local regulations.

## Quick self-check
1. Why is microshock more dangerous than macroshock?
   Answer: Current is applied directly to the heart, so fibrillation can occur at a few hundred microamps instead of about 100 mA.
2. What device limits earth leakage in a hospital ward?
   Answer: An RCD/GFCI, or an isolated power system with a line-isolation monitor.
3. Which applied-part class is required for intracardiac connections?
   Answer: Type CF.
