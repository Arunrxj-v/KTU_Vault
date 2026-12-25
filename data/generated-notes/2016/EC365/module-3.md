# BIOMEDICAL ENGINEERING (EC365) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers instruments used in the clinical laboratory, therapeutic devices that act on the patient, and biotelemetry for transmitting physiological data. For each device you should know the principle, the block diagram and the application.

## Instruments for the Clinical Laboratory
- Oxymeter (pulse oximeter): shines red (≈660 nm) and infrared (≈940 nm) light through tissue; oxygenated and deoxygenated haemoglobin absorb differently. Using the Beer-Lambert law and the pulsatile (AC) component, it computes SpO₂ ≈ 100·(AC_red/DC_red)/(AC_IR/DC_IR)-based ratios. Applications: monitoring during anaesthesia and intensive care.
- Blood cell counter: the Coulter principle - cells are poor conductors suspended in saline; as each cell passes an aperture it displaces conducting fluid and increases resistance, producing a voltage pulse whose count and height give cell number and size. Gives RBC, WBC and platelet counts.
- Flame photometer: atomizes a sample in a flame; excited Na⁺, K⁺, Li⁺, Ca²⁺ emit characteristic wavelengths whose intensity indicates concentration (emission photometry).
- Spectrophotometer: measures light absorption; absorbance A = εcl (Beer-Lambert). Used for glucose, haemoglobin, enzyme assays.
- **Exam tip:** compare the measurement principle (absorption vs emission vs impedance) of the four instruments.

## Therapeutic Equipment
- Pacemaker: delivers controlled stimulus pulses to the heart when its natural rhythm fails; modes (asynchronous, demand) coded by the NBG system (e.g. VVI, DDD). Implanted pacemakers need long battery life and low energy per pulse.
- Cardiac defibrillator: applies a large DC shock (typically hundreds of joules) to terminate fibrillation and allow the SA node to regain control; synchronized cardioversion vs unsynchronized defibrillation.
- Heart-lung machine: takes over circulation and oxygenation during open-heart surgery - venous cannula → pump → oxygenator (gas exchange) → heat exchanger → arterial return.
- Dialyzer: removes waste products from blood by diffusion across a semipermeable membrane against dialysate (haemodialysis); also ultrafiltration removes water.
- Surgical diathermy (electrosurgery): high-frequency current (hundreds of kHz to MHz) cuts or coagulates tissue; patient return electrode and high-frequency isolation are safety-critical.
- Ventilator: mechanically inflates lungs; modes include volume-controlled, pressure-controlled, CMV, SIMV, CPAP; monitors airway pressure, tidal volume and FiO₂.
- **Exam tip:** draw and label the block schematic for pacemaker and defibrillator - commonly asked.

## Biomedical Telemetry System
Telemetry transmits measurements from a subject to a remote receiver, allowing free movement.
- Components: sensor/electrodes → signal conditioner → modulator (FM/PCM) → transmitter → radio link → receiver → demodulator → display/recorder.
- Applications: ambulatory monitoring (Holter), tele-ICU, cardiac telemetry in hospitals, emergency rescue, space and sports medicine.
- Single-channel ECG telemetry: an ECG amplifier modulates a carrier (e.g. FM), a small transmitter worn by the patient radiates it, and a central receiver demodulates and displays the trace.
- Frequency bands and power must be chosen to avoid interference and stay within medical telemetry allocation; patient safety requires isolation.

## Quick self-check
1. What principle does a blood cell counter use? - Electrical impedance change as cells pass through an aperture (Coulter principle).
2. What is the job of a heart-lung machine? - Temporary circulation and gas exchange during cardiac surgery.
3. Name three components of a biotelemetry system. - Sensor, modulator/transmitter, receiver/demodulator (display).
