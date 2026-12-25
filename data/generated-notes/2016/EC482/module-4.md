# Biomedical Engineering (EC482) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers two areas: biotelemetry, the remote transmission of physiological data, and the therapeutic and assistive devices that act on the body. It describes the basic telemetry system and its applications, then surveys pacemakers, defibrillators, dialysis, ventilators and prosthetics as standard biomedical-engineering topics.

## Biotelemetry
Definition: The measurement and transmission of biological data from a subject to a distant receiver.
- Basic block diagram: sensor/electrodes -> signal conditioning -> multiplexer -> modulator -> transmitter -> channel -> receiver -> demodulator -> demultiplexer -> display or recorder.
- Links can be radio (AM/FM), ultrasonic, optical or inductive; the choice depends on range and whether the device is implanted.
- Applications: cardiac monitoring (Holter and telemetry wards), sleep studies, astronaut and wildlife tracking, home monitoring, and implant follow-up.
- Constraints: low power, small size, patient safety and data security.
**Past KTU question:** Explain the basic components of a biotelemetry system with its block diagram; also write its applications.

## Cardiac assist devices
Definition: Devices that restore or support heart function.
- Pacemakers: an implanted pulse generator plus leads; it senses intrinsic beats and stimulates the myocardium when needed. Modes include VVI and DDD.
- Defibrillators: high-energy shocks (implantable ICD, external AED) terminate fibrillation.
- Ventricular assist devices and artificial hearts support end-stage failure.
- Engineering concerns: battery life, lead reliability, immunity to interference and MRI compatibility.

## Life-support and therapeutic equipment
Definition: Machines that take over or assist a physiological function.
- Haemodialysis: blood is pumped through a dialyser, removing wastes by diffusion and fluid by ultrafiltration, with heparin anticoagulation.
- Ventilators: deliver controlled breaths in modes such as volume or pressure control with PEEP, monitoring pressure, flow and SpO2.
- Infusion pumps, anaesthesia machines, electrosurgical units and lithotripters.
- Assistive devices: prosthetics, exoskeletons, hearing aids and cochlear implants.

## Integration and monitoring
Definition: How devices combine diagnostics with therapy.
- Catheter-based imaging (IVUS, fluoroscopy) during interventions.
- Closed-loop systems, such as a continuous glucose monitor plus insulin pump ("artificial pancreas").
- Telemedicine: bedside monitors networked to central stations.

## Quick self-check
1. What is the core block sequence of a biotelemetry system?
   Answer: Sensor -> conditioning -> multiplexer -> modulator/transmitter -> channel -> receiver/demodulator -> demultiplexer -> display.
2. What does an ICD do?
   Answer: It detects and terminates dangerous ventricular arrhythmias with pacing or a high-energy shock.
3. What two processes does dialysis perform?
   Answer: Diffusion of wastes across a membrane and ultrafiltration of excess fluid.
