# Biomedical Instrumentation (IC407) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers electrical safety in the medical environment and the therapeutic devices built on biomedical instrumentation, from current hazards and leakage current to pacemakers, defibrillators, biotelemetry and telemedicine.

## Physiological effects of electric current
The effect depends on magnitude, frequency, duration and path.

- Approximate 50/60 Hz thresholds: perception ~1 mA, let-go ~10-15 mA, respiratory paralysis ~20-30 mA, ventricular fibrillation ~50-100 mA through the heart.
- 50-60 Hz is most dangerous; DC is less excitatory but can cause electrolysis and burns.
- Effects are excitatory, electrochemical and thermal; the heart is most vulnerable during the T wave.

**Exam tip:** Remember the thresholds; fibrillation is the main cause of death in electric shock.

## Shock hazards and leakage current
- **Macroshock:** body-surface path; tens of mA can fibrillate.
- **Microshock:** tens of µA directly through the heart (catheter, implanted electrode) can fibrillate - hence isolation and grounding.
- **Leakage current** flows through capacitance from the mains circuit to the chassis or patient connection even in normal operation.
- **Enclosure leakage** (chassis to earth) and **patient leakage** (applied part to earth) are limited by IEC 60601: typically ≤10 µA normal, ≤50 µA for cardiac applied parts, higher on single fault.
- A single-fault condition (e.g., broken earth lead) must still leave the patient safe.

## Electrical safety analyser and testing
- A **safety analyser** measures earth-pin resistance, enclosure leakage and patient leakage in normal and single-fault conditions.
- Tests: visual inspection, earth continuity (<0.2 Ω), insulation resistance, leakage current and function - before use, after repair and periodically.
- Applied-part classes **B**, **BF** and **CF** (cardiac floating, strictest) each have their own limits.

**Exam tip:** Describe the three leakage measurements and the B/BF/CF classifications.

## Methods of accident prevention
- Grounding and a reliable fault-current path.
- Isolation of applied parts (optocouplers, isolation transformers).
- GFCIs, double insulation, low-voltage or battery operation where risk is high.
- Inspection, testing, maintenance and staff training; avoid extension cords and wet areas.

## Cardiac pacemakers
- External pacemakers are used in emergencies; implantable units (IPGs) sit under the skin with leads to the heart (or are leadless).
- Parts: lithium-iodine battery, timing oscillator, output circuit, sensing amplifier and leads.
- Demand modes (VVI, DDD) pace only when needed; rate, pulse width (~0.5-2 ms), amplitude and sensitivity are programmable.
- EMI (diathermy, phones) and MRI compatibility matter.

**Exam tip:** Draw the block diagram (battery → oscillator → amplifier → lead → heart, with sensing feedback) and distinguish fixed-rate, demand and dual-chamber modes.

## Defibrillators
- DC capacitor-discharge units deliver a shaped monophasic or biphasic pulse through paddles.
- Energy is typically 150-360 J; biphasic waveforms give similar success at lower energy.
- Stand clear, no patient contact, correct paddle placement; **sync mode** for cardioversion avoids the T wave.
- ICDs combine sensing, pacing and defibrillation.

## Artificial heart valves
- Mechanical valves (ball-and-cage, tilting disc, bileaflet) are durable but need lifelong anticoagulation.
- Biological valves (pig or bovine pericardium) are less thrombogenic but less durable.
- Design issues: haemodynamics, minimal regurgitation, thrombo-resistance and fatigue life.

## Heart-lung machine
- Cardiopulmonary bypass: venous reservoir, membrane oxygenator, roller or centrifugal pump, heat exchanger, filters and cannulae.
- It takes over perfusion and gas exchange while the heart is stopped; heparin anticoagulation is essential.
- Risks: embolism, bleeding, inflammatory response and infection.

## Biotelemetry
- Chain: sensor → signal conditioning → modulator/transmitter → radio link → receiver/demodulator → display.
- AM, FM or digital modulation, often in ISM or medical telemetry bands.
- It allows free movement: ambulatory ECG (Holter), implantable devices, sports monitoring and research.
- Concerns: power, interference, data security and low transmit power.

**Exam tip:** FM/digital is preferred over AM for noise immunity.

## Telemedicine and cyber medicine
- **Telemedicine:** teleconsultation, teleradiology, remote monitoring and telesurgery.
- **Cyber medicine:** internet services, electronic records, AI-assisted diagnosis, wearables and connected health.
- Benefits: specialist access in remote areas, faster triage, continuous monitoring; challenges: privacy, connectivity, liability and the digital divide.

## Quick self-check
1. **What current can cause microshock fibrillation?** Tens of microamperes applied directly to the heart through an intracardiac conductor.
2. **Why is sync mode used in cardioversion?** To avoid shocking during the T wave and inducing fibrillation.
3. **Main advantage of biotelemetry?** Free movement of the subject with continuous monitoring.
